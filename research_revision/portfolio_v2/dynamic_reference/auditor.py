"""J9 full independent probability replay; shared byte-policy check is disclosed."""
import time,itertools,math
import numpy as np
import model as m
import independent as v

def audit_sensor(w,previous,u,y,p,k,z,prefix,g):
    f=v.factors(previous,u);raw,b=v.branch_values(w,f,y,p)
    saved=z[prefix+'raw'];v.close(raw,saved)
    groups=z[prefix+'groups'];first=z[prefix+'first'];selected=z[prefix+'selected']
    assert groups.shape==raw.shape and all(x.dtype==np.int64 for x in [groups,first,selected])
    # Exact byte-policy validation only: not the independent probability calculation.
    fbyte=m.factor_step(previous,u,g);rr,bb,_=m.branches(w,fbyte,y,p)
    _,indices,record=m.select(rr,bb,k)
    for x,j in zip(indices,[groups,first,selected]):assert np.array_equal(x,j)
    weights=np.zeros(len(first))
    for j,weight in enumerate(saved):
        if weight<=0:assert groups[j]==-1
        else:
            assert 0<=groups[j]<len(first);weights[groups[j]]+=weight;v.close(b[j],b[first[groups[j]]])
    assert np.array_equal(selected,np.argsort(-weights,kind='stable')[:k])
    wpost=z[prefix+'w'];fpost=z[prefix+'f'];ev=float(sum(weights));keep=float(sum(weights[selected]))
    if ev>0:
        v.close(wpost,weights[selected]/keep);v.close(fpost,b[first[selected]])
        assert abs(sum(wpost)-1)<=1e-10 and np.max(abs(fpost.sum(2)-1))<=1e-10
        assert wpost.min()>=0 and fpost.min()>=0
    else:assert wpost.shape==(0,) and fpost.shape==(0,g['n'],36)
    return (wpost,fpost),dict(evidence=ev,omitted=1-keep/ev if ev>0 else None,support_failure=ev<=0)

