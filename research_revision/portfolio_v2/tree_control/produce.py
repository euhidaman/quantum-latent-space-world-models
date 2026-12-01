"""J2c correlation-tree recurrent compression diagnostic; no downloads/training."""
import os,time,json,hashlib,resource,traceback
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
M=json.loads((ROOT/'manifest.json').read_text());OUT=Path(M['output_directory'])
START=time.monotonic();STORAGE_CAP=300*1024**2;ARMS=['root2','root4','direct2','direct4','product','pf128','pf512','tree']

def deadline():
    if time.monotonic()-START>165:raise TimeoutError('producer165s diagnostic boundary')

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def normalize(x):
    assert np.isfinite(x).all() and x.min()>=-1e-13 and x.sum()>0
    return np.maximum(x,0)/np.maximum(x,0).sum()
def basis(n):
    idx=np.arange(2**n);bits=(idx[:,None]>>np.arange(n-1,-1,-1))&1
    return idx,bits

def advance(p,n,pair,c):
    i,j=map(int,pair)
    idx=np.arange(len(p));control=(idx>>(n-1-i))&1;perm=idx^(control<<(n-1-j))
    q=(1-c)*p+c*p[perm]
    for bit in range(n):q=.97*q+.03*q[idx^(1<<bit)]
    return q

def sensor_likelihood(bits,pair,t,y,available):
    i,j=map(int,pair)
    sensor=bits[:,i] if t%2==0 else bits[:,i]^bits[:,j]
    return np.where(sensor==y,.9,.1) if available else np.ones(len(bits))

def tensor_svd(x,n,r):
    cores=[];left=1;v=x.reshape([2]*n)
    for k in range(n-1):
        u,s,vh=np.linalg.svd(v.reshape(left*2,-1),full_matrices=False)
        keep=min(r,len(s));cores.append(u[:,:keep].reshape(left,2,keep));v=s[:keep,None]*vh[:keep];left=keep
    cores.append(v.reshape(left,2,1));return cores

def reconstruct(cores):
    a=cores[0][0]
    for b in cores[1:]:a=np.tensordot(a,b,axes=(-1,0))
    return a.reshape(-1)

def project(p,n,arm,bits):
    info={}
    if arm=='product':
        mu=p@bits;q=np.prod(np.where(bits,mu,1-mu),axis=1)
        return normalize(q),[],dict(coefficients=n,negative_mass=0.)
    root=arm.startswith('root');r=int(arm[-1]);x=np.sqrt(p) if root else p
    cores=tensor_svd(x,n,r);a=reconstruct(cores)
    info['negative_mass']=float(-a[a<0].sum()) if not root else 0.
    q=normalize(a*a if root else np.maximum(a,0))
    info['coefficients']=sum(v.size for v in cores)
    info['residual_l2']=float(np.linalg.norm(x-a))
    if root:
        u=a/np.linalg.norm(a);info['amplitude_tv_bound']=float(np.linalg.norm(np.sqrt(p)-u))
        assert .5*np.abs(p-q).sum()<=info['amplitude_tv_bound']+1e-10
    return q,cores,info

def tree_project(p,n,bits):
    assert p.min()>0
    marg=np.array([np.bincount(bits[:,i],weights=p,minlength=2) for i in range(n)])
    tables={};weights=[]
    for i in range(n):
        for j in range(i+1,n):
            tab=np.bincount(2*bits[:,i]+bits[:,j],weights=p,minlength=4).reshape(2,2)
            tables[i,j]=tab;mi=float(np.sum(tab*np.log(tab/(marg[i,:,None]*marg[j,None,:]))));weights.append((mi,i,j))
    assert np.isfinite([w for w,i,j in weights]).all()
    reps=list(range(n));edges=[]
    def find(i):
        while reps[i]!=i:i=reps[i]
        return i
    for w,i,j in sorted(weights,key=lambda v:(-v[0],v[1],v[2])):
        a,b=find(i),find(j)
        if a!=b:reps[a]=b;edges.append((i,j,w))
        if len(edges)==n-1:break
    neighbors=[[] for _ in range(n)]
    for i,j,w in edges:neighbors[i].append(j);neighbors[j].append(i)
    parents=np.full(n,-2,dtype=np.int16);parents[0]=-1;queue=[0]
    for i in queue:
        for j in sorted(neighbors[i]):
            if parents[j]==-2:parents[j]=i;queue.append(j)
    assert len(queue)==n
    cond=np.empty((n-1,2,2));q=marg[0,bits[:,0]].copy()
    for j in range(1,n):
        i=int(parents[j]);tab=tables[min(i,j),max(i,j)];tab=tab if i<j else tab.T
        cond[j-1]=tab/marg[i,:,None];q*=cond[j-1,bits[:,i],bits[:,j]]
    assert q.min()>0 and abs(q.sum()-1)<1e-10;q/=q.sum()
    identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-sum(w for i,j,w in edges))
    objective=float(np.sum(p*np.log(p/q)));edge_error=0.
    for i,j,w in edges:
        after=np.bincount(2*bits[:,i]+bits[:,j],weights=q,minlength=4).reshape(2,2)
        edge_error=max(edge_error,float(np.max(abs(after-tables[i,j]))))
    assert abs(identity-objective)<1e-10 and edge_error<1e-10
    return q,(parents,marg[0],cond),dict(coefficients=4*n-2,independent_continuous_parameters=2*n-1,topology_bytes=parents.nbytes,negative_mass=0.,projection_kl=objective,mi_weight=sum(w for i,j,w in edges),mi_min=min(w for w,i,j in weights),mi_max=max(w for w,i,j in weights),tree_identity_error=abs(identity-objective),selected_edge_error=edge_error)

