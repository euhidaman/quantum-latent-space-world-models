"""Prospective offline checks for the unchanged reference Wall latent dynamics."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import time
import traceback

parser = argparse.ArgumentParser()
parser.add_argument('--device', choices=['cpu','cuda'], required=True)
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--oracle', type=Path)
args = parser.parse_args()
assert args.output.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
assert args.output.stat().st_uid == os.getuid() and not args.output.is_symlink()
from offline_wall import install_offline_guard, verify_sources, load_wall, read_episode_zero, hash_file
install_offline_guard()
report = {'status':'started', 'device':args.device, 'seed':20261019, 'job_id':os.environ.get('SLURM_JOB_ID'),
          'python':platform.python_version(), 'created_files':[]}
start = time.perf_counter()

def save_report():
    (args.output/'report.json').write_text(json.dumps(report, indent=2))

def digest(model):
    h=hashlib.sha256()
    for key,value in sorted(model.state_dict().items()):
        h.update(key.encode()); h.update(value.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()

try:
    report['sources']=verify_sources()
    import torch
    import numpy as np
    import random
    from unittest.mock import patch
    torch.set_num_threads(int(os.environ.get('SLURM_CPUS_PER_TASK',1)))
    torch.manual_seed(report['seed']); np.random.seed(report['seed']); random.seed(report['seed'])
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    report['torch']=torch.__version__
    import cv2, torchvision
    report['runtime_versions']={'numpy':np.__version__,'opencv':cv2.__version__,'torchvision':torchvision.__version__}
    report['loaded_modules']=os.environ.get('LOADEDMODULES','').split(':')
    if args.device=='cuda':
        assert torch.cuda.is_available()
        report['gpu']=torch.cuda.get_device_name(0)
        torch.cuda.reset_peak_memory_stats()
    model, pre, config, report['loading']=load_wall(args.device)
    report['load_seconds']=time.perf_counter()-start
    report['parameters']=sum(p.numel() for p in model.parameters())
    report['trainable_parameters']=sum(p.numel() for p in model.parameters() if p.requires_grad)
    assert report['trainable_parameters']==0
    weights_before=digest(model)
    episode, report['input_members']=read_episode_zero()
    for value in episode.values():
        assert torch.isfinite(value).all()
    raw=episode['images'][:1].unsqueeze(0)
    actual=pre.transform(raw/255)
    mean=torch.tensor([.485,.456,.406]).view(1,1,3,1,1)
    std=torch.tensor([.229,.224,.225]).view(1,1,3,1,1)
    expected=(raw/255-mean)/std
    torch.testing.assert_close(actual,expected,atol=1e-6,rtol=1e-6)
    report['preprocessing_maxabs']=float((actual-expected).abs().max())
    from app.plan_common.datasets.wall_dset import WallDataset
    from app.plan_common.datasets.traj_dset import TrajSlicerDataset
    dataset=WallDataset.__new__(WallDataset)
    dataset.data_path=args.output/'virtual_read_only_dataset'
    dataset.transform=None; dataset.traj_len=50; dataset.n_rollout=1
    dataset.actions=pre.normalize_actions(episode['actions']).unsqueeze(0)
    dataset.states=episode['states'].unsqueeze(0)
    dataset.proprios=pre.normalize_proprios(episode['states']).unsqueeze(0)
    dataset.door_locations=episode['door_locations'].unsqueeze(0)
    dataset.wall_locations=episode['wall_locations'].unsqueeze(0)
    dataset.action_dim=dataset.proprio_dim=dataset.state_dim=2
    def read_local_image(path,*a,**kw):
        assert Path(path)==dataset.data_path/'obses/episode_000.pth'
        return episode['images']
    with patch.object(torch,'load',read_local_image):
        whole=dataset[0]
        assert whole[0]['visual'].shape[0]==50
        torch.testing.assert_close(whole[0]['visual'],episode['images'][:50]/255,rtol=0,atol=0)
        slicer=TrajSlicerDataset(dataset,num_frames=4,frameskip=5,action_skip=1)
        first=slicer.slices.index((0,0,20))
        obs,actions,states,_=slicer[first]
        torch.testing.assert_close(obs['visual'],episode['images'][[0,5,10,15]]/255,rtol=0,atol=0)
        torch.testing.assert_close(actions,pre.normalize_actions(episode['actions'][:20]).reshape(4,10),rtol=0,atol=0)
    report['alignment']={'raw_images':51,'dataset_images':50,'frame50_excluded':True,
                         'reference_slice_frames':[0,5,10,15],'grouped_actions_shape':list(actions.shape)}
    inputs={'visual':raw,'proprio':episode['states'][:1].unsqueeze(0)}
    actions=pre.normalize_actions(episode['actions'][:15]).reshape(3,1,10).to(args.device)
    with torch.inference_mode():
        z=model.encode(inputs)
        one=model.unroll(z,actions[:1])
        direct_v,_,direct_p=model.model.forward_pred(z['visual'],model.model.encode_act(actions[:1].transpose(0,1)),z['proprio'])
        torch.testing.assert_close(one['visual'][1],direct_v[:,-1],atol=0,rtol=0)
        torch.testing.assert_close(one['proprio'][1],direct_p[:,-1],atol=0,rtol=0)
        assert list(one['visual'].shape)==[2,1,1,16,16,384]
        for key in ('visual','proprio'): assert torch.isfinite(one[key]).all()
        report['direct_reference_one_step_equal']=True
        saved={'initial_visual':z['visual'].cpu(),'initial_proprio':z['proprio'].cpu(),
               'one_visual':one['visual'].cpu(),'one_proprio':one['proprio'].cpu()}
        if args.device=='cuda':
            assert args.oracle and args.oracle.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
            oracle=torch.load(args.oracle,map_location='cpu',weights_only=True)
            report['cpu_oracle_sha256']=hash_file(args.oracle)
            report['cpu_gpu_maxabs']={}
            for key,value in saved.items():
                torch.testing.assert_close(value,oracle[key],atol=5e-4,rtol=5e-4)
                report['cpu_gpu_maxabs'][key]=float((value-oracle[key]).abs().max())
            factual=model.unroll(z,actions)
            repeated=model.unroll(z,actions)
            changed=pre.normalize_actions(-episode['actions'][:15]).reshape(3,1,10).to(args.device)
            counter=model.unroll(z,changed)
            last=actions.clone(); last[-1]=changed[-1]
            causal=model.unroll(z,last)
            assert list(factual['visual'].shape)==[4,1,1,16,16,384]
            for key in ('visual','proprio'):
                assert torch.isfinite(factual[key]).all() and torch.isfinite(counter[key]).all() and torch.isfinite(causal[key]).all()
                assert torch.equal(factual[key],repeated[key])
                assert torch.equal(factual[key][:3],causal[key][:3])
                assert torch.equal(factual[key][0],counter[key][0])
                saved['rollout_'+key]=factual[key].cpu()
                saved['counterfactual_'+key]=counter[key].cpu()
                saved['last_action_changed_'+key]=causal[key].cpu()
            report['action_change_maxabs']=float((factual['visual'][1:]-counter['visual'][1:]).abs().max())
            report['last_action_change_maxabs']=float((factual['visual'][-1]-causal['visual'][-1]).abs().max())
            assert report['action_change_maxabs']>1e-6 and report['last_action_change_maxabs']>1e-6
            report.update(repeat_bit_exact=True,causal_prefix_bit_exact=True,rollout_visual_shape=list(factual['visual'].shape))
            torch.cuda.synchronize()
            report['peak_cuda_allocated_bytes']=torch.cuda.max_memory_allocated()
        for k in ('visual','proprio'): report[k+'_one_step_shape']=list(one[k].shape)
    report['model_state_sha256_before']=weights_before
    report['model_state_sha256_after']=digest(model)
    assert report['model_state_sha256_after']==weights_before
    output=args.output/'outputs.pt'
    with output.open('xb') as f: torch.save(saved,f)
    report['created_files']=[{'path':str(output),'sha256':hash_file(output),'bytes':output.stat().st_size},
                             {'path':str(args.output/'report.json'),'purpose':'metrics and provenance'}]
    report['elapsed_seconds']=time.perf_counter()-start
    report['status']='passed'
    save_report()
    print(json.dumps(report,indent=2))
except Exception as e:
    report.update(status='failed',error=repr(e),traceback=traceback.format_exc(),elapsed_seconds=time.perf_counter()-start)
    save_report()
    raise
