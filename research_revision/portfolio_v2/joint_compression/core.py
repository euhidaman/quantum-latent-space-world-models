"""Fixed constructive tensor/tree comparators; no training or external assets."""
import itertools,time
import numpy as np
import process
ARMS=('exact','product','top32','tree','root2','direct2','root4','direct4')
TOL=1e-10

def decompose(value,n,rank):
    carry=value.reshape(1,-1);cores=[];spectra=[];left=1
    for site in range(n-1):
        matrix=carry.reshape(left*6,-1);u,s,vh=np.linalg.svd(matrix,full_matrices=False)
        k=min(rank,len(s));cores.append(u[:,:k].reshape(left,6,k));spectra.append(s)
        carry=s[:k,None]*vh[:k];left=k
    cores.append(carry.reshape(left,6,1));return cores,spectra

def contract(cores):
    a=cores[0][0]
    for g in cores[1:]:a=np.tensordot(a,g,axes=([-1],[0]))
    return a[...,0].reshape(-1)

def decode(cores,root):
    raw=contract(cores);assert np.isfinite(raw).all()
    if root:v=raw*raw
    else:v=np.maximum(raw,0)
    mass=v.sum();assert mass>0 and np.isfinite(mass);p=v/mass
    return p,np.array([raw.sum(),np.linalg.norm(raw),-np.minimum(raw,0).sum(),mass,abs(p-(raw*raw if root else raw)).sum()])

def marginals(q,g):
    s=g['states'];n=g['n'];single=np.stack([np.bincount(s[:,i],weights=q,minlength=6) for i in range(n)])
    pair={};mi={}
    for i,j in itertools.combinations(range(n),2):
        joint=np.bincount(6*s[:,i]+s[:,j],weights=q,minlength=36).reshape(6,6);pair[i,j]=joint
        expected=single[i,:,None]*single[j,None,:];mask=joint>0;assert np.all(expected[mask]>0)
        mi[i,j]=float(np.sum(joint[mask]*np.log(joint[mask]/expected[mask])))
    return single,pair,mi

def tree(q,g):
    n=g['n'];single,pair,mi=marginals(q,g);components=list(range(n));edges=[]
    def find(x):
        while components[x]!=x:x=components[x]
        return x
    for (i,j),w in sorted(mi.items(),key=lambda x:(-x[1],x[0])):
        if find(i)!=find(j):components[find(j)]=find(i);edges.append((i,j))
    adj={i:[] for i in range(n)}
    for i,j in edges:adj[i].append(j);adj[j].append(i)
    queue=[0];seen={0};oriented=[];tables=[]
    for parent in queue:
        for child in sorted(adj[parent]):
            if child in seen:continue
            seen.add(child);queue.append(child);oriented.append((parent,child))
            joint=pair[min(parent,child),max(parent,child)]
            if parent>child:joint=joint.T
            table=np.full((6,6),1/6);mask=single[parent]>0;table[mask]=joint[mask]/single[parent,mask,None];tables.append(table)
    s=g['states'];v=single[0,s[:,0]].copy()
    for (i,j),t in zip(oriented,tables):v*=t[s[:,i],s[:,j]]
    assert abs(v.sum()-1)<=TOL
    return v,np.array(oriented,dtype=np.int64),np.array(tables),single[0],sum(mi[tuple(sorted(e))] for e in edges)

def metrics(p,q):
    return dict(state_tv=.5*abs(p-q).sum(-1),state_h2=.5*((np.sqrt(p)-np.sqrt(q))**2).sum(-1),state_l2=np.linalg.norm(p-q,axis=-1))

def summarize(z):
    f=z['forecasts'];tv=.5*abs(f-f[:,:,:1]).sum(-1)
    assert np.max(tv-z['state_tv'][:,:,:,None,None])<=TOL
    percase=tv.mean((1,3,4));seed=percase.reshape(16,4,8).mean(1)
    return dict(mean_tv=percase.mean(0).tolist(),per_condition_tv=percase.reshape(16,4,8).mean(0).tolist(),per_seed_tv=seed.tolist(),seed_standard_error=(seed.std(0,ddof=1)/4).tolist(),
        per_plan_horizon_tv=tv.mean((0,1)).tolist(),mean_state_tv=z['state_tv'].mean((0,1)).tolist(),mean_state_h2=z['state_h2'].mean((0,1)).tolist(),mean_state_l2=z['state_l2'].mean((0,1)).tolist(),
        root2_minus_direct2_seed=(seed[:,4]-seed[:,5]).tolist(),root2_minus_tree_seed=(seed[:,4]-seed[:,3]).tolist())