def tree_checks():
    import itertools
    n=4;_,bits=basis(n);p=np.array([.35,.65])[bits[:,0]]
    parents=[-1,0,0,2];tabs=np.array([[[.8,.2],[.3,.7]],[[.6,.4],[.1,.9]],[[.7,.3],[.2,.8]]])
    for j in range(1,n):p*=tabs[j-1,bits[:,parents[j]],bits[:,j]]
    q,_,_=tree_project(p,n,bits);exact=float(np.max(abs(q-p)));assert exact<1e-10
    rng=np.random.default_rng(70731);worst=0.
    for source in [normalize(rng.random(16)),np.ones(16)/16]:
        q,_,_=tree_project(source,n,bits);best=float('inf');count=0
        for edges in itertools.combinations([(i,j) for i in range(n) for j in range(i+1,n)],3):
            reach={0}
            for _ in range(n):
                for i,j in edges:
                    if i in reach or j in reach:reach.update([i,j])
            if len(reach)!=n:continue
            count+=1;marg=[np.bincount(bits[:,i],weights=source,minlength=2) for i in range(n)]
            candidate=np.prod([marg[i][bits[:,i]] for i in range(n)],axis=0)
            for i,j in edges:
                tab=np.bincount(2*bits[:,i]+bits[:,j],weights=source,minlength=4).reshape(2,2)
                candidate*=tab[bits[:,i],bits[:,j]]/(marg[i][bits[:,i]]*marg[j][bits[:,j]])
            best=min(best,float(np.sum(source*np.log(source/candidate))))
        assert count==16;err=abs(float(np.sum(source*np.log(source/q)))-best);worst=max(worst,err);assert err<1e-10
    return dict(exact_tree_reconstruction=exact,exhaustive_optimum_error=worst)

def score(p,q):
    # Scoring-only support applied equally to both distributions.
    e=1e-10;p=(1-e)*p+e/p.shape[-1];q=(1-e)*q+e/q.shape[-1]
    return np.sum(p*np.log(p/q),axis=-1)

def forecasts(q,n,actions,t,c,bits):
    a=q.copy();rows=[];pairs=[(j,k) for j in range(n) for k in range(j+1,n)]
    for h in range(1,5):
        a=advance(a,n,actions[t+h],c)
        if h in (1,4):rows.append(np.array([np.bincount(2*bits[:,j]+bits[:,k],weights=a,minlength=4) for j,k in pairs]))
    return np.array(rows)

