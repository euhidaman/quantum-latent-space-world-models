"""Independent saved-output audit; imports neither inference nor reduction."""
import itertools,json,math
from pathlib import Path
import numpy as np
import independent as ind
from runtime import M,OUT,target,deadline,main,progress

def update(cs,op,arg):
 if op=='initial':return [c.copy() for c in cs],None
 if op in ['action','future_action']:
  out=[]
  for i,c in enumerate(cs):
   l,_,k,r=c.shape;v=np.zeros((l,6,3*k,r))
   for x in range(6):
    for j,(e,w) in enumerate([(-1,.1),(0,.8),(1,.1)]):v[:,(x+int(arg[i])+e)%6,j::3,:]=c[:,x]*math.sqrt(w)
   out.append(v)
  return out,None
 assert op=='sensor';y=tuple(arg);n=len(cs);allv=list(itertools.product(*(range(t+1) for t in y)))
 states=[[v for v in allv if max(0,sum(y)-(n-i))<=sum(v)<=min(i,sum(y))] for i in range(n+1)];out=[]
 for i,c in enumerate(cs):
  left,right=states[i:i+2];l,_,k,r=c.shape;v=np.zeros((l*len(left),6,2*k,r*len(right)))
  for il,a in enumerate(left):
   for ir,b in enumerate(right):
    for x in range(6):
     delta=tuple(b[j]-a[j] for j in range(6))
     for d in [0,1]:
      if delta!=tuple(d if j==x else 0 for j in range(6)):continue
      weight=math.sqrt(ind.P[x] if d else 1-ind.P[x])
      for li in range(l):
       for ri in range(r):v[li*len(left)+il,x,d::2,ri*len(right)+ir]=c[li,x,:,ri]*weight
  out.append(v)
 mass=float(ind.query(out,0,True).sum());out[0]/=math.sqrt(mass);return out,mass