def decisions(summary):
    means=summary['mean_tv'];r={}
    for name,idx in [('direct2',5),('tree',3)]:
        threshold=max(.002,.1*means[idx]);r[name]=dict(decrease=means[idx]-means[4],threshold=threshold,passed=bool(means[idx]-means[4]>=threshold))
    r['primary_passed']=all(v['passed'] for v in r.values());return r

def evaluate_n(reference,n,deadline,progress):
    g=process.geometry(n);records={k:[] for k in ['probabilities','forecasts','state_tv','state_h2','state_l2','tree_edges','tree_tables','tree_root','tree_weight','raw_diagnostics']}
    for arm in ['root2','direct2','root4','direct4']:
        for j in range(n):records[f'{arm}_core{j}']=[]
        for j in range(n-1):records[f'{arm}_spectrum{j}']=[]
    compress=np.zeros(8);query=np.zeros(8)
    for case in range(64):
        progress('compression_case',n=n,case=case)
        for origin in range(4):
            deadline();q=reference['q'][case,origin];start=time.monotonic();tensor=q.reshape((6,)*n)
            marg=[tensor.sum(tuple(j for j in range(n) if j!=i)) for i in range(n)]
            prod=np.prod(np.stack([m[g['states'][:,i]] for i,m in enumerate(marg)]),axis=0);compress[1]+=time.monotonic()-start
            start=time.monotonic();order=np.lexsort((np.arange(len(q)),-q))[:32];top=np.zeros_like(q);top[order]=q[order]/q[order].sum();compress[2]+=time.monotonic()-start
            p=[q,prod,top];start=time.monotonic();v,edges,tables,root,weight=tree(q,g);compress[3]+=time.monotonic()-start;p.append(v)
            records['tree_edges'].append(edges);records['tree_tables'].append(tables);records['tree_root'].append(root);records['tree_weight'].append(weight);diag=[]
            for index,(name,rank,isroot) in enumerate([('root2',2,True),('direct2',2,False),('root4',4,True),('direct4',4,False)],4):
                start=time.monotonic();cores,spectra=decompose(np.sqrt(q) if isroot else q,n,rank);v,d=decode(cores,isroot);compress[index]+=time.monotonic()-start;p.append(v);diag.append(d)
                for j,c in enumerate(cores):records[f'{name}_core{j}'].append(c)
                for j,s in enumerate(spectra):records[f'{name}_spectrum{j}'].append(s)
            p=np.array(p);assert p.min()>=0 and np.max(abs(p.sum(1)-1))<=TOL
            records['probabilities'].append(p);records['raw_diagnostics'].append(diag)
            for key,v in metrics(p,q).items():records[key].append(v)
            forecasts=[]
            for arm in range(8):
                start=time.monotonic();forecasts.append(process.forecasts(p[arm:arm+1],g)[0]);query[arm]+=time.monotonic()-start
            records['forecasts'].append(forecasts)
    arrays={}
    for key,values in records.items():
        v=np.array(values);arrays[key]=v.reshape((64,4)+v.shape[1:]);assert np.isfinite(v).all(),key
    arrays['case']=reference['case'];arrays['outcomes']=reference['outcomes']
    for key in ['probabilities','forecasts']:
        assert arrays[key].min()>=0 and arrays[key].max()<=1+TOL and np.max(abs(arrays[key].sum(-1)-1))<=TOL,key
    for key in ['state_tv','state_h2']:assert arrays[key].min()>=0 and arrays[key].max()<=1+TOL,key
    assert arrays['state_l2'].min()>=0
    summary=summarize(arrays)
    summary.update(n=n,compression_seconds=compress.tolist(),query_seconds=query.tolist(),array_bytes=sum(v.nbytes for v in arrays.values()),dense_probability_bytes=8*6**n*8,
        tt_raw_coefficients={name:sum(arrays[f'{name}_core{j}'][0,0].size for j in range(n)) for name in ['root2','direct2','root4','direct4']},tree_raw_probabilities=6+36*(n-1),tree_edge_bytes=(n-1)*2*8,
        shared_geometry_bytes=sum(v.nbytes for v in g.values() if isinstance(v,np.ndarray)),control_timing='separate compression and query intervals per arm; shared loading/logging/storage excluded')
    return arrays,summary