def checks():
    rng=np.random.default_rng(91023);n=4;idx,bits=basis(n);p=normalize(rng.random(16))
    maxerr=0.
    for i,j in [(i,j) for i in range(n) for j in range(i+1,n)]:
        transition=np.zeros((16,16))
        for old in idx:
            for applied,weight in [(False,.2),(True,.8)]:
                x=old^((((old>>(n-1-i))&1)<<(n-1-j)) if applied else 0)
                for new in idx:
                    d=int(x^new).bit_count();transition[new,old]+=weight*.03**d*.97**(n-d)
        maxerr=max(maxerr,float(np.max(np.abs(advance(p,n,(i,j),.8)-transition@p))))
    assert maxerr<1e-12
    for rtype in ('root','direct'):
        x=np.sqrt(p) if rtype=='root' else p;back=reconstruct(tensor_svd(x,n,16));assert np.max(np.abs(x-back))<1e-10
    def path(actions,ys,mask):
        q=p.copy();history=[]
        for time_index,i in enumerate(actions):
            q=normalize(advance(q,n,i,.8)*sensor_likelihood(bits,i,time_index,ys[time_index],mask[time_index]))
            q,_,_=project(q,n,'root2',bits);history.append(q)
        return np.array(history)
    actions=[(0,1),(0,3),(1,2),(2,3),(0,2),(1,3)];ys=[0,1,1,0,1,0];mask=[True,False,False,True,True,True]
    hidden_changed=ys.copy();hidden_changed[1]^=1;hidden_changed[2]^=1
    assert np.array_equal(path(actions,ys,mask),path(actions,hidden_changed,mask))
    changed=actions.copy();changed[4:]=[(1,2),(0,3)]
    assert np.array_equal(path(actions,ys,mask)[:4],path(changed,ys,mask)[:4])
    assert np.max(abs(path(actions,ys,mask)-path(changed,ys,mask)))>1e-8
    return dict(materialized_transition_max=maxerr,fullrank_reconstruction=True,masked_outcome_invariance=True,causal_prefix=True,action_sensitivity=True)

