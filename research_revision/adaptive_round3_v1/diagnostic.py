"""CPU-only final raw timing diagnostic; no world-model training or downloads."""
import hashlib, io, json, os, resource, sys, time, traceback, zipfile
from pathlib import Path
import numpy as np
import torch

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def blobsha(b): return hashlib.sha256(b).hexdigest()
def write_json(p, x):
    b=json.dumps(x,indent=2,allow_nan=False).encode();assert len(b)+sum(q.stat().st_size for q in Path(p).parent.glob('*.json'))<=8*1024**2
    with Path(p).open('xb') as f:f.write(b)
def center(images, audit=False):
    a=images.numpy().astype(np.float64)
    w=np.maximum(a[:,0]-(a[:,1]+a[:,2])/2,0)
    mass=w.sum((1,2));assert np.all(mass>0)
    q=np.arange(w.shape[1],dtype=np.float64)
    if audit:
        row=w.sum(2)@q;col=w.sum(1)@q
    else:
        row=(w*q[None,:,None]).sum((1,2));col=(w*q[None,None,:]).sum((1,2))
    return np.stack((row/mass,col/mass),1),mass

def calibrate(x,y,audit=False):
    x=np.concatenate((x,np.ones((len(x),1))),1)
    rank=int(np.linalg.matrix_rank(x));cond=float(np.linalg.cond(x))
    if rank!=3 or cond>1e8:return {'status':'inconclusive_rank_or_condition','rank':rank,'condition':cond if np.isfinite(cond) else None},None
    b=np.linalg.solve(x.T@x,x.T@y) if audit else np.linalg.lstsq(x,y,rcond=None)[0]
    return {'status':'fitted','rank':rank,'condition':cond,'coefficients':b.tolist()},b

def pair_stats(images, states, hashes, lag, indices):
    pp=[]
    for j,t in enumerate(indices):
        for u in indices[j+1:]:
            if torch.equal(states[t],states[u]):
                d=(images[t+lag].double()-images[u+lag].double())/255
                pp.append({'state_indices':[t,u],'pixel_identical':hashes[t+lag]==hashes[u+lag], 'pixel_mse':float(d.square().mean())})
    return pp

def tests(audit):
    im=torch.full((2,3,8,8),255.);im[0,1:,2,5]=0;im[1,1:,6,1]=0
    c,m=center(im,audit);np.testing.assert_array_equal(c,[[2,5],[6,1]])
    t=np.arange(12,dtype=float);q=np.stack((t*t,np.sin(t)),1)
    # True state[t] corresponds to image[t+1], nonlinear motion prevents affine intercept degeneracy.
    target=q[2:10]*[2,3]+[4,8];errors=[]
    for lag in [-1,0,1]:
        x=q[np.arange(1,9)+lag];_,b=calibrate(x,target,audit)
        errors.append(float(np.mean((np.c_[x,np.ones(8)]@b-target)**2)))
    assert errors[2]<1e-20 and min(errors[:2])>1e-4
    fixture=im[[0,0,1]];states=torch.zeros(3,2)
    pairs=pair_stats(fixture,states,[blobsha(x.numpy().tobytes()) for x in fixture],0,[0,1,2])
    assert len(pairs)==3 and sum(p['pixel_identical'] for p in pairs)==1
    assert [p['pixel_mse']==0 for p in pairs]==[True,False,False]
    deficient,b=calibrate(np.zeros((4,2)),np.zeros((4,2)),audit)
    assert b is None and deficient['status']=='inconclusive_rank_or_condition'
    json.dumps(deficient,allow_nan=False)
    return {'centroid_axes':True,'nonlinear_known_offset':True,'repeat_state_identity':True,'rank_deficient_serializable':True,'fixture_errors':errors}

