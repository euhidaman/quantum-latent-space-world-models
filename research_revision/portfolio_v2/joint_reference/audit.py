"""Independent roll/scatter replay, including complete reference histories."""
import itertools,math
from pathlib import Path
import numpy as np
from runtime import main,target,deadline,progress

TOL=1e-10

def close(a,b):
    assert np.shape(a)==np.shape(b) and np.isfinite(a).all() and np.isfinite(b).all()
    err=float(np.max(abs(np.asarray(a)-b)));assert err<=TOL,err
    return err

def action(n,t):return np.array([(-1,0,1,0)[(i+t)%4] for i in range(n)])

def propagate(q,u,n):
    dims=q.shape;v=q.reshape((-1,)+(6,)*n)
    for i,a in enumerate(u):
        v=.1*np.roll(v,int(a-1),axis=i+1)+.8*np.roll(v,int(a),axis=i+1)+.1*np.roll(v,int(a+1),axis=i+1)
    return v.reshape(dims)

def space(n):
    s=np.indices((6,)*n).reshape(n,-1).T
    c=np.stack([np.count_nonzero(s==j,axis=1) for j in range(6)],1)
    outcomes=sorted(set(map(tuple,c)));lookup={v:i for i,v in enumerate(outcomes)}
    return s,c,np.array(outcomes),np.array([lookup[tuple(x)] for x in c])

def sensor(y,p,c):
    n=int(c[0].sum());table=np.zeros((6,n+1))
    for j in range(6):
        for k in range(n+1):
            if k>=y[j]:table[j,k]=math.comb(k,int(y[j]))*p[j]**y[j]*(1-p[j])**(k-y[j])
    return np.prod(table[np.arange(6)[None,:],c],1)

def approximations(q,n,s):
    marg=np.stack([np.bincount(s[:,i],weights=q,minlength=6) for i in range(n)])
    prod=np.ones(len(q))
    for i in range(n):prod*=marg[i,s[:,i]]
    order=np.argsort(-q,kind='stable');top=[];om=[]
    for k in [8,32]:
        w=np.zeros(len(q));sel=order[:k];mass=sum(q[sel]);w[sel]=q[sel]/mass;top.append(w);om.append(1-mass)
    return np.stack([q,prod,*top,np.full(len(q),1/len(q))]),np.array(om)

def query(a,n,idx,outcomes):
    f=np.empty((5,2,3,len(outcomes)))
    for plan in range(2):
        v=a.copy()
        for t in range(4):
            v=propagate(v,np.zeros(n,dtype=int) if plan==0 else action(n,t),n)
            if t in [0,1,3]:
                out=np.zeros((5,len(outcomes)))
                for arm in range(5):np.add.at(out[arm],idx,v[arm])
                f[:,plan,[0,1,3].index(t)]=out
    return f

