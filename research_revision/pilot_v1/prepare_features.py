"""Bounded offline feature cache for the frozen Stage C1 engineering split."""
from pathlib import Path
import os,json,io,zipfile,hashlib,time,traceback,sys
import torch
from offline_wall import install_offline_guard,verify_sources,load_wall,hash_file,ASSETS

def digest(model):
    h=hashlib.sha256()
    for k,v in sorted(model.state_dict().items()):
        h.update(k.encode());h.update(v.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()

def main():
    assert os.environ.get('SLURM_JOB_ID')
    install_offline_guard();torch.set_num_threads(2);torch.manual_seed(17)
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    run=Path(__file__).resolve().parent
    manifest=json.loads((run/'data_manifest.json').read_text())
    output=Path(sys.argv[1]);assert output.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
    assert not output.is_symlink() and output.stat().st_uid==os.getuid()
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'data_manifest_sha256':hash_file(run/'data_manifest.json'),'created_files':[]}
    started=time.monotonic()
    try:
        report['sources']=verify_sources()
        receipt=json.loads((ASSETS/'D1.json').read_text());archive=Path(receipt['destination']).resolve(strict=True)
        assert archive.is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and archive.stat().st_uid==os.getuid()
        assert archive.stat().st_size==receipt['actual_bytes'] and receipt['actual_sha256']==manifest['archive_sha256']
        metadata={};members={};rows=[];candidate=None
        with zipfile.ZipFile(archive) as z:
            for name in ('states','actions','wall_locations','door_locations'):
                member='wall_single/'+name+'.pth';assert z.getinfo(member).file_size<32*1024**2
                b=z.read(member);assert hashlib.sha256(b).hexdigest()==manifest['member_sha256'][member]
                metadata[name]=torch.load(io.BytesIO(b),map_location='cpu',weights_only=True)
                assert torch.isfinite(metadata[name]).all()
            assert metadata['states'].shape==metadata['actions'].shape==(1920,50,2)
            report['metadata_shapes']={k:list(v.shape) for k,v in metadata.items()}
            states,actions=metadata['states'],metadata['actions']
            distances=[]
            for i in manifest['train']:
                for j in manifest['validation']:
                    sr=float((states[i]-states[j]).square().mean().sqrt());ar=float((actions[i]-actions[j]).square().mean().sqrt())
                    distances.append({'train':i,'validation':j,'state_rms':sr,'action_rms':ar})
            report['cross_split_distances']=distances
            assert not any(d['state_rms']<1 and d['action_rms']<.1 for d in distances),'near-duplicate gate failed; do not reselect'
            assert len({r['state_action_sha256'] for r in manifest['episodes']})==16
            model,pre,_,report['loading']=load_wall('cuda');assert not any(p.requires_grad for p in model.parameters())
            before=digest(model);report['weights_before']=before
            for entry in manifest['episodes']:
                i=entry['episode'];member=f'wall_single/obses/episode_{i:03d}.pth'
                info=z.getinfo(member);assert info.file_size==entry['image_expanded_bytes']<32*1024**2 and info.CRC==entry['image_zip_crc32']
                b=z.read(member);members[member]=hashlib.sha256(b).hexdigest()
                images=torch.load(io.BytesIO(b),map_location='cpu',weights_only=True);del b
                assert images.shape==(51,3,224,224) and images.dtype==torch.float32 and torch.isfinite(images).all()
                assert images.min()>=0 and images.max()<=255
                assert hashlib.sha256(states[i].numpy().tobytes()+actions[i].numpy().tobytes()).hexdigest()==entry['state_action_sha256']
                # Encode each target frame independently, and only initial encodings enter unroll.
                enc={}
                with torch.inference_mode():
                    for t in range(0,50,5):
                        enc[t]=model.encode({'visual':images[t:t+1].unsqueeze(0),'proprio':states[i,t:t+1].unsqueeze(0)})
                    for start in manifest['window_starts']:
                        a=pre.normalize_actions(actions[i,start:start+15]).reshape(3,1,10).cuda()
                        out=model.unroll(enc[start],a)
                        assert out['visual'].shape==(4,1,1,16,16,384)
                        row={'episode':i,'start':start,'split':'train' if i in manifest['train'] else 'validation',
                             'initial_features':enc[start]['visual'].reshape(256,384).cpu(),
                             'initial_proprio':pre.normalize_proprios(states[i,start]),
                             'actions':a[:,0].cpu(),
                             'target_states':torch.stack([states[i,start+d] for d in (5,10,15)]),
                             'target_features':torch.stack([enc[start+d]['visual'].reshape(256,384).cpu() for d in (5,10,15)]),
                             'host_predictions':out['visual'][1:,0].reshape(3,256,384).cpu()}
                        rows.append(row)
                        if i==manifest['validation'][0] and start==0:
                            raw=actions[i,:15]
                            variants=torch.stack((raw,torch.zeros_like(raw),-raw,raw.flip(0)))
                            ca=torch.stack([pre.normalize_actions(v).reshape(3,10) for v in variants]).cuda()
                            co=model.unroll(enc[start],ca.transpose(0,1))
                            candidate={'episode':i,'start':start,'names':['recorded','zero','negative','time_reversed'],
                                       'actions':ca.cpu(),'host_predictions':co['visual'][1:].permute(1,0,2,3,4,5).reshape(4,3,256,384).cpu(),
                                       'initial_features':row['initial_features'],'initial_proprio':row['initial_proprio'],
                                       'goal_features':row['target_features'][-1],'goal_state':row['target_states'][-1]}
                            torch.testing.assert_close(candidate['host_predictions'][0],row['host_predictions'],atol=5e-4,rtol=5e-4)
                del images,enc
                print(json.dumps({'episode_complete':i,'windows':len(rows)}),flush=True)
            report['weights_after']=digest(model);assert report['weights_after']==before
        assert len(rows)==48 and candidate is not None
        for row in rows:
            for v in row.values():
                if torch.is_tensor(v):assert torch.isfinite(v).all()
        cache=output/'features.pt'
        with cache.open('xb') as f:torch.save({'rows':rows,'candidate':candidate,'data_manifest_sha256':report['data_manifest_sha256']},f)
        assert cache.stat().st_size<250*1024**2
        report.update(status='passed',image_member_sha256=members,windows=len(rows),torch_version=torch.__version__,gpu=torch.cuda.get_device_name(),peak_cuda_allocated_bytes=torch.cuda.max_memory_allocated(),elapsed_seconds=time.monotonic()-started)
        report['created_files']=[{'path':str(cache),'sha256':hash_file(cache),'bytes':cache.stat().st_size}]
    except Exception as e:
        report.update(status='failed',error=repr(e),traceback=traceback.format_exc(),elapsed_seconds=time.monotonic()-started)
        raise
    finally:
        with(output/'report.json').open('x')as f:json.dump(report,f,indent=2)
if __name__=='__main__':main()