def extract(root, manifest, audit=False):
    data_spec=json.loads((root/'data_manifest.json').read_text())
    cache_report=json.loads((root/'encoder_cache_report.json').read_text())
    data=torch.load(manifest['data']['path'],map_location='cpu',weights_only=True)
    byframe={}
    for i,row in enumerate(data['rows']):
        for t,z in [(row['start'],data['inputs']['initial_features'][i])]+[(row['start']+5*(j+1),data['targets']['features'][i,j]) for j in range(3)]:
            key=(row['episode'],t)
            if key in byframe:assert torch.equal(byframe[key],z)
            byframe[key]=z
    assert sorted(set(k[0] for k in byframe))==sorted(data_spec['train']+data_spec['validation'])
    result=[]
    with zipfile.ZipFile(manifest['raw_archive']['path']) as z:
        raw={}
        for name in ('states','actions'):
            member='wall_single/'+name+'.pth';assert z.getinfo(member).file_size<32*1024**2
            b=z.read(member);assert blobsha(b)==data_spec['member_sha256'][member]
            full=torch.load(io.BytesIO(b),map_location='cpu',weights_only=True)
            assert full.shape==(1920,50,2)
            raw[name]={ep:full[ep].clone() for ep in data_spec['train']+data_spec['validation']};del full,b
        for entry in data_spec['episodes']:
            ep=entry['episode'];member=f'wall_single/obses/episode_{ep:03d}.pth';info=z.getinfo(member)
            assert info.file_size==entry['image_expanded_bytes']<32*1024**2 and info.CRC==entry['image_zip_crc32']
            b=z.read(member);assert blobsha(b)==cache_report['image_member_sha256'][member]
            images=torch.load(io.BytesIO(b),map_location='cpu',weights_only=True);del b
            s,a=raw['states'][ep],raw['actions'][ep]
            assert blobsha(s.numpy().tobytes()+a.numpy().tobytes())==entry['state_action_sha256']
            assert images.shape==(51,3,224,224) and images.dtype==torch.float32
            assert torch.isfinite(images).all() and images.min()>=0 and images.max()<=255
            c,m=center(images,audit);hashes=[blobsha(im.numpy().tobytes()) for im in images]
            pairs={}
            for lag in (-1,0,1):
                pairs[str(lag)]=pair_stats(images,s,hashes,lag,list(range(1,49)))
            cache=[];frames=sorted(t for e,t in byframe if e==ep)
            for j,t in enumerate(frames):
                for u in frames[j+1:]:
                    same_state=torch.equal(s[t],s[u]);same_image=hashes[t]==hashes[u]
                    if same_state or same_image:
                        x,y=byframe[ep,t],byframe[ep,u]
                        cache.append({'frames':[t,u],'same_state':same_state,'same_image':same_image,
                                      'feature_close':bool(torch.allclose(x,y,atol=1e-5,rtol=1e-5)),
                                      'feature_mse':float((x.double()-y.double()).square().mean()),
                                      'feature_max_abs':float((x-y).abs().max())})
            result.append({'episode':ep,'split':'train' if ep in data_spec['train'] else 'development',
                           'states':s.tolist(),'actions':a.tolist(),'centroids':c.tolist(),'red_mass':m.tolist(),
                           'frame_sha256':hashes,'image_member_sha256':cache_report['image_member_sha256'][member],
                           'equal_state_pairs':pairs,'cache_pairs':cache})
            print(json.dumps({'episode_complete':ep,'audit':audit}),flush=True)
    return result

def analyze(obs,audit=False):
    image={};action={};stateidx=np.arange(1,49);transidx=np.arange(1,48)
    for lag in (-1,0,1):
        x=np.concatenate([np.array(e['centroids'])[stateidx+lag] for e in obs if e['split']=='train'])
        y=np.concatenate([np.array(e['states'])[stateidx] for e in obs if e['split']=='train'])
        fit,b=calibrate(x,y,audit);rows=[]
        for e in obs:
            pp=e['equal_state_pairs'][str(lag)];cx=np.array(e['centroids'])[stateidx+lag]
            err=None if b is None else np.c_[cx,np.ones(len(cx))]@b-np.array(e['states'])[stateidx]
            rows.append({'episode':e['episode'],'split':e['split'],'mse':None if err is None else float(np.mean(err**2)),
                         'max_abs':None if err is None else float(np.max(np.abs(err))),
                         'equal_state_pairs':len(pp),'nonidentical_pairs':sum(not p['pixel_identical'] for p in pp),
                         'mean_pair_pixel_mse':float(np.mean([p['pixel_mse'] for p in pp])) if pp else None})
        image[str(lag)]={'calibration':fit,'per_trajectory':rows}
        x=np.concatenate([np.array(e['actions'])[transidx+lag] for e in obs if e['split']=='train'])
        y=np.concatenate([np.diff(np.array(e['states']),axis=0)[transidx] for e in obs if e['split']=='train'])
        fit,b=calibrate(x,y,audit);rows=[]
        for e in obs:
            ax=np.array(e['actions'])[transidx+lag];delta=np.diff(np.array(e['states']),axis=0)[transidx]
            err=delta-2*ax
            rows.append({'episode':e['episode'],'split':e['split'],'fixed_gain2_mse':float(np.mean(err**2)),
                         'coordinate_fraction_within_1e5':float(np.mean(np.abs(err)<=1e-5)),
                         'affine_mse':None if b is None else float(np.mean((np.c_[ax,np.ones(len(ax))]@b-delta)**2))})
        action[str(lag)]={'calibration':fit,'per_trajectory':rows}
    candidates=[]
    for lag in (-1,1):
        rows=image[str(lag)]['per_trajectory'];base=image['0']['per_trajectory'];other=image[str(-lag)]['per_trajectory']
        devpass=all(r['mse'] is not None and b['mse'] is not None and o['mse'] is not None and r['mse']<b['mse']/10 and r['mse']<o['mse'] for r,b,o in zip(rows,base,other) if r['split']=='development')
        pairpass=all(r['nonidentical_pairs']==0 for r in rows) and any(b['nonidentical_pairs']>0 for b in base)
        if devpass and pairpass:candidates.append(lag)
    return {'image_lags':image,'action_lags':action,'supported_image_offset_candidates':candidates,
            'raw_identical_cache_inconsistencies':[{'episode':e['episode'],**p} for e in obs for p in e['cache_pairs'] if p['same_image'] and not p['feature_close']],
            'same_state_raw_nonidentity_pairs':sum(p['same_state'] and not p['same_image'] for e in obs for p in e['cache_pairs'])}