def audit_case(z,meta,deadline):
    begin=time.perf_counter();n=meta['n'];seed=meta['seed'];ci=meta['condition'];g=m.geometry(n);p=m.detector(ci)
    assert set(meta)=={'n','seed','condition','steps','timing','failures','retained_bytes','seconds','array_bytes','geometry_bytes','reference_belief_bytes','primary_per_arm','zero_per_arm','identity_per_arm'}
    assert np.array_equal(z['outcomes'],g['outcomes'])
    assert len(meta['steps'])==16 and set(meta['timing'])=={'dense','mixture','query'}
    # Separate generator replay consumes the same specified PCG64 stream.
    rng=np.random.Generator(np.random.PCG64(seed));hu=rng.random(n);pu=rng.random((16,n));du=rng.random((16,n))
    v.close(z['heading_uniform'],hu);v.close(z['process_uniform'],pu);v.close(z['detection_uniform'],du)
    path=np.zeros((17,n),dtype=np.int64);path[0]=4*np.array([0,2,7][:n])+(hu*4).astype(int);obs=[]
    for t in range(1,17):
        assert set(meta['steps'][t-1])=={'t','reference_evidence','arms'} and meta['steps'][t-1]['t']==t
        assert set(meta['steps'][t-1]['arms'])=={'8','32','128'}
        for i,u in enumerate(v.commands(n,t)):
            e=-1 if pu[t-1,i]<.1 else (0 if pu[t-1,i]<.9 else 1);path[t,i]=v.destination(path[t-1,i],int(u),e)
        y=np.zeros(9,dtype=np.int64)
        for i,s in enumerate(path[t]):
            if du[t-1,i]<p[s//4]:y[s//4]+=1
        obs.append(y)
    assert np.array_equal(path,z['path']) and np.array_equal(obs,z['observations'])
    q,initial=v.initial(n);arms=[(initial[0].copy(),initial[1].copy()) for k in m.KS];oi=0;fails=[];numeric=0;costs=[]
    expected={'path','heading_uniform','process_uniform','detection_uniform','observations','outcomes','q','forecasts','identity_forecasts','valid','tv','identity_tv'}
    for t in range(1,17):
        deadline();u=v.commands(n,t);q=v.step(q,u,n)*v.likelihood(obs[t-1],p,g);ev=float(q.sum());assert ev>0 and np.isfinite(ev);q/=ev;v.close(meta['steps'][t-1]['reference_evidence'],ev)
        for a,k in enumerate(m.KS):
            w,f=arms[a];record=meta['steps'][t-1]['arms'][str(k)]
            if not len(w):assert record==dict(previous_support_failure=True);continue
            assert set(record)=={'evidence','omitted','support_failure'}
            assert type(record['support_failure']) is bool
            prefix=f't{t}_k{k}_';expected.update(prefix+x for x in ['w','f','raw','groups','first','selected'])
            arms[a],r=audit_sensor(w,f,u,obs[t-1],p,k,z,prefix,g);numeric+=1
            costs.append(dict(t=t,k=k,numeric=sum(x.nbytes for x in arms[a]),index_metadata=8*len(arms[a][0])+48))
            assert r['support_failure']==record['support_failure'];v.close(r['evidence'],record['evidence'])
            if r['omitted'] is None:assert record['omitted'] is None;fails.append(dict(t=t,k=k))
            else:v.close(r['omitted'],record['omitted'])
        if t in m.ORIGINS:
            v.close(z['q'][oi],q);o,i=v.query(q,arms,g);v.close(z['forecasts'][oi],o);v.close(z['identity_forecasts'][oi],i);v.close(i[0],i[1])
            valid=np.array([True,True,*[bool(len(w)) for w,f in arms]]);assert np.array_equal(z['valid'][oi],valid)
            tv=.5*abs(o-o[:1]).sum(-1);itv=.5*abs(i-i[:1]).sum(-1).mean(-1);tv[~valid]=1;itv[~valid]=1
            v.close(z['tv'][oi],tv);v.close(z['identity_tv'][oi],itv);oi+=1
    assert set(z)==expected and fails==meta['failures'] and oi==4
    assert costs==meta['retained_bytes'] and meta['reference_belief_bytes']==36**n*8
    assert meta['geometry_bytes']==sum(x.nbytes for x in g.values() if isinstance(x,np.ndarray))+sum(x.nbytes for x in g['T'].values())
    assert all(np.isfinite(x) and x>=0 for x in meta['timing'].values()) and np.isfinite(meta['seconds']) and meta['seconds']>=0
    v.close(meta['primary_per_arm'],z['tv'][:,:,1].mean((0,2)));v.close(meta['zero_per_arm'],z['tv'][:,:,0].mean((0,2)));v.close(meta['identity_per_arm'],z['identity_tv'].mean((0,2,3)))
    assert meta['array_bytes']==sum(a.nbytes for a in z.values())
    return dict(seconds=time.perf_counter()-begin,sensor_updates=numeric,maximum_error=v.MAX)

def fixtures(deadline):
    checks=[];rng=np.random.default_rng(75031);costs={}
    def timed(fn):
        start=time.perf_counter();value=fn();return value,time.perf_counter()-start
    for n in [2,3]:
        deadline();g=m.geometry(n);p=m.detector(1);small=dict(g);small['ids']=g['ids'][np.linspace(0,len(g['ids'])-1,12,dtype=int)];small['counts']=np.stack([(small['ids']//4==j).sum(1) for j in range(9)],1)
        v.validate_geometry(g);checks.append('independent_canonical_geometry_n'+str(n))
        total=np.zeros(12)
        for count in range(n+1):
            for sites in itertools.combinations_with_replacement(range(9),count):
                y=np.bincount(sites,minlength=9);l=m.likelihood(y,p,small);v.close(l,v.likelihood(y,p,small));total+=l
        v.close(total,np.ones(12));checks.append('all_likelihood_outcomes_n'+str(n))
        q=rng.random(36**n);q/=q.sum();u=m.commands(n,3)
        y=np.zeros(9,dtype=int);y[:n]=1
        a,ps=timed(lambda:m.dense_step(q,u,g));b,ass=timed(lambda:v.step(q,u,n));v.close(a,b)
        _,pl=timed(lambda:m.likelihood(y,p,g));_,al=timed(lambda:v.likelihood(y,p,g))
        _,pr=timed(lambda:m.read_dense(q,g));_,ar=timed(lambda:v.read(q,g))
        costs[str(n)]=dict(producer=48*ps+16*pl+16*pr,auditor=48*ass+16*al+16*ar,operations=[])
        zero=m.likelihood(np.zeros(9,dtype=int),p,g);assert np.max(abs(zero-1))>.01;checks.append('missing_not_zero_n'+str(n))
        # Full capacities and maximum compatible distinct-detection branches.
        for k in m.KS:
            w=rng.random(k);w/=w.sum();f=rng.random((k,n,36));f/=f.sum(-1,keepdims=True);y=np.zeros(9,dtype=int);y[:n]=1
            ff,pstep=timed(lambda:m.factor_step(f,u,g));af,astep=timed(lambda:v.factors(f,u));v.close(ff,af)
            begin=time.perf_counter();raw,b,paths=m.branches(w,ff,y,p);post,indices,record=m.select(raw,b,k);psensor=time.perf_counter()-begin
            r,b2=v.branch_values(w,af,y,p);v.close(raw,r);v.close(b,b2);assert len(paths)==math.factorial(n)
            z={f'x_{key}':val for key,val in zip(['raw','groups','first','selected','w','f'],[raw,*indices,*post])};_,asensor=timed(lambda:audit_sensor(w,f,u,y,p,k,z,'x_',g))
            _,pread=timed(lambda:m.read_mixture(w,f,g));_,aread=timed(lambda:v.mixture_read(w,f,g))
            costs[str(n)]['producer']+=48*pstep+16*psensor+16*pread
            costs[str(n)]['auditor']+=32*astep+16*asensor+16*aread
            costs[str(n)]['operations'].append(dict(k=k,producer=[pstep,psensor,pread],auditor=[astep,asensor,aread]))
            checks.append(f'full_capacity_n{n}_k{k}')
        w,f=m.project(q,n);_,ps=timed(lambda:m.factor_step(f,u,g));_,ass=timed(lambda:v.factors(f,u));_,pr=timed(lambda:m.read_mixture(w,f,g));_,ar=timed(lambda:v.mixture_read(w,f,g))
        costs[str(n)]['producer']+=32*ps+16*pr;costs[str(n)]['auditor']+=32*ass+16*ar
    # Exact two-object unpruned filter equivalence on the declared physical path.
    g=m.geometry(2);p=m.detector(1);path,hu,pu,du=m.path(2,75001);y=m.observe(path,du,p);q=m.expand(*m.initial(2));w,f=m.initial(2)
    for t in range(1,5):
        u=m.commands(2,t);q=m.dense_step(q,u,g)*m.likelihood(y[t-1],p,g);q/=q.sum();f=m.factor_step(f,u,g);(w,f),_,r=m.sensor(w,f,y[t-1],p,4096);assert abs(r['omitted'])<=1e-10 and len(w)<4096;v.close(q,m.expand(w,f))
    checks.append('unpruned_dense_equality')
    # Same current occupancy, distinct identity assignment, prescribed coded future.
    qa=np.zeros(1296);qb=qa.copy();qa[np.ravel_multi_index((0,16),(36,36))]=1;qb[np.ravel_multi_index((16,0),(36,36))]=1
    v.close(m.read_dense(qa,g)[0],m.read_dense(qb,g)[0]);u=m.commands(2,1)
    a=m.read_dense(m.dense_step(qa,u,g),g)[0];b=m.read_dense(m.dense_step(qb,u,g),g)[0]
    assert .5*abs(a-b).sum()>.01;checks.append('coded_h1_identity_assignment_distinguishes')
    # Exact overlap multiplicity, zero-evidence and stable ties.
    y=np.zeros(9,dtype=int);y[0]=2;assert len(m.assignment_paths(2,y))==1
    w=np.ones(1);f=np.zeros((1,2,36));f[:,:,0]=1;y[:]=0;y[8]=1
    post,_,r=m.sensor(w,f,y,np.ones(9),8);assert r['support_failure'] and not len(post[0]);checks.append('zero_evidence_explicit')
    raw=np.ones(3);b=np.zeros((3,2,36));b[0,:,0]=1;b[1,:,1]=1;b[2,:,2]=1
    _,ix,_=m.select(raw,b,2);assert np.array_equal(ix[2],[0,1]);checks.append('stable_weight_tie')
    # Exercise the same producer prefix path with changed unavailable future observations.
    from experiment import run_case,query
    path,hu,pu,du=m.path(2,75001);obs=m.observe(path,du,m.detector(0));changed=obs.copy();changed[4:]=0
    za,_=run_case(2,75001,0,deadline,obs,4);zb,_=run_case(2,75001,0,deadline,changed,4)
    for key in za:
        if key!='observations':assert np.array_equal(za[key],zb[key]),('causal_prefix',key)
    q=za['q'][0];states=[(za[f't4_k{k}_w'],za[f't4_k{k}_f']) for k in m.KS];g=m.geometry(2)
    before=[q.copy(),*[x.copy() for state in states for x in state]];a=query(q,states,g);b=query(q,states,g)
    for x,y in zip(a,b):assert np.array_equal(x,y)
    for x,y in zip(before,[q,*[x for state in states for x in state]]):assert np.array_equal(x,y)
    checks.append('causal_prefix_repeat_and_immutable_query')
    return dict(checks=checks,maximum_error=v.MAX,structural_case_seconds=costs)