def checks():
    import core
    n=2;g=core.geometry(n);s,c,out,idx=space(n);close(g['states'],s);close(g['outcomes'],out)
    u=np.array([-1,1]);matrix=np.zeros((36,36))
    for z,row in enumerate(s):
        for es in itertools.product(range(3),repeat=2):
            dest=(row+u+np.array(es)-1)%6
            matrix[z,np.ravel_multi_index(dest,(6,6))]+=np.prod(np.array([.1,.8,.1])[list(es)])
    close(matrix.sum(1),np.ones(36));q=np.arange(1.,37.);q/=q.sum()
    close(core.step(q,u,g),q@matrix);close(propagate(q,u,n),q@matrix)
    norm_errors=[]
    for n in [2,3,4]:
        deadline();g=core.geometry(n);s,c,out,idx=space(n)
        for outside,inside in [(.95,.05),(.75,.25)]:
            progress('sensor_normalization',n=n,outside=outside,inside=inside)
            p=np.full(6,outside);p[[2,3]]=inside;total=np.zeros(len(s))
            # Exhaust all detected-count vectors with total<=n, not 6^(n+1).
            for y in itertools.product(range(n+1),repeat=6):
                if sum(y)>n:continue
                y=np.array(y);v=sensor(y,p,c);close(v,core.likelihood(y,p,g));total+=v
            norm_errors.append(close(total,np.ones(len(s))))
        p=np.array([.95,.95,.05,.05,.95,.95]);zero=sensor(np.zeros(6,dtype=int),p,c)
        assert np.ptp(zero)>.1 # zero detection is not ignored observation likelihood1
        q=np.ones(6**n)/(6**n)
        close(core.step(q,core.commands(n,0),g),propagate(q,action(n,0),n))
    delta=np.zeros(36);delta[3]=1
    f0=core.readout(core.step(delta,np.array([0,0]),core.geometry(2))[None],core.geometry(2))
    f1=core.readout(core.step(delta,np.array([1,0]),core.geometry(2))[None],core.geometry(2))
    assert abs(f0-f1).sum()>.1
    assert len({tuple(action(4,t)[i] for t in range(4)) for i in range(4)})==4
    # Execute the same filter function used by producer on controlled histories.
    g=core.geometry(2);path,noise,det=core.physical_path(2,63001);p=np.array([.95,.95,.05,.05,.95,.95]);y=core.observations(path,det,p)
    actions=np.array([core.commands(2,t) for t in range(16)])
    first=core.filter_history(y,p,g,4,deadline,actions)
    repeat=core.filter_history(y,p,g,4,deadline,actions);assert np.array_equal(first,repeat)
    masked=y.copy();masked[4:8]=0;assert np.array_equal(first,core.filter_history(masked,p,g,4,deadline,actions))
    future=y.copy();future[8:]=0;future_actions=actions.copy();future_actions[8:]=0
    changed=core.filter_history(future,p,g,4,deadline,future_actions);assert np.array_equal(first[:8],changed[:8])
    # Four-step coded displacement cancels; h1/h2 together distinguish IDs1/3.
    g=core.geometry(4);q=np.zeros((2,6**4));q[0,np.ravel_multi_index([0,1,2,3],(6,)*4)]=1;q[1,np.ravel_multi_index([0,3,2,1],(6,)*4)]=1
    f=core.forecasts(q,g);close(f[:,0,2],f[:,1,2]);close(f[0,1,0],f[1,1,0]);assert abs(f[0,1,1]-f[1,1,1]).sum()>.01
    return dict(normalization_max_error=max(norm_errors),brute_force_transition=True,zero_vs_ignored_distinguished=True,action_dependence=True,distinct_action_codes=True,
        repeatability=True,prefix_causality=True,ignored_observation_invariance=True,h4_null_action=True,h2_identity_effect=True)