def work():
 m,report=target();src=Path(m['output_directory']);refm,_=target(M['reference_target']);refpath=Path(refm['output_directory'])
 assert m['reference_target']==M['reference_target']
 assert m['sha256']['inference.py']==refm['sha256']['core.py']
 a=dict(np.load(src/'states.npz',allow_pickle=False));z=dict(np.load(refpath/'states.npz',allow_pickle=False));rows=json.loads((src/'states.json').read_text());old=json.loads((refpath/'states.json').read_text());extras=json.loads((src/'extras.json').read_text());timings=json.loads((src/'timings.json').read_text())
 assert len(rows)==len(old)==72 and len(extras)==7 and len(timings)==1080
 for k,v in a.items():assert v.dtype==np.float64 and np.isfinite(v).all(),k
 expected=set();active={};total_svd=0.;total_update=0.
 def loadcheck(row,n,q,pre_expected):
  nonlocal total_svd
  deadline();key=row['key'];ind.CONTEXT.clear();ind.CONTEXT.update(key=key)
  pre=[a[f'{key}_pre{i}'] for i in range(n)];post=[a[f'{key}_post{i}'] for i in range(n)]
  for i in range(n):expected.update([f'{key}_pre{i}',f'{key}_post{i}']);ind.check(pre[i],pre_expected[i])
  assert len(row['reductions'])==n
  for c,v,d in zip(pre,post,row['reductions']):
   assert c.ndim==v.ndim==4 and c.shape[1]==v.shape[1]==6
   l,_,k,r=c.shape;assert v.shape==(l,6,min(k,l*r),r)
   assert d['pre_shape']==list(c.shape) and d['post_shape']==list(v.shape) and d['skipped']==(k<=l*r)
   assert set(d)=={'pre_shape','post_shape','skipped','gram_error','reduction_seconds','explicit_bytes'}
   kp=min(k,l*r)
   sizes={'svd_input_bytes':8*k*l*r if k>l*r else 0,'svd_u_bytes':8*k*kp if k>l*r else 0,'svd_s_bytes':8*kp if k>l*r else 0,'svd_vh_bytes':8*kp*l*r if k>l*r else 0,'svd_scaled_factor_bytes':8*kp*l*r if k>l*r else 0,'gram_matrix_bytes':8*(l*r)**2,'pre_core_bytes':c.nbytes,'post_core_bytes':v.nbytes}
   sizes['working_bound_bytes']=sum(sizes.values())+3*sizes['gram_matrix_bytes']+8*(k+kp)*l*r+sizes['svd_u_bytes']+sizes['svd_s_bytes']+sizes['svd_vh_bytes']
   assert d['explicit_bytes']==sizes and max(sizes.values())<=64*1024**2
   maximum=0.
   for x in range(6):
    # Different layout and contraction from producer matrix multiplication.
    g=np.tensordot(c[:,x],c[:,x],axes=(1,1));h=np.tensordot(v[:,x],v[:,x],axes=(1,1))
    ind.check(g,h);maximum=max(maximum,float(np.max(abs(g-h))))
   ind.check(d['gram_error'],maximum)
   if k<=l*r:assert np.array_equal(c,v)
   assert np.isfinite(d['reduction_seconds']) and d['reduction_seconds']>=0;total_svd+=d['reduction_seconds']
   assert c.size<=31104 and v.size<=c.size
  assert pre[0].shape[0]==post[0].shape[0]==pre[-1].shape[-1]==post[-1].shape[-1]==1
  for cs in [pre,post]:
   assert sum(c.nbytes for c in cs)<1024**2
   for i in range(1,n):assert cs[i].shape[0]==cs[i-1].shape[-1]
  assert row['pre_bytes']==sum(c.nbytes for c in pre) and row['post_bytes']==sum(c.nbytes for c in post)
  query=np.stack([ind.query(post,c,True) for c in [0,2]]);ind.check(query.sum(1),[1.,1.]);assert query.min()>=-1e-10
  truth=np.stack([np.bincount((ind.xs(n)==cell).sum(1),weights=q,minlength=n+1) for cell in [0,2]]);ind.check(query,truth);ind.check(a[key+'_readout'],query);expected.add(key+'_readout')
  if n<=3:
   vals=ind.diag(post,True);ind.check(vals,q);ind.check(a[key+'_diagonal'],vals);expected.add(key+'_diagonal')
  return post
 for row,oldrow in zip(rows,old):
  key=oldrow['key'];n=oldrow['n'];group=(n,oldrow['seed'],oldrow['history']);op=oldrow['operation']
  for k in ['key','n','seed','history','operation']:assert row[k]==oldrow[k]
  assert set(row)=={'key','n','seed','history','operation','reductions','pre_bytes','post_bytes','update_seconds','normalizer','unreduced_bytes','classical_bytes'}
  if op=='initial':pre=[z[f'{key}_purified_core{i}'] for i in range(n)];mass=None
  else:pre,mass=update(active[group],op,oldrow.get('u',oldrow.get('y')))
  if op=='sensor':ind.check(row['normalizer'],mass);ind.check(mass,oldrow['z'][0])
  else:assert row['normalizer'] is None
  post=loadcheck(row,n,z[key+'_reference'],pre);active[group]=post
  ind.check(a[key+'_readout'],z[key+'_classical_readout'])
  assert row['unreduced_bytes']==sum(z[f'{key}_purified_core{i}'].nbytes for i in range(n))
  assert row['classical_bytes']==sum(z[f'{key}_classical_core{i}'].nbytes for i in range(n))
  assert np.isfinite(row['update_seconds']) and row['update_seconds']>=0;total_update+=row['update_seconds']
  progress('state_audited',key=key)
 main_svd=total_svd
 for j,t in enumerate(timings):
  row=rows[j//15];rep=(j%15)//3;order=j%3
  assert set(t)=={'key','repetition','order','arm','seconds'} and (t['key'],t['repetition'],t['order'],t['arm'])==(row['key'],rep,order,(rep+order)%3)
  assert np.isfinite(t['seconds']) and t['seconds']>=0
 # Supplemental arrays and complete expected input reconstruction.
 rng=np.random.default_rng(72011);base=[rng.normal(size=(1,6,7,2)),rng.normal(size=(2,6,7,1))];base[0][:,0]=0.;base[0][:,:,:,1]=base[0][:,:,:,0];base[0]/=math.sqrt(ind.diag(base,True).sum());q=ind.diag(base,True)
 for j,key in enumerate(['rank_deficient','gauged']):
  assert extras[j]['key']==key and extras[j]['operation']==key
  cs=[c.copy() for c in base]
  if key=='gauged':cs[0]*=np.array([-1.,2.]);cs[1]/=np.array([-1.,2.])[:,None,None,None]
  loadcheck(extras[j],2,q,cs)
 c=np.zeros((1,6,2,1));c[0,0,0,0]=math.sqrt(.4);c[0,1,1,0]=math.sqrt(.6)
 assert extras[2]['key']=='density' and extras[2]['operation']=='density';post=loadcheck(extras[2],1,np.array([.4,.6,0,0,0,0]),[c])
 for key,cs in [('rho_pre',[c]),('rho_post',post)]:
  factor=cs[0][0,:,:,0];rho=np.einsum('xa,ya->xy',factor,factor);ind.check(a[key],rho);expected.add(key)
 gap=float(np.sqrt(np.sum((a['rho_pre']-a['rho_post'])**2)));assert gap>1e-8;ind.check(extras[2]['density_frobenius_gap'],gap)
 cs=[z[f's0_purified_core{i}'] for i in range(2)];q=ind.prior(2,71011)[1]
 for j,(op,arg) in enumerate([('initial',None),('action',[1,-1]),('sensor',[0,1,0,0,0,0]),('action',[1,0])]):
  row=extras[j+3];assert (row['key'],row['operation'],row['arg'])==(f'fresh{j}',op,arg)
  pre,mass=update(cs,op,arg)
  if op=='action':q=ind.advance(q,arg)
  elif op=='sensor':q=q*ind.likelihood(2,arg);ind.check(mass,q.sum());q/=q.sum()
  if mass is None:assert row['normalizer'] is None
  else:ind.check(row['normalizer'],mass)
  cs=loadcheck(row,2,q,pre)
 for j,row in enumerate(extras):
  required={'key','operation','reductions','pre_bytes','post_bytes'}
  if j==2:required|={'density_frobenius_gap'}
  if j>=3:required|={'arg','normalizer'}
  assert set(row)==required
 assert expected==set(a)
 assert report['records']==72 and report['supplementary']==7 and report['matched_timing_samples']==1080
 assert report['timing_order']=='(repetition+offset)%3; offset0,1,2; repetition0..4'
 assert report['max_post_bytes']==max(r['post_bytes'] for r in rows) and report['max_pre_bytes']==max(r['pre_bytes'] for r in rows)
 ind.check(report['reduction_seconds'],main_svd);ind.check(report['update_seconds'],total_update)
 assert 0<=report['maximum_error']<=1e-10
 assert report['largest_reduction_explicit_array_bytes']==max(v for r in rows+extras for d in r['reductions'] for k,v in d['explicit_bytes'].items() if k!='working_bound_bytes')
 assert report['explicit_working_bound_bytes']==max(d['explicit_bytes']['working_bound_bytes'] for r in rows+extras for d in r['reductions'])
 assert report['reduction_timing_scope'].startswith('copy or SVD refactorization only; excludes subsequent Gram diagnostics')
 target();target(M['reference_target'])
 return dict(states=72,supplementary=7,maximum_replay_error=ind.MAX,pre_from_previous_post_verified=True,all_local_grams_verified=True,matched_timing_samples=1080,scope='Independent n2/n3 probability checks and n4 partial queries; local Gram certificate; no learned or quantum advantage')
main(work)
