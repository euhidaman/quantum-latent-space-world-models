"""Read tensor shapes with weights_only=True on meta; never execute remote code.

This bounded metadata audit does not extract archives or materialize model/data
tensors. An unsupported pickle object fails closed; no unsafe-load fallback.
"""
from __future__ import annotations

import io
import json
import os
from pathlib import Path
import time
import zipfile

os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['HF_DATASETS_OFFLINE'] = '1'

import torch

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
TRANSFER = ROOT / 'runs' / 'assets_20261019T100016Z_865c8837'


def describe(value):
    if isinstance(value, torch.Tensor):
        return {'type': 'tensor', 'shape': list(value.shape), 'dtype': str(value.dtype),
                'numel': value.numel(), 'device': str(value.device)}
    if isinstance(value, dict):
        return {'type': 'mapping', 'entries': {str(k): describe(v) for k, v in value.items()}}
    if isinstance(value, (list, tuple)):
        return {'type': type(value).__name__, 'length': len(value),
                'sample': [describe(v) for v in value[:2]]}
    return {'type': type(value).__name__}  # omit upstream training metrics/values


def main():
    started = time.monotonic()
    report = {'inspection': 'local CPU metadata only; weights_only=True, map_location=meta',
              'torch': torch.__version__, 'datasets': {}}
    model_receipt = json.loads((TRANSFER / 'M1.json').read_text())
    dataset_receipt = json.loads((TRANSFER / 'D1.json').read_text())
    for receipt in (model_receipt, dataset_receipt):
        p = Path(receipt['destination']).resolve(strict=True)
        if not p.is_relative_to('/scratch/euhid/qiwm_nibi') or p.stat().st_uid != os.getuid():
            raise RuntimeError('asset outside the owned scratch project')
        if receipt['status'] != 'verified' or p.stat().st_size != receipt['actual_bytes']:
            raise RuntimeError('missing/mismatched transfer integrity record')
    model = torch.load(model_receipt['destination'], map_location='meta', weights_only=True)
    report['checkpoint_top_keys'] = list(model.keys())
    report['checkpoint_components'] = {key: describe(model[key]) for key in model
                                       if key not in ('opt', 'optimizer', 'scaler', 'stats')}
    with zipfile.ZipFile(dataset_receipt['destination']) as archive:
        # Read only small task metadata and one bounded image tensor's metadata.
        names = ['wall_single/states.pth', 'wall_single/actions.pth',
                 'wall_single/wall_locations.pth', 'wall_single/door_locations.pth',
                 'wall_single/obses/episode_000.pth']
        for name in names:
            if name not in archive.namelist():
                report['datasets'][name] = {'status': 'missing'}
                continue
            info = archive.getinfo(name)
            if info.file_size > 32 * 1024**2:
                report['datasets'][name] = {'status': 'skipped_over_32MiB_metadata_audit_limit'}
                continue
            try:
                value = torch.load(io.BytesIO(archive.read(name)), map_location='meta', weights_only=True)
                report['datasets'][name] = {'status': 'shape_read', 'description': describe(value)}
            except Exception as exc:
                report['datasets'][name] = {'status': 'restricted_load_failed',
                                            'error_type': type(exc).__name__}
    report['elapsed_seconds'] = round(time.monotonic() - started, 3)
    target = TRANSFER / 'tensor_shapes.json'
    with target.open('x') as stream:
        json.dump(report, stream, indent=2)
    print(json.dumps({'report': str(target), 'checkpoint_top_keys': report['checkpoint_top_keys'],
                      'dataset_shapes': report['datasets'], 'elapsed_seconds': report['elapsed_seconds']}))


if __name__ == '__main__':
    main()
