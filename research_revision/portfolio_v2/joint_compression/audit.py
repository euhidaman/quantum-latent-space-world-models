"""Independent saved-core spectral, tree and forecast audit; no refitting."""
import itertools
from pathlib import Path
import numpy as np
import replay
from runtime import M,OUT,main,target,deadline,progress
TOL=1e-10

def close(a,b,spectral=False):
    assert np.shape(a)==np.shape(b) and np.isfinite(a).all() and np.isfinite(b).all()
    diff=abs(np.asarray(a)-b);bound=TOL+(1e-8*abs(b) if spectral else 0)
    assert np.all(diff<=bound),(float(diff.max()),float(np.max(bound)))
    return float(diff.max())

def contraction(cores):
    n=len(cores);args=[]
    for i,c in enumerate(cores):args.extend([c,[i,n+1+i,i+1]])
    args.append(list(range(n+1,2*n+1)));return np.einsum(*args,optimize=True).reshape(-1)

def spectra_check(cores,spectra,value,n,rank):
    carry=value.reshape(1,-1);errors=[]
    for j,g in enumerate(cores[:-1]):
        matrix=carry.reshape(g.shape[0]*6,-1);k=min(rank,*matrix.shape)
        assert g.shape==(matrix.shape[0]//6,6,k)
        u=g.reshape(-1,k);close(u.T@u,np.eye(k),True)
        eigen=np.linalg.eigvalsh(matrix@matrix.T)[::-1];eigen=np.maximum(eigen,0)[:min(matrix.shape)]
        close(spectra[j]**2,eigen,True);assert np.all(spectra[j]>=0) and np.all(np.diff(spectra[j])<=0)
        projected=u.T@matrix;residual=matrix-u@projected
        errors.append(close(np.array((residual**2).sum()),np.array((spectra[j][k:]**2).sum()),True))
        close(u.T@residual,np.zeros_like(projected),True);carry=projected
    close(cores[-1],carry.reshape(cores[-1].shape),True)
    return max(errors,default=0.)

def paired_marginals(q,states,n):
    singles=[];pairs={};weights={}
    for i in range(n):singles.append(np.array([q[states[:,i]==v].sum() for v in range(6)]))
    for i,j in itertools.combinations(range(n),2):
        a=np.zeros((6,6));np.add.at(a,(states[:,i],states[:,j]),q);pairs[i,j]=a
        total=0.
        for x,y in itertools.product(range(6),repeat=2):
            if a[x,y]>0:total+=a[x,y]*np.log(a[x,y]/(singles[i][x]*singles[j][y]))
        weights[i,j]=total
    return np.array(singles),pairs,weights

def verify_tree(q,p,edges,tables,root,weight,states,n):
    single,pair,w=paired_marginals(q,states,n);close(root,single[0]);assert set(edges[:,1])==set(range(1,n))
    visited={0}
    for parent,child in edges:
        assert parent in visited and child not in visited;visited.add(int(child))
    value=root[states[:,0]].copy();selected=0.
    for (parent,child),table in zip(edges,tables):
        assert table.min()>=0;close(table.sum(1),np.ones(6))
        joint=pair[tuple(sorted((parent,child)))];joint=joint if parent<child else joint.T
        for x in range(6):close(table[x],joint[x]/single[parent,x] if single[parent,x]>0 else np.full(6,1/6))
        value*=table[states[:,parent],states[:,child]];selected+=w[tuple(sorted((parent,child)))]
    close(value,p);close(np.array(p.sum()),np.array(1.))
    ps,pp,_=paired_marginals(p,states,n);close(ps,single)
    for i,j in edges:close(pp[tuple(sorted((i,j)))],pair[tuple(sorted((i,j)))])
    scores=[]
    for candidate in itertools.combinations(w,n-1):
        seen={0}
        for _ in range(n):
            for i,j in candidate:
                if i in seen or j in seen:seen.update([i,j])
        if len(seen)==n:scores.append(sum(w[e] for e in candidate))
    assert len(scores)==n**(n-2);close(np.array(selected),np.array(max(scores)));close(np.array(weight),np.array(selected))

def checks():
    import core
    fixture=np.arange(1.,6**4+1);fixture/=fixture.sum();errors=[]
    for root in [False,True]:
        v=np.sqrt(fixture) if root else fixture;cores,s=core.decompose(v,4,36)
        errors.append(close(contraction(cores),v));spectra_check(cores,s,v,4,36)
        p,_=core.decode(cores,root);close(p,fixture)
        gauged=[x.copy() for x in cores];scale=np.linspace(1.,2.,cores[0].shape[-1])
        gauged[0]*=scale[None,None,:];gauged[1]/=scale[:,None,None]
        close(contraction(gauged),contraction(cores));close(core.decode(gauged,root)[0],p)
        if root:
            neg=[x.copy() for x in cores];neg[-1]*=-1;close(core.decode(neg,True)[0],p)
    for n in [2,3,4]:
        g=core.process.geometry(n);q=np.zeros(6**n);q[0]=1;p,e,t,r,w=core.tree(q,g);s,_,_,_=replay.space(n)
        verify_tree(q,p,e,t,r,w,s,n)
    return dict(full_rank_reconstruction=True,internal_bond_gauge=True,amplitude_global_sign=True,zero_marginal_tree=True,maximum_fixture_error=max(errors))

def schemas(z,ref,n):
    S=6**n;O=len(ref['outcomes']);expected={'probabilities':((64,4,8,S),np.float64),'forecasts':((64,4,8,2,3,O),np.float64),
      'state_tv':((64,4,8),np.float64),'state_h2':((64,4,8),np.float64),'state_l2':((64,4,8),np.float64),
      'tree_edges':((64,4,n-1,2),np.int64),'tree_tables':((64,4,n-1,6,6),np.float64),'tree_root':((64,4,6),np.float64),'tree_weight':((64,4),np.float64),
      'raw_diagnostics':((64,4,4,5),np.float64),'case':((64,2),np.int64),'outcomes':((O,6),np.int64)}
    for arm in ['root2','direct2','root4','direct4']:
        rank=int(arm[-1]);left=1
        for j in range(n-1):
            rows=left*6;cols=6**(n-j-1);k=min(rank,rows,cols)
            expected[f'{arm}_core{j}']=((64,4,left,6,k),np.float64);expected[f'{arm}_spectrum{j}']=((64,4,min(rows,cols)),np.float64);left=k
        expected[f'{arm}_core{n-1}']=((64,4,left,6,1),np.float64)
    assert set(z)==set(expected)
    for k,(shape,dtype) in expected.items():assert z[k].shape==shape and z[k].dtype==dtype and np.isfinite(z[k]).all(),k
    close(z['case'],ref['case']);close(z['outcomes'],ref['outcomes'])
    for k in ['probabilities','forecasts']:assert z[k].min()>=0;close(z[k].sum(-1),np.ones(z[k].shape[:-1]))

def audit_one(z,ref,n,record):
    schemas(z,ref,n);states,counts,out,idx=replay.space(n);errors=[];spectral_errors=[]
    for case in range(64):
        progress('audit_case',n=n,case=case,current_maximum=max(errors,default=0))
        for origin in range(4):
            deadline();q=ref['q'][case,origin];p=z['probabilities'][case,origin];close(p[:3],ref['approximations'][case,origin,[0,1,3]])
            verify_tree(q,p[3],z['tree_edges'][case,origin],z['tree_tables'][case,origin],z['tree_root'][case,origin],z['tree_weight'][case,origin],states,n)
            for ai,arm in enumerate(['root2','direct2','root4','direct4'],4):
                cores=[z[f'{arm}_core{j}'][case,origin] for j in range(n)];spec=[z[f'{arm}_spectrum{j}'][case,origin] for j in range(n-1)];root=arm.startswith('root')
                spectral_errors.append(spectra_check(cores,spec,np.sqrt(q) if root else q,n,int(arm[-1])))
                raw=contraction(cores);v=raw**2 if root else np.maximum(raw,0);mass=v.sum();assert mass>0
                normalized=v/mass;errors.append(close(normalized,p[ai]))
                diag=np.array([raw.sum(),np.linalg.norm(raw),-np.minimum(raw,0).sum(),mass,abs(normalized-(raw**2 if root else raw)).sum()]);close(diag,z['raw_diagnostics'][case,origin,ai-4])
                if arm=='root2':
                    doubled=[np.einsum('aib,cid->acibd',g,g).reshape(g.shape[0]**2,6,g.shape[2]**2) for g in cores]
                    square=contraction(doubled);errors.append(close(square/square.sum(),p[ai]))
            calculated=replay.query(p,n,idx,out);errors.append(close(calculated,z['forecasts'][case,origin]))
            close(calculated[:3],ref['forecasts'][case,origin,[0,1,3]])
            for key,value in dict(state_tv=.5*abs(p-q).sum(1),state_h2=.5*((np.sqrt(p)-np.sqrt(q))**2).sum(1),state_l2=np.sqrt(((p-q)**2).sum(1))).items():close(value,z[key][case,origin])
    f=z['forecasts'];tv=.5*abs(f-f[:,:,:1]).sum(-1);assert np.max(tv-z['state_tv'][:,:,:,None,None])<=TOL
    case_means=tv.mean((1,3,4));seed_means=case_means.reshape(16,4,8).mean(1)
    expected=dict(mean_tv=case_means.mean(0),per_condition_tv=case_means.reshape(16,4,8).mean(0),per_seed_tv=seed_means,seed_standard_error=seed_means.std(0,ddof=1)/4,
       per_plan_horizon_tv=tv.mean((0,1)),mean_state_tv=z['state_tv'].mean((0,1)),mean_state_h2=z['state_h2'].mean((0,1)),mean_state_l2=z['state_l2'].mean((0,1)),root2_minus_direct2_seed=seed_means[:,4]-seed_means[:,5],root2_minus_tree_seed=seed_means[:,4]-seed_means[:,3])
    for k,v in expected.items():close(np.array(record[k]),v)
    assert record['n']==n and record['array_bytes']==sum(z[k].nbytes for k in z)
    assert record['dense_probability_bytes']==8*6**n*8 and record['tree_raw_probabilities']==6+36*(n-1) and record['tree_edge_bytes']==(n-1)*16
    assert record['shared_geometry_bytes']==states.nbytes+counts.nbytes+out.nbytes+idx.nbytes+3*6*6*8
    for arm,count in record['tt_raw_coefficients'].items():assert count==sum(z[f'{arm}_core{j}'][0,0].size for j in range(n))
    assert set(record['tt_raw_coefficients'])=={'root2','direct2','root4','direct4'}
    assert record['control_timing']=='separate compression and query intervals per arm; shared loading/logging/storage excluded'
    for k in ['compression_seconds','query_seconds']:
        assert len(record[k])==8 and np.isfinite(record[k]).all() and min(record[k])>=0 and max(record[k])<80
    return dict(n=n,maximum_replay_error=max(errors),maximum_spectral_error=max(spectral_errors),posterior_count=256)

def work():
    m,r=target();rm,rr=target(M['reference']);result=[];fixture=checks()
    assert r['arms']==['exact','product','top32','tree','root2','direct2','root4','direct4'] and r['training'] is False
    assert (r['case_count'],r['independent_seed_blocks'],r['posterior_count'])==(192,16,768)
    assert r['horizons']==[1,2,4] and r['origins']==[4,8,12,16] and set(r['by_n'])==set(r['n_elapsed_seconds'])=={'2','3','4'}
    assert {p.name for p in Path(m['output_directory']).glob('*.npz')}=={'n2.npz','n3.npz','n4.npz'}
    assert set(r['checks'])==set(fixture)
    for k,v in fixture.items():
        if k=='maximum_fixture_error':assert np.isfinite(r['checks'][k]) and 0<=r['checks'][k]<=TOL and 0<=v<=TOL
        else:assert v is True and r['checks'][k] is True
    for n in [2,3,4]:
        with np.load(Path(m['output_directory'])/f'n{n}.npz',allow_pickle=False) as archive:z={k:archive[k] for k in archive.files}
        with np.load(Path(rm['output_directory'])/f'n{n}.npz',allow_pickle=False) as archive:ref={k:archive[k] for k in archive.files}
        result.append(audit_one(z,ref,n,r['by_n'][str(n)]))
    means=np.array(r['by_n']['4']['mean_tv']);expected={}
    for name,i in [('direct2',5),('tree',3)]:
        threshold=max(.002,.1*means[i]);expected[name]=dict(decrease=float(means[i]-means[4]),threshold=float(threshold),passed=bool(means[i]-means[4]>=threshold))
    expected['primary_passed']=all(v['passed'] for v in expected.values());assert expected==r['decisions']
    assert all(np.isfinite(v) and 0<v<80 for v in r['n_elapsed_seconds'].values())
    target();target(M['reference']);return dict(checks=fixture,audits=result,decisions=expected,scope='Independent saved-factor and tree/probability/query audit, no learned or recurrent model')

if __name__=='__main__':main(work)