def audit_one(z,n,producer):
    s,c,out,idx=space(n);S=6**n;O=len(out)
    shapes={'q':(64,4,S),'approximations':(64,4,5,S),'omitted':(64,4,2),'forecasts':(64,4,5,2,3,O),
      'observations':(64,16,6),'path':(64,17,n),'process_uniform':(64,16,n),'detection_uniform':(64,16,n),
      'case':(64,2),'outcomes':(O,6),'states':(S,n)}
    assert set(z.files)==set(shapes)
    for k,shape in shapes.items():
        assert z[k].shape==shape and np.isfinite(z[k]).all(),k
        assert z[k].dtype==(np.int64 if k in ['observations','path','case','outcomes','states'] else np.float64),k
    close(z['states'],s);close(z['outcomes'],out)
    for key in ['q','approximations','forecasts']:
        assert z[key].min()>=0;close(z[key].sum(-1),np.ones(z[key].shape[:-1]))
    assert z['omitted'].min()>=-TOL and z['omitted'].max()<=1+TOL
    errors=[]
    for si,seed in enumerate(range(63001,63017)):
        rng=np.random.default_rng(seed);noise=rng.random((16,n));det=rng.random((16,n))
        path=np.zeros((17,n),dtype=np.int64);path[0]=[6*i//n for i in range(n)]
        for t in range(16):path[t+1]=(path[t]+action(n,t)+np.where(noise[t]<.1,-1,np.where(noise[t]<.9,0,1)))%6
        for ci,(outside,inside,gap) in enumerate([(.95,.05,0),(.95,.05,4),(.75,.25,0),(.75,.25,4)]):
            deadline();case=4*si+ci;progress('audit_case',n=n,seed=seed,condition=ci,current_maximum=max(errors,default=0));close(z['case'][case],np.array([seed,ci]));close(z['path'][case],path)
            close(z['process_uniform'][case],noise);close(z['detection_uniform'][case],det)
            p=np.full(6,outside);p[[2,3]]=inside
            y=np.zeros((16,6),dtype=np.int64)
            for t in range(16):
                for i in range(n):
                    if det[t,i]<p[path[t+1,i]]:y[t,path[t+1,i]]+=1
            close(y,z['observations'][case]);q=np.zeros(S);q[np.ravel_multi_index(path[0],(6,)*n)]=1
            origin=0
            for t in range(1,17):
                q=propagate(q,action(n,t-1),n)
                if not(gap==4 and 5<=t<=8):q*=sensor(y[t-1],p,c);q/=q.sum()
                if t in [4,8,12,16]:
                    errors.append(close(q,z['q'][case,origin]));a,om=approximations(z['q'][case,origin],n,s) # saved reference fixes discontinuous exact topK tie order after independent q replay
                    errors.append(close(a,z['approximations'][case,origin]));close(om,z['omitted'][case,origin])
                    errors.append(close(query(a,n,idx,out),z['forecasts'][case,origin]));origin+=1
    f=z['forecasts'];tv=.5*abs(f-f[:,:,:1]).sum(-1);state=.5*abs(z['approximations']-z['q'][:,:,None]).sum(-1)
    assert np.max(tv-state[:,:,:,None,None])<=TOL;close(state[:,:,2:4],z['omitted'])
    cases=np.mean(tv,axis=(1,3,4));conditions=cases.reshape(16,4,5).mean(0);seeds=cases.reshape(16,4,5).mean(1)
    expected={'mean_tv':cases.mean(0),'per_condition_tv':conditions,'per_seed_tv':seeds,'seed_standard_error':seeds.std(0,ddof=1)/4,
        'per_plan_horizon_tv':tv.mean((0,1)),'mean_state_tv':state.mean((0,1)),
        'mean_omitted':z['omitted'].mean((0,1)),'max_omitted':z['omitted'].max((0,1))}
    for k,v in expected.items():close(np.array(producer[k]),v)
    assert producer['useful_conditions']==[bool(x[1]>=.02 and x[3]>=.01) for x in conditions]
    assert producer['n']==n
    for k in ['filter_seconds','query_seconds','compression_seconds']:assert 0<producer[k]<80 and np.isfinite(producer[k])
    expected_bytes=sum(z[k].nbytes for k in z.files)
    geometry_bytes=s.nbytes+c.nbytes+out.nbytes+idx.nbytes+3*6*6*8
    for k,v in dict(array_bytes=expected_bytes,geometry_bytes=geometry_bytes,logical_fp64_belief_bytes=S*8,product_probability_bytes=6*n*8,topK_weight_and_flat_index_bytes=[128,512]).items():assert producer[k]==v,(k,producer[k],v)
    close(np.array(producer['max_contraction_excess']),np.array((tv-state[:,:,:,None,None]).max()))
    return dict(n=n,maximum_replay_error=max(errors),case_count=64,independent_seeds=16)

def work():
    m,r=target();checks_result=checks();audits=[]
    assert set(r['by_n'])==set(r['n_elapsed_seconds'])=={'2','3','4'}
    assert (r['case_count'],r['independent_seed_blocks'],r['distinct_physical_paths'])==(192,16,48)
    assert r['arms']==['exact','product','top8','top32','uniform'] and r['horizons']==[1,2,4] and r['origins']==[4,8,12,16] and r['training'] is False
    assert {p.name for p in Path(m['output_directory']).glob('*.npz')}=={'n2.npz','n3.npz','n4.npz'}
    assert set(r['checks'])==set(checks_result)
    for k,v in checks_result.items():
        if k=='normalization_max_error':
            assert np.isfinite(r['checks'][k]) and 0<=r['checks'][k]<=TOL and 0<=v<=TOL
        else:assert r['checks'][k] is True and v is True
    assert all(np.isfinite(t) and 0<t<80 for t in r['n_elapsed_seconds'].values())
    for n in [2,3,4]:
        z=np.load(Path(m['output_directory'])/f'n{n}.npz',allow_pickle=False)
        audits.append(audit_one(z,n,r['by_n'][str(n)]))
    useful=any(any(r['by_n'][str(n)]['useful_conditions']) for n in [3,4]);assert useful==r['useful_target']
    target();return dict(checks=checks_result,audits=audits,useful_target=useful,scope='Independent complete finite-reference and compression/query replay; no learner')

if __name__=='__main__':main(work)