def compare(a,b,path=''):
    if isinstance(a,dict):
        assert a.keys()==b.keys(),path
        for k in a:compare(a[k],b[k],path+'/'+k)
    elif isinstance(a,list):
        assert len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,path+'/'+str(i))
    elif isinstance(a,float):np.testing.assert_allclose(a,b,atol=1e-8,rtol=1e-8,err_msg=path)
    else:assert a==b,(path,a,b)

def main():
    assert os.environ.get('SLURM_JOB_ID');torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    root=Path(__file__).resolve().parent;manifest=json.loads((root/'manifest.json').read_text());out=Path(sys.argv[1]);audit=manifest['task']=='audit'
    assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
    allow={a['path'] for a in manifest['assets']}
    def guard(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(os.fsdecode(args[0])).resolve()
            if p.suffix in ('.pt','.pth','.zip','.ckpt','.safetensors'):assert str(p) in allow,str(p)
    sys.addaudithook(guard)
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'created_files':[]}
    begin=time.monotonic()
    try:
        for a in manifest['assets']:
            assert Path(a['path']).stat().st_size==a['bytes']
            if a['path']!=manifest['raw_archive']['path']:assert sha(a['path'])==a['sha256']
        for n,h in manifest['sha256'].items():assert sha(root/n)==h,n
        if audit:
            t=manifest['target']
            for key in ('report','manifest','allocation','accounting'):
                assert sha(t[key+'_path'])==t[key+'_sha256'],key
            target=json.loads(Path(t['report_path']).read_text())
            tm=json.loads(Path(t['manifest_path']).read_text())
            assert target['status']=='passed' and target['job_id']==t['job_id']
            assert target['manifest_sha256']==t['manifest_sha256']
            allocation=json.loads(Path(t['allocation_path']).read_text())
            assert allocation['status']=='passed' and allocation['job_id']==t['job_id']
            assert allocation['manifest_sha256']==t['manifest_sha256']
            receipt=json.loads(Path(t['accounting_path']).read_text())
            accounting=receipt['sacct_stdout'].strip().split('|')
            assert accounting[0]==t['job_id'] and accounting[1]=='euhid'
            assert accounting[2]=='rrg-lajoiepy_cpu' and accounting[3] in ('cpubase_bycore_b1','cpubackfill')
            assert accounting[4]=='COMPLETED' and accounting[6]=='1' and accounting[-1]=='0:0'
            assert t['scheduler_state']=='COMPLETED' and t['exit_code']=='0:0'
            for artifact in target['created_files']:
                q=Path(artifact['path']);assert q.resolve()==q and q.parent==Path(tm['output_directory'])
                assert q.name=='observations.json' and sha(q)==artifact['sha256']
            assert len(target['created_files'])==1
        report['synthetic_checks']=tests(audit)
        obs=extract(root,manifest,audit);analysis=analyze(obs,audit)
        if audit:
            target=json.loads(Path(manifest['target']['report_path']).read_text());assert sha(manifest['target']['report_path'])==manifest['target']['report_sha256']
            for a in target['created_files']:assert sha(a['path'])==a['sha256']
            original=json.loads(Path(target['created_files'][0]['path']).read_text())
            compare(original['observations'],obs);compare(original['analysis'],analysis)
            report['independent_raw_extraction_and_calibration_verified']=True
        else:
            p=out/'observations.json';write_json(p,{'observations':obs,'analysis':analysis})
            report['created_files'].append({'path':str(p),'sha256':sha(p),'bytes':p.stat().st_size})
        report['analysis']=analysis
        for a in manifest['assets']:
            if a['path']!=manifest['raw_archive']['path']:assert sha(a['path'])==a['sha256']
        report['source_integrity']=True;report['archive_full_hash_recomputed']=False
        report['archive_integrity_scope']='pinned receipt+size; exact accessed member SHA256 and CRC; no other image members accessed'
        report['status']='passed'
    except BaseException:
        report['status']='failed';report['error']=traceback.format_exc();raise
    finally:
        report['elapsed_seconds']=time.monotonic()-begin;report['peak_process_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        write_json(out/'report.json',report)
if __name__=='__main__':main()
