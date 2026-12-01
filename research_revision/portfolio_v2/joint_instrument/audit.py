"""Independent saved-core verification; no producer inference imports or refitting."""
import itertools,json,math
from pathlib import Path
import numpy as np
from runtime import OUT,target,deadline,main,progress
P=np.array([.95,.95,.05,.05,.75,.25]);MAX=0.

CONTEXT={'stage':'startup'}
def check(a,b):
 global MAX
 a=np.asarray(a);b=np.asarray(b)
 valid=a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
 error=float(np.max(abs(a-b))) if valid else None
 if not valid or error>1e-10:
  progress('numerical_discrepancy',context=CONTEXT,shape_a=list(a.shape),shape_b=list(b.shape),maximum_error=error)
  raise AssertionError(('J5 independent discrepancy',CONTEXT,error))
 MAX=max(MAX,error)

def xs(n):return np.array(list(itertools.product(range(6),repeat=n)))
def prior(n,seed):
 p=np.random.default_rng(seed).uniform(.1,1,(2,n,6));p=p/p.sum(2)[:,:,None]
 q=np.zeros(6**n);grid=xs(n)
 for z in range(2):
  v=np.full(6**n,.5)
  for i in range(n):v*=p[z,i,grid[:,i]]
  q+=v
 return p,q

def advance(q,u):
 v=q.reshape((6,)*len(u))
 for i,a in enumerate(u):
  t=np.zeros((6,6))
  for x in range(6):
   for e,w in [(-1,.1),(0,.8),(1,.1)]:t[x,(x+a+e)%6]+=w
  v=np.moveaxis(np.tensordot(v,t,axes=(i,0)),-1,i)
 return v.reshape(-1)

def likelihood(n,y):
 grid=xs(n);c=np.stack([np.sum(grid==x,axis=1) for x in range(6)],axis=1)
 out=np.ones(len(grid))
 for i in range(6):
  table=np.array([math.comb(j,y[i])*P[i]**y[i]*(1-P[i])**(j-y[i]) if j>=y[i] else 0 for j in range(n+1)])
  out*=table[c[:,i]]
 return out

def block(e,c,purified):
 if not purified:return np.tensordot(e,c,axes=(0,0))
 # Distinct paired contractions; no explicit double-layer transfer.
 tmp=np.tensordot(e,c,axes=(1,0))
 return np.tensordot(c,tmp,axes=([0,1],[0,1]))

def query(cs,cell,flag):
 env={0:np.ones((1,1) if flag else (1,))}
 for c in cs:
  nxt={}
  for k,e in env.items():
   for x in range(6):
    out=block(e,c[:,x],flag);key=k+int(x==cell)
    nxt[key]=nxt.get(key,0)+out
  env=nxt
 return np.array([env[i].item() for i in range(len(cs)+1)])

def diag(cs,flag):
 out=[]
 for config in itertools.product(range(6),repeat=len(cs)):
  e=np.ones((1,1) if flag else (1,))
  for i,x in enumerate(config):e=block(e,cs[i][:,x],flag)
  out.append(e.item())
 return np.array(out)

def keys(n,total):
 # All count outcomes with sum<=n, recursive independent enumeration.
 if total==1:return [(i,) for i in range(n+1)]
 return [(i,)+tail for i in range(n+1) for tail in keys(n-i,total-1)]

