"""Bounded raw-value audit of approved Wall episode 000, on one Slurm CPU.

Episode 000 is designated engineering/training-side material; never use it in
a later untouched evaluation set. No fitting or aggregate dataset statistics.
No custom pickle classes, extraction, network, encoder or model execution.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import time
import zipfile

if not os.environ.get('SLURM_JOB_ID'):
    raise RuntimeError('raw tensor audit requires recorded Slurm allocation')
os.environ.update(HF_HUB_OFFLINE='1', HF_DATASETS_OFFLINE='1', WANDB_MODE='disabled')
import torch

ROOT = Path('/home/euhid/qiwm_nibi')
run = Path(sys.argv[1]).resolve(strict=True)
if not run.is_relative_to(ROOT / 'research_revision/runs') or run.stat().st_uid != os.getuid():
    raise RuntimeError('invalid output run path')
started = time.monotonic()
receipt = json.loads((run / 'snapshot/D1.json').read_text())
path = Path(receipt['destination']).resolve(strict=True)
if (not path.is_relative_to('/scratch/euhid/qiwm_nibi') or path.stat().st_uid != os.getuid()
        or path.stat().st_size != receipt['actual_bytes'] or receipt['status'] != 'verified'):
    raise RuntimeError('approved archive unavailable or receipt mismatch')
manifest = json.loads((run / 'manifest.json').read_text())
for name, expected in manifest['sha256'].items():
    p = run / name
    if not p.resolve().is_relative_to(run) or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
        raise RuntimeError('snapshot integrity mismatch')
members = [('wall_single/obses/episode_000.pth', (51, 3, 224, 224)),
           ('wall_single/states.pth', (1920, 50, 2)),
           ('wall_single/actions.pth', (1920, 50, 2))]
loaded = []
report = {'job_id': os.environ['SLURM_JOB_ID'], 'torch': torch.__version__,
          'python': sys.version, 'episode': 0, 'split_role': 'engineering_training_only',
          'source_revision': receipt['revision'], 'archive_sha256_from_transfer': receipt['actual_sha256'],
          'members': {}, 'extracted_files': [], 'fitted_statistics': False}
with zipfile.ZipFile(path) as archive:
    for name, shape in members:
        info = archive.getinfo(name)
        if info.file_size > 32 * 1024**2:
            raise RuntimeError('member exceeds bounded 32 MiB read')
        payload = archive.read(name)
        tensor = torch.load(io.BytesIO(payload), map_location='cpu', weights_only=True)
        if not isinstance(tensor, torch.Tensor) or tuple(tensor.shape) != shape or tensor.dtype != torch.float32:
            raise RuntimeError('tensor shape/dtype does not match metadata audit')
        value = tensor if 'episode_000' in name else tensor[0]
        if not torch.isfinite(value).all():
            raise RuntimeError('nonfinite values in engineering episode')
        report['members'][name] = {'sha256': hashlib.sha256(payload).hexdigest(),
                                   'uncompressed_bytes': len(payload), 'full_shape': list(shape),
                                   'inspected_shape': list(value.shape), 'dtype': str(value.dtype)}
        loaded.append(value.clone())
        del payload, tensor
images, states, actions = loaded
report['images'] = {'min': images.min().item(), 'max': images.max().item(),
                    'channel_mean': images.mean((0, 2, 3)).tolist(),
                    'channel_std': images.std((0, 2, 3)).tolist(),
                    'all_frames_identical': bool((images[1:] == images[:-1]).all()),
                    'range_interpretation': 'raw observed range only; no inferred preprocessing'}
report['states'] = {'min': states.amin(0).tolist(), 'max': states.amax(0).tolist(),
                    'first_three': states[:3].tolist()}
report['actions'] = {'min': actions.amin(0).tolist(), 'max': actions.amax(0).tolist(),
                     'first_three': actions[:3].tolist()}
delta = states[1:] - states[:-1]
report['alignment_diagnostics'] = {
    'displacement_vs_action_same_index_rmse': (delta - actions[:-1]).square().mean().sqrt().item(),
    'displacement_vs_action_next_index_rmse': (delta - actions[1:]).square().mean().sqrt().item(),
    'interpretation': 'diagnostics only; collisions, scaling and loader conventions may affect either; no convention selected'}
report['elapsed_seconds'] = round(time.monotonic() - started, 6)
report['created_files'] = ['raw_value_audit.json', 'slurm.out']
with (run / 'raw_value_audit.json').open('x') as f:
    json.dump(report, f, indent=2)
print(json.dumps({k: report[k] for k in ('images', 'alignment_diagnostics', 'elapsed_seconds')}))