def case(n,graph,seed,episode,gap):
    c=.8
    deadline();idx,bits=basis(n);d=len(idx);mu=.2+.6*np.arange(n)/(n-1);prior=np.prod(np.where(bits,mu,1-mu),axis=1)
    key=seed+100000*n+episode
    rg=np.random.default_rng(key);edges=np.array([(i,i+1) for i in range(n-1)] if graph=="line" else [(i,j) for i in range(n) for j in range(i+1,n)]);actions=edges[np.floor(rg.random(28)*len(edges)).astype(int)];latent=[];observed=[]
    x=int(rg.choice(idx,p=prior))
    for t in range(24):
        i,j=map(int,actions[t])
        if rg.random()<c:x^=((x>>(n-1-i))&1)<<(n-1-j)
        for b in range(n):
            if rg.random()<.03:x^=1<<b
        y=(x>>(n-1-i))&1
        if t%2:y^=(x>>(n-1-j))&1
        y^=int(rg.random()<.1);latent.append(x);observed.append(y)
    mask=np.ones(24,dtype=bool)
    if gap:mask[8:16]=False
    data=dict(actions=actions,latent=np.array(latent),observed=np.array(observed),mask=mask,prior=prior)
    native={a:prior.copy() for a in ['oracle']+ARMS};saved={a:[] for a in native};parts={};rgs={}
    for a in ['pf128','pf512']:
        rgs[a]=np.random.default_rng(key+int(a[2:])+7000000);parts[a]=rgs[a].choice(idx,size=int(a[2:]),p=prior);native[a]=np.bincount(parts[a],minlength=d)/len(parts[a])
    diagnostics=[];timings={a:0. for a in native};propagation={a:0. for a in native};compression={a:0. for a in native}
    for t in range(24):
        deadline();i,j=map(int,actions[t]);likelihood=sensor_likelihood(bits,(i,j),t,observed[t],mask[t])
        for a in native:
            ts=time.monotonic()
            if a.startswith('pf'):
                arr=parts[a];rng=rgs[a];flip=(rng.random(len(arr))<c)*(((arr>>(n-1-i))&1)<<(n-1-j));arr=arr^flip
                for b in range(n):arr=arr^((rng.random(len(arr))<.03).astype(np.int64)<<b)
                propagation[a]+=time.monotonic()-ts;resample_start=time.monotonic()
                if mask[t]:
                    weights=likelihood[arr];cdf=np.cumsum(weights/weights.sum());cdf[-1]=1.;points=(rng.random()+np.arange(len(arr)))/len(arr);arr=arr[np.searchsorted(cdf,points)]
                compression[a]+=time.monotonic()-resample_start
                parts[a]=arr;q=np.bincount(arr,minlength=d)/len(arr);data[f'{a}_particles_{t}']=arr.astype(np.uint16)
                info=dict(coefficients=len(arr),native_storage_bytes=int(arr.nbytes),packed_artifact_bytes=int(arr.astype(np.uint16).nbytes),negative_mass=0.)
            else:
                q=normalize(advance(native[a],n,(i,j),c)*likelihood)
                propagation[a]+=time.monotonic()-ts;compress_start=time.monotonic()
                if a=='oracle':info=dict(coefficients=d,negative_mass=0.)
                elif a=='tree':
                    q,(parents,root_probs,conditionals),info=tree_project(q,n,bits)
                    data[f'tree_parents_{t}']=parents;data[f'tree_root_{t}']=root_probs;data[f'tree_conditionals_{t}']=conditionals
                else:
                    q,cores,info=project(q,n,a,bits)
                    for k,core in enumerate(cores):data[f'{a}_core_{t}_{k}']=core
                compression[a]+=time.monotonic()-compress_start
            info['dense_posterior_bytes']=int(q.nbytes)
            if not a.startswith('pf'):info['factor_storage_bytes']=int(info['coefficients']*8)
            timings[a]+=time.monotonic()-ts;native[a]=q;saved[a].append(q.copy());diagnostics.append(dict(arm=a,t=t,**info))
    metrics={};forecast_time={};pairs=[(j,k) for j in range(n) for k in range(j+1,n)];local_ids=[pairs.index((j,j+1)) for j in range(n-1)]+[pairs.index((0,n-1))]
    for a in native:
        deadline();data[a+'_posterior']=np.array(saved[a]);ts=time.monotonic();data[a+'_forecast']=np.array([forecasts(saved[a][t],n,actions,t,c,bits) for t in range(8,20)]);forecast_time[a]=time.monotonic()-ts
    for a in ARMS:
        kl=score(data['oracle_forecast'],data[a+'_forecast']);p=data['oracle_posterior'];q=data[a+'_posterior']
        metrics[a]=dict(primary_kl=float(kl.mean()),horizon_kl=kl.mean(axis=(0,2)).tolist(),nonlocal_kl=kl[:,:,pairs.index((0,n-1))].mean(axis=0).tolist(),local_subset_kl=kl[:,:,local_ids].mean(axis=(0,2)).tolist(),contact_kl=np.array([kl[ii,:,pairs.index(tuple(actions[t]))] for ii,t in enumerate(range(8,20))]).mean(axis=0).tolist(),posterior_tv=float((.5*np.abs(p-q).sum(axis=-1)).mean()),posterior_hellinger=float(np.sqrt(.5*np.sum((np.sqrt(p)-np.sqrt(q))**2,axis=-1)).mean()),joint_kl=float(score(p,q).mean()),bit_marginal_mae=float(np.abs(p@bits-q@bits).mean()),parity_mae=float(np.abs(p@(bits[:,:-1]^bits[:,1:])-q@(bits[:,:-1]^bits[:,1:])).mean()),propagation_seconds=propagation[a],compression_seconds=compression[a],zeros=int((q==0).sum()),native_min=float(q.min()),update_seconds=timings[a],forecast_seconds=forecast_time[a])
    name=f'n{n}_{graph}_s{seed}_e{episode}_gap{gap}';path=OUT/(name+'.npz');deadline();assert not path.exists()
    raw_size=sum(v.nbytes for v in data.values());existing=sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())
    assert existing+raw_size+1024**2<STORAGE_CAP,'storage prewrite guard'
    assert all(np.isfinite(v).all() for v in data.values())
    with path.open('xb') as f:np.savez_compressed(f,**data)
    deadline();assert sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())<STORAGE_CAP
    return dict(name=name,n=n,c=c,graph=graph,seed=seed,episode=episode,gap=gap,trajectory_sha256=hashlib.sha256(actions.tobytes()+np.array(latent).tobytes()+np.array(observed).tobytes()).hexdigest(),metrics=metrics,diagnostics=diagnostics,retained_array_bytes=sum(v.nbytes for v in data.values()),artifact_bytes=path.stat().st_size,oracle_update_seconds=timings['oracle'],oracle_forecast_seconds=forecast_time['oracle'],artifact=dict(path=str(path),sha256=sha(path)))

def main():
    report=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],cases=[])
    try:
        assert ROOT.resolve()==ROOT and ROOT.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
        assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid()
        assert {p.name for p in OUT.iterdir()}=={'dependencies.json'}
        report['checks']=dict(**checks(),tree=tree_checks())
        for n in (8,12):
            for graph in ("complete",):
                for seed in (2707,4903,6101):
                    for episode in range(4):
                        for gap in (0,8):report['cases'].append(case(n,graph,seed,episode,gap))
            print(json.dumps(dict(n_complete=n,elapsed=time.monotonic()-START)),flush=True)
        for name,value in M['sha256'].items():assert sha(ROOT/name)==value
        report['status']='passed'
    except Exception:
        report['status']='failed';report['failure']=traceback.format_exc();raise
    finally:
        report['elapsed_seconds']=time.monotonic()-START;report['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
        (OUT/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
