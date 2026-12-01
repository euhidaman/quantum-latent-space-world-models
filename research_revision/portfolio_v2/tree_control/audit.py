"""Independent saved-output audit: no import of producer or repeated SVD/fitting."""
import os,time,json,hashlib,resource,traceback
from pathlib import Path
import numpy as np
import scipy.linalg
ROOT=Path(__file__).resolve().parent;M=json.loads((ROOT/'manifest.json').read_text());OUT=Path(M['output_directory']);START=time.monotonic()
ARMS=['root2','root4','direct2','direct4','product','pf128','pf512','tree']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def transition(q,n,pair,c):
    i,j=map(int,pair)
    # Independent tensor-axis flips and scatter of the classical controlled permutation.
    out=(1-c)*q.copy();old=np.arange(len(q));flip=((old//(2**(n-1-i)))%2)*(2**(n-1-j))
    np.add.at(out,old^flip,c*q)
    tensor=out.reshape([2]*n)
    for axis in range(n):tensor=.97*tensor+.03*np.flip(tensor,axis=axis)
    return tensor.ravel()
def density(cores):
    x=np.ones((1,1))
    for a in cores:x=np.einsum('ir,rjs->ijs',x,a).reshape(-1,a.shape[-1])
    return x[:,0]
def forecast(q,n,actions,t,c):
    idx=np.arange(len(q));p=q.copy();result=[]
    pairs=[(j,k) for j in range(n) for k in range(j+1,n)]
    for h in (1,2,3,4):
        p=transition(p,n,actions[t+h],c)
        if h in (1,4):
            rows=[]
            for i,j in pairs:
                labels=2*((idx//2**(n-1-i))%2)+((idx//2**(n-1-j))%2)
                rows.append([float(p[labels==v].sum()) for v in range(4)])
            result.append(rows)
    return np.array(result)
def kl(p,q):
    d=p.shape[-1];p=p*(1-1e-10)+1e-10/d;q=q*(1-1e-10)+1e-10/d
    return (p*(np.log(p)-np.log(q))).sum(axis=-1)
def tree_audit(p,n,bits,parents,root,cond):
    assert parents.dtype==np.int16 and parents.shape==(n,) and parents[0]==-1
    assert root.shape==(2,) and cond.shape==(n-1,2,2)
    assert root.min()>0 and cond.min()>0 and abs(root.sum()-1)<1e-12 and np.max(abs(cond.sum(-1)-1))<1e-12
    marg=np.array([[p[bits[:,i]==b].sum() for b in (0,1)] for i in range(n)])
    pair={};w=np.zeros((n,n))
    for i in range(n):
        for j in range(i+1,n):
            tab=np.array([[p[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
            pair[i,j]=tab;w[i,j]=w[j,i]=np.sum(tab*(np.log(tab)-np.log(marg[i,:,None])-np.log(marg[j,None,:])))
    # Prim's algorithm verifies optimal weight independently of producer Kruskal/tie topology.
    assert np.isfinite(w).all()
    reached={0};optimal=0.
    while len(reached)<n:
        choices=[(w[i,j],i,j) for i in sorted(reached) for j in range(n) if j not in reached]
        val,i,j=max(choices,key=lambda a:(a[0],-a[1],-a[2]));optimal+=val;reached.add(j)
    selected=0.;q=root[bits[:,0]].copy();table_error=float(np.max(abs(root-marg[0])))
    for j in range(1,n):
        i=int(parents[j]);assert 0<=i<n and i!=j;seen={j};node=j
        while node!=0:
            node=int(parents[node]);assert 0<=node<n and node not in seen;seen.add(node)
        selected+=w[i,j];tab=pair[min(i,j),max(i,j)];tab=tab if i<j else tab.T
        table_error=max(table_error,float(np.max(abs(cond[j-1]-tab/marg[i,:,None]))));q*=cond[j-1,bits[:,i],bits[:,j]]
    assert abs(optimal-selected)<1e-12 and table_error<1e-12 and abs(q.sum()-1)<1e-12
    q/=q.sum();edge_error=0.
    for j in range(1,n):
        i=int(parents[j]);tab=np.array([[q[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
        target=pair[min(i,j),max(i,j)];target=target if i<j else target.T;edge_error=max(edge_error,float(np.max(abs(tab-target))))
    objective=float(np.sum(p*(np.log(p)-np.log(q))));identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-selected)
    assert abs(identity-objective)<1e-10 and edge_error<1e-10
    return q,dict(projection_kl=objective,mi_weight=selected,mi_min=min(w[i,j] for i in range(n) for j in range(i+1,n)),mi_max=max(w[i,j] for i in range(n) for j in range(i+1,n)),tree_identity_error=abs(identity-objective),selected_edge_error=edge_error)

def tree_fixture():
    # Independent Prufer enumeration on n4 verifies KL-optimality identity with full tree family.
    import itertools
    n=4;bits=np.array([[(i//2**(n-1-j))%2 for j in range(n)] for i in range(16)])
    p=np.arange(1,17,dtype=float);p/=p.sum();marg=np.array([[p[bits[:,i]==b].sum() for b in (0,1)] for i in range(n)])
    errors=[];objectives=[];weights=[]
    for seq in itertools.product(range(n),repeat=n-2):
        degree=[1+seq.count(i) for i in range(n)];edges=[]
        for v in seq:
            leaf=next(i for i in range(n) if degree[i]==1);edges.append((leaf,v));degree[leaf]-=1;degree[v]-=1
        remaining=[i for i in range(n) if degree[i]==1];edges.append(tuple(remaining));q=np.prod([marg[i,bits[:,i]] for i in range(n)],axis=0);total=0.
        for i,j in edges:
            tab=np.array([[p[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
            q*=tab[bits[:,i],bits[:,j]]/(marg[i,bits[:,i]]*marg[j,bits[:,j]])
            total+=float(np.sum(tab*np.log(tab/(marg[i,:,None]*marg[j,None,:]))))
        obj=float(np.sum(p*np.log(p/q)));identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-total)
        assert abs(q.sum()-1)<1e-12;errors.append(abs(obj-identity));objectives.append(obj);weights.append(total)
    assert len(errors)==16 and max(errors)<1e-10 and abs(min(objectives)-objectives[int(np.argmax(weights))])<1e-10
    return dict(prufer_count=16,identity_error=max(errors))

def main():
    report=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],case_count=0,max_replay=0.,max_metric=0.,mask_pair_hashes=True)
    assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid()
    assert {p.name for p in OUT.iterdir()}=={'dependencies.json'}
    target=M['target']
    for label in ('report','manifest','allocation','accounting'):
        ref=target[label];rp=Path(ref['path']);assert rp.resolve()==rp and rp.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'));assert sha(rp)==ref['sha256']
    ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
    job=next(j for j in ledger['jobs'] if j['job_id']==target['job_id'])
    assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
    assert job['run_directory']==str(Path(target['manifest']['path']).parent)
    assert job['accounting_receipt']==target['accounting']['path']
    receipt=json.loads(Path(target['accounting']['path']).read_text());line=next(z for z in receipt['sacct_stdout'].splitlines() if z.split('|')[0]==job['job_id']);fields=line.split('|')
    assert fields[1:3]==['euhid','rrg-lajoiepy_cpu'] and fields[4]=='COMPLETED' and fields[6]=='1' and fields[8]=='0:0'
    from approved_routing import validate_actual_route
    validate_actual_route('rrg-lajoiepy_cpu','cpubase_bycore_b1',fields[3]);assert 'gres/gpu' not in fields[7]
    allocation=json.loads(Path(target['allocation']['path']).read_text());assert allocation['status']=='passed' and allocation['job_id']==job['job_id']
    assert allocation['manifest_sha256']==job['manifest_sha256']==target['manifest']['sha256']
    path=Path(target['report']['path']);assert sha(path)==target['report']['sha256'];pr=json.loads(path.read_text());assert pr['status']=='passed'
    manifest=Path(target['manifest']['path']);assert sha(manifest)==target['manifest']['sha256'];pm=json.loads(manifest.read_text());assert pm['request']==job['request'] and pr['job_id']==job['job_id']
    for key,value in pm['sha256'].items():assert sha(manifest.parent/key)==value
    for x in pr['created_files']:assert sha(x['path'])==x['sha256']
    pairhash={};summary={};maxerr=0.;maxmetric=0.
    try:
        report['tree_fixture']=tree_fixture()
        assert len(pr['cases'])==48
        expected={(n,graph,s,e,g) for n in (8,12) for graph in ('complete',) for s in (2707,4903,6101) for e in range(4) for g in (0,8)}
        actual={(z['n'],z['graph'],z['seed'],z['episode'],z['gap']) for z in pr['cases']};assert actual==expected
        artifacts={z['artifact']['path'] for z in pr['cases']};assert len(artifacts)==48
        assert {z['path'] for z in pr['created_files']}==artifacts|{str(Path(pm['output_directory'])/'dependencies.json')}
        for row in pr['cases']:
            if time.monotonic()-START>165:raise TimeoutError('audit165s diagnostic boundary')
            assert set(row['metrics'])==set(ARMS)
            assert len(row['diagnostics'])==9*24 and {(d['arm'],d['t']) for d in row['diagnostics']}=={(a,t) for a in ['oracle']+ARMS for t in range(24)}
            n,c=row['n'],row['c'];idx=np.arange(2**n);bits=np.array([[(i//2**(n-1-j))%2 for j in range(n)] for i in idx]);mu=.2+.6*np.arange(n)/(n-1);prior=np.prod(np.where(bits,mu,1-mu),axis=1)
            ap=Path(row['artifact']['path']);assert sha(ap)==row['artifact']['sha256']
            assert ap.parent==Path(pm['output_directory']) and ap.resolve()==ap
            with np.load(ap,allow_pickle=False) as archive:data={k:archive[k] for k in archive.files}
            keys={'actions','latent','observed','mask','prior'}|{a+suffix for a in ['oracle']+ARMS for suffix in ('_posterior','_forecast')}
            keys|={f'{a}_core_{t}_{k}' for a in ('root2','root4','direct2','direct4') for t in range(24) for k in range(n)}
            keys|={f'{a}_particles_{t}' for a in ('pf128','pf512') for t in range(24)}
            keys|={f'tree_{label}_{t}' for label in ('parents','root','conditionals') for t in range(24)}
            assert set(data)==keys and np.max(abs(data['prior']-prior))<1e-14
            assert all(np.isfinite(a).all() for a in data.values())
            assert sum(a.nbytes for a in data.values())==row['retained_array_bytes'] and ap.stat().st_size==row['artifact_bytes']
            for arm in ['oracle']+ARMS:assert data[arm+'_forecast'].shape==(12,2,n*(n-1)//2,4)
            def finite(v):
                if isinstance(v,dict):return all(finite(x) for x in v.values())
                if isinstance(v,list):return all(finite(x) for x in v)
                if isinstance(v,(int,float)):return bool(np.isfinite(v))
                return True
            assert finite(row)
            assert data['actions'].shape==(28,2) and ((0<=data['actions'])&(data['actions']<n)).all() and (data['actions'][:,0]<data['actions'][:,1]).all()
            assert c==.8 and row['graph'] in ('line','complete')
            assert data['observed'].shape==(24,) and np.isin(data['observed'],[0,1]).all()
            assert data['latent'].shape==(24,) and ((0<=data['latent'])&(data['latent']<len(idx))).all()
            generator=np.random.default_rng(row['seed']+100000*n+row['episode'])
            edges=[(i,i+1) for i in range(n-1)] if row['graph']=='line' else [(i,j) for i in range(n) for j in range(i+1,n)]
            acts=np.array([edges[int(u*len(edges))] for u in generator.random(28)]);assert np.array_equal(acts,data['actions']);hidden=int(generator.choice(idx,p=prior));ys=[];xs=[]
            for time_index in range(24):
                aidx,bidx=map(int,acts[time_index]);flag=generator.random()<c
                if flag:hidden=hidden^(((hidden//2**(n-1-aidx))%2)*2**(n-1-bidx))
                for bit in range(n):
                    if generator.random()<.03:hidden=hidden^(2**bit)
                y=(hidden//2**(n-1-aidx))%2
                if time_index%2:y=y^((hidden//2**(n-1-bidx))%2)
                y=y^int(generator.random()<.1);xs.append(hidden);ys.append(y)
            assert np.array_equal(xs,data['latent']) and np.array_equal(ys,data['observed'])
            key=(n,row['graph'],row['seed'],row['episode']);th=hashlib.sha256(data['actions'].tobytes()+data['latent'].tobytes()+data['observed'].tobytes()).hexdigest();assert th==row['trajectory_sha256']
            if key in pairhash:assert pairhash[key]==th
            pairhash[key]=th
            assert np.array_equal(data['mask'],[not(row['gap']==8 and 8<=t<16) for t in range(24)])
            for arm in ['oracle']+ARMS:
                post=data[arm+'_posterior'];assert post.shape==(24,len(idx));assert np.min(post)>=0 and np.max(abs(post.sum(-1)-1))<1e-10
                prev=prior.copy()
                if arm.startswith('pf'):
                    stream=row['seed']+100000*n+row['episode']+int(arm[2:])+7000000
                    rng=np.random.default_rng(stream);audit_particles=rng.choice(idx,size=int(arm[2:]),p=prior)
                for t in range(24):
                    i,j=map(int,data['actions'][t]);sensor=bits[:,i] if t%2==0 else bits[:,i]^bits[:,j];like=np.where(sensor==data['observed'][t],.9,.1) if data['mask'][t] else np.ones(len(idx))
                    # Oracle/TT/product update checks use own prior; particles audited from saved state.
                    if not arm.startswith('pf'):
                        native=transition(prev,n,(i,j),c)*like;native/=native.sum()
                        if arm=='oracle':expected=native
                        elif arm=='tree':
                            expected,tree_metrics=tree_audit(native,n,bits,data[f'tree_parents_{t}'],data[f'tree_root_{t}'],data[f'tree_conditionals_{t}'])
                            diag=next(v for v in row['diagnostics'] if v['arm']==arm and v['t']==t)
                            assert diag['coefficients']==4*n-2 and diag['independent_continuous_parameters']==2*n-1 and diag['topology_bytes']==2*n
                            for key,value in tree_metrics.items():maxmetric=max(maxmetric,abs(value-diag[key]))
                        elif arm=='product':
                            marg=native@bits;expected=np.prod(np.where(bits,marg,1-marg),axis=1);expected/=expected.sum()
                        else:
                            cores=[data[f'{arm}_core_{t}_{k}'] for k in range(n)];a=density(cores)
                            rank=int(arm[-1]);left=1
                            for cut,core in enumerate(cores):
                                right=1 if cut==n-1 else min(rank,2**(cut+1),2**(n-cut-1))
                                assert core.shape==(left,2,right)
                                if cut<n-1:assert np.max(abs(core.reshape(left*2,right).T@core.reshape(left*2,right)-np.eye(right)))<1e-10
                                left=right
                            if n==8 and row['seed']==2707 and row['episode']==0 and row['gap']==0 and t<2:
                                source=np.sqrt(native) if arm.startswith('root') else native
                                rest=source.copy();independent=[];left=1
                                for cut in range(n-1):
                                    u,s,v=scipy.linalg.svd(rest.reshape(left*2,-1),full_matrices=False,lapack_driver='gesvd');k=min(rank,len(s));independent.append(u[:,:k].reshape(left,2,k));rest=s[:k,None]*v[:k];left=k
                                independent.append(rest.reshape(left,2,1));assert np.max(abs(density(independent)-a))<1e-9
                            expected=a*a if arm.startswith('root') else np.maximum(a,0);expected/=expected.sum()
                            diag=next(v for v in row['diagnostics'] if v['arm']==arm and v['t']==t)
                            assert sum(x.size for x in cores)==diag['coefficients']
                            residual=np.linalg.norm((np.sqrt(native) if arm.startswith('root') else native)-a);maxmetric=max(maxmetric,abs(residual-diag['residual_l2']))
                            if arm.startswith('root'):
                                bound=np.linalg.norm(np.sqrt(native)-a/np.linalg.norm(a));assert .5*np.abs(native-expected).sum()<=bound+1e-9
                            else:maxmetric=max(maxmetric,abs(float(-a[a<0].sum())-diag['negative_mass']))
                    else:
                        control=(audit_particles//2**(n-1-i))%2
                        audit_particles=audit_particles^((rng.random(len(audit_particles))<c).astype(int)*control*2**(n-1-j))
                        for bit in range(n):audit_particles=audit_particles^((rng.random(len(audit_particles))<.03).astype(int)*2**bit)
                        if data['mask'][t]:
                            weights=like[audit_particles];cumulative=np.cumsum(weights/np.sum(weights));cumulative[-1]=1.
                            locations=(np.arange(len(audit_particles))+rng.random())/len(audit_particles)
                            audit_particles=audit_particles[np.searchsorted(cumulative,locations)]
                        particles=data[f'{arm}_particles_{t}'];assert ((particles>=0)&(particles<len(idx))).all();assert np.array_equal(audit_particles,particles)
                        assert len(particles)==int(arm[2:]);expected=np.bincount(particles,minlength=len(idx))/len(particles)
                    diag=next(v for v in row['diagnostics'] if v['arm']==arm and v['t']==t)
                    assert diag['dense_posterior_bytes']==post[t].nbytes
                    if arm.startswith('pf'):
                        assert diag['coefficients']==len(particles) and diag['native_storage_bytes']==8*len(particles) and diag['packed_artifact_bytes']==particles.nbytes
                    elif arm=='tree':
                        assert diag['factor_storage_bytes']==8*(4*n-2) and diag['topology_bytes']==data[f'tree_parents_{t}'].nbytes
                    elif arm in ('oracle','product'):

                        assert diag['coefficients']==(len(idx) if arm=='oracle' else n)
                        assert diag['factor_storage_bytes']==8*diag['coefficients']
                    else:assert diag['factor_storage_bytes']==sum(x.nbytes for x in cores)
                    maxerr=max(maxerr,float(np.max(np.abs(expected-post[t]))));prev=post[t]
                # Replay saved forecast via a distinct tensor-axis transition implementation.
                f=np.array([forecast(post[t],n,data['actions'],t,c) for t in range(8,20)])
                maxerr=max(maxerr,float(np.max(np.abs(f-data[arm+'_forecast']))))
                if arm!='oracle':
                    k=kl(data['oracle_forecast'],f);p=data['oracle_posterior'];q=post;metrics=row['metrics'][arm];pairs=[(i,j) for i in range(n) for j in range(i+1,n)];local_ids=[pairs.index((i,i+1)) for i in range(n-1)]+[pairs.index((0,n-1))]
                    values=dict(primary_kl=float(k.mean()),horizon_kl=k.mean(axis=(0,2)),nonlocal_kl=k[:,:,pairs.index((0,n-1))].mean(0),local_subset_kl=k[:,:,local_ids].mean(axis=(0,2)),contact_kl=np.array([k[ii,:,pairs.index(tuple(data['actions'][t]))] for ii,t in enumerate(range(8,20))]).mean(0),posterior_tv=float((.5*np.abs(p-q).sum(-1)).mean()),posterior_hellinger=float(np.sqrt(.5*np.sum((np.sqrt(p)-np.sqrt(q))**2,axis=-1)).mean()),joint_kl=float(kl(p,q).mean()),bit_marginal_mae=float(np.abs(p@bits-q@bits).mean()),parity_mae=float(np.abs(p@(bits[:,:-1]^bits[:,1:])-q@(bits[:,:-1]^bits[:,1:])).mean()))
                    assert metrics['zeros']==int((post==0).sum()) and metrics['native_min']==float(post.min())
                    for key2,v in values.items():maxmetric=max(maxmetric,float(np.max(np.abs(np.asarray(v)-metrics[key2]))))
                    key2=f'n{n}_{row["graph"]}_gap{row["gap"]}_{arm}';summary.setdefault(key2,[]).append(metrics['primary_kl'])
            report['case_count']+=1
        for key,value in pm['sha256'].items():assert sha(manifest.parent/key)==value
        for key,value in M['sha256'].items():assert sha(ROOT/key)==value
        assert maxerr<1e-9 and maxmetric<1e-8
        paired={}
        for n in (8,12):
            for gap in (0,8):
                rows=[x for x in pr['cases'] if x['n']==n and x['gap']==gap]
                diff=[x['metrics']['root2']['primary_kl']-x['metrics']['tree']['primary_kl'] for x in rows]
                paired[f'n{n}_gap{gap}']=dict(mean=float(np.mean(diff)),values=diff,seed_means={str(seed):float(np.mean([x['metrics']['root2']['primary_kl']-x['metrics']['tree']['primary_kl'] for x in rows if x['seed']==seed])) for seed in (2707,4903,6101)})
        report['paired_root2_minus_tree']=paired
        report.update(status='passed',max_replay=maxerr,max_metric=maxmetric,cell_primary={k:dict(mean=float(np.mean(v)),values=v) for k,v in summary.items()},independent_units=24,paired_mask_cases=48)
    except Exception:
        report.update(status='failed',failure=traceback.format_exc(),max_replay=maxerr,max_metric=maxmetric);raise
    finally:
        report['elapsed_seconds']=time.monotonic()-START;report['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
        (OUT/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':
    try:main()
    except Exception:
        if not (OUT/'report.json').exists():
            (OUT/'report.json').write_text(json.dumps(dict(status='failed',job_id=os.environ['SLURM_JOB_ID'],failure=traceback.format_exc(),elapsed_seconds=time.monotonic()-START),indent=2,allow_nan=False))
        raise