def work():
 m,report=target();src=Path(m['output_directory']);z=dict(np.load(src/'states.npz',allow_pickle=False));records=json.loads((src/'states.json').read_text());law=json.loads((src/'sensor_checks.json').read_text())
 expected=set();groups={};dimensions={};maximum_core=0;maximum_state=0
 for k,v in z.items():assert v.dtype==np.dtype('float64') and np.isfinite(v).all(),('array dtype/finite',k)
 sequence=[]
 for n in [2,3,4]:
  for seed in [71011,71013]:
   for hist in ['H1','H2']:
    sequence.append((n,seed,hist,'initial',None))
    for t in range(2 if hist=='H1' else 1):
     sequence.extend([(n,seed,hist,'action',t),(n,seed,hist,'sensor',t)])
    sequence.extend([(n,seed,hist,'future_action',h) for h in [1,2]])
 assert len(records)==len(sequence)
 for n in [2,3,4]:
  for seed in [71011,71013]:
   k=f'initial_{n}_{seed}';expected.add(k);assert z[k].shape==(2,n,6);check(z[k],prior(n,seed)[0])
 for j,v in enumerate(records):
  deadline();n=v['n'];seed=v['seed'];hist=v['history'];group=(n,seed,hist);op=v['operation'];key=v['key'];assert key==f's{j}'
  CONTEXT.clear();CONTEXT.update(record=key,n=n,seed=seed,history=hist,operation=op)
  temporal=v.get('h') if op=='future_action' else v.get('t');assert (n,seed,hist,op,temporal)==sequence[j]
  extra={'initial':set(),'action':{'u','t'},'sensor':{'y','t','z','count_widths'},'future_action':{'u','h'}}[op]
  assert set(v)=={'key','n','seed','history','operation','profiles'}|extra
  assert set(v['profiles'])=={'purified','classical'}
  if op=='initial':
   assert group not in groups;q=prior(n,seed)[1];groups[group]=[];dimensions[group]=([1]+[2]*(n-1)+[1],[2]+[1]*(n-1))
  else:
   q=groups[group][-1][1]
   if op in ['action','future_action']:
    u=np.array(v['u']);assert np.array_equal(u,np.zeros(n,dtype=int) if op=='future_action' else np.array([[-1,0,1,0][(i+v['t'])%4] for i in range(n)]));q=advance(q,u);ranks,aux=dimensions[group];dimensions[group]=(ranks,[3*k for k in aux])
   else:
    assert op=='sensor';y=np.array(v['y']);required=np.array([1,0,0,0,0,0]) if hist=='H1' and v['t']==0 else np.zeros(6,dtype=int) if hist=='H1' else np.array([int(c<n) for c in range(6)]);assert np.array_equal(y,required)
    raw=q*likelihood(n,y);mass=raw.sum();assert mass>0;check(v['z'],[mass]*3);q=raw/mass
    counts=[len([c for c in itertools.product(*(range(int(t)+1) for t in y)) if max(0,int(y.sum())-(n-i))<=sum(c)<=min(i,int(y.sum()))]) for i in range(n+1)]
    assert v['count_widths']==counts
    ranks,aux=dimensions[group];dimensions[group]=([r*c for r,c in zip(ranks,counts)],[2*k for k in aux])
  groups[group].append((op,q));expected.add(key+'_reference');assert z[key+'_reference'].shape==(6**n,);check(z[key+'_reference'],q)
  for kind,flag in [('purified',True),('classical',False)]:
   names=[f'{key}_{kind}_core{i}' for i in range(n)];expected.update(names);cs=[z[k] for k in names]
   assert cs[0].shape[0]==cs[-1].shape[-1]==1
   for i,c in enumerate(cs):
    ranks,aux=dimensions[group];assert c.shape==((ranks[i],6,aux[i],ranks[i+1]) if flag else (ranks[i],6,ranks[i+1]))
    if i:assert c.shape[0]==cs[i-1].shape[-1]
    if not flag:assert c.min()>=0
   size=sum(c.nbytes for c in cs);num=max(c.size for c in cs);maximum_core=max(maximum_core,num);maximum_state=max(maximum_state,size);assert size<1024**2 and num<=31104
   profile=v['profiles'][kind];assert set(profile)=={'core_shapes','core_bytes','max_core_entries','largest_explicit_array_bytes'};assert profile['largest_explicit_array_bytes']>=max(c.nbytes for c in cs);assert profile['core_shapes']==[list(c.shape) for c in cs] and profile['core_bytes']==size and profile['max_core_entries']==num
   if flag:
    # Infer expected local auxiliary from actual operation history, no hidden truncation.
    action_count=sum(o in ['action','future_action'] for o,_ in groups[group]);sensor_count=sum(o=='sensor' for o,_ in groups[group]);factor=3**action_count*2**sensor_count
    assert [c.shape[2] for c in cs]==[2*factor]+[factor]*(n-1)
   reads=np.stack([query(cs,cell,flag) for cell in [0,2]]);check(reads.sum(1),[1.,1.]);assert reads.min()>=-1e-10
   compare=np.stack([np.bincount((xs(n)==cell).sum(1),weights=q,minlength=n+1) for cell in [0,2]]);check(reads,compare)
   expected.add(key+'_'+kind+'_readout');assert z[key+'_'+kind+'_readout'].shape==(2,n+1);check(z[key+'_'+kind+'_readout'],reads)
   if n<=3:
    expected.add(key+'_'+kind+'_diagonal');assert z[key+'_'+kind+'_diagonal'].shape==(6**n,);values=diag(cs,flag);check(values,q);check(z[key+'_'+kind+'_diagonal'],values)
  progress('state_audited',record=j,n=n)
 assert len(groups)==12 and len(records)==72
 for group,rows in groups.items():assert [op for op,_ in rows]==(['initial','action','sensor','action','sensor','future_action','future_action'] if group[-1]=='H1' else ['initial','action','sensor','future_action','future_action'])
 assert len(law)==28 and {tuple(v['y']) for v in law}==set(keys(2,6));total=np.zeros(2)
 for j,v in enumerate(law):
  CONTEXT.clear();CONTEXT.update(stage='sensor_law',outcome=j);assert set(v)=={'y','z'} and len(v['y'])==6 and all(isinstance(k,int) for k in v['y'])
  q=prior(2,71011)[1]*likelihood(2,v['y']);mass=q.sum();check(v['z'],[mass,mass]);total+=v['z'];q/=mass
  for arm,flag in [(0,True),(1,False)]:
   names=[f'law{j}_{arm}_core{i}' for i in range(2)];expected.update(names)
   middle=sum(1 for c in itertools.product(*(range(t+1) for t in v['y'])) if max(0,sum(v['y'])-1)<=sum(c)<=1)
   shapes=[(1,6,4,2*middle),(2*middle,6,2,1)] if flag else [(1,6,2*middle),(2*middle,6,1)]
   for name,shape in zip(names,shapes):assert z[name].shape==shape
   check(diag([z[k] for k in names],flag),q)
 check(total,[1,1]);check(report['completeness']['2']['compact_mass'],total)
 for n in [2,3,4]:
  ys=keys(n,6);assert len(ys)==report['completeness'][str(n)]['outcome_count'];check(sum(likelihood(n,y) for y in ys),np.ones(6**n))
 # Independent dense values for distinction fixtures; source review covers copying/zero-mass API.
 q=prior(2,71011)[1];qz=q*likelihood(2,[0]*6);zz=qz.sum();qz/=zz
 read=lambda v:np.bincount((xs(2)==0).sum(1),weights=v,minlength=3)
 gap=max(abs(read(q)-read(qz)));agap=max(abs(read(advance(q,[-1,0]))-read(advance(q,[0,0]))));assert gap>1e-8 and agap>1e-8
 for kind in ['purified','classical']:
  inv=report['invariants'][kind];check([inv['missing_zero_gap'],inv['action_gap'],inv['zero_normalizer']],[gap,agap,zz]);assert inv['impossible_mass']==0 and inv['missing_normalizer']==1
 a=[z[f's0_purified_core{i}'].copy() for i in range(2)];base=query(a,0,True);a[0]*=-1;check(query(a,0,True),base);gauge=np.array([-1.,2.]);a[0]*=gauge;a[1]/=gauge[:,None,None,None];check(query(a,0,True),base)
 assert expected==set(z);assert report['records']==72 and report['fixtures']==12 and report['max_core_entries']==maximum_core and report['max_state_bytes']==maximum_state
 assert np.isfinite(report['maximum_error']) and 0<=report['maximum_error']<=1e-10
 for n in [2,3,4]:
  err=report['completeness'][str(n)]['dense_max_error'];assert np.isfinite(err) and 0<=err<=1e-10
 peak=report['largest_explicit_array_bytes'];assert isinstance(peak,int) and max(v['profiles'][kind]['largest_explicit_array_bytes'] for v in records for kind in ['purified','classical'])<=peak<=64*1024**2
 assert set(report['component_seconds'])=={'purified','classical','dense_reference'}
 assert report['timing_scope'].startswith('purified/classical: action,conditioning')
 assert report['global_sign'] and report['internal_gauge'];assert all(np.isfinite(v) and v>=0 for v in report['component_seconds'].values())
 target() # Rehash all bound producer evidence again after numeric replay.
 return dict(scope='Full n2/3 saved diagonal and n4 declared marginal readouts only; no full n4 joint certificate',states=len(records),maximum_replay_error=MAX,sensor_outcomes_checked=28,max_core_entries=maximum_core,max_state_bytes=maximum_state)
main(work)
