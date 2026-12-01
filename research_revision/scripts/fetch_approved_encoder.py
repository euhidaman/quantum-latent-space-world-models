"""Exact M2 three-file download approved 2026-10-19; no execution/loaders."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from datetime import datetime, timezone
from uuid import uuid4

from fetch_approved_assets import HOME_ROOT, SCRATCH_ROOT, owned_path, sha256

os.environ.update(HF_HUB_DISABLE_XET='1', HF_HUB_DISABLE_TELEMETRY='1',
                  HF_HUB_DISABLE_PROGRESS_BARS='1')
from huggingface_hub import hf_hub_download

revision = 'ed25f3a31f01632728cabb09d1542f84ab7b0056'
files = [('model.safetensors', 88249960,
          'ae1e99fcefd534ed978cdeb8326f08030c96e28b7a81ffcbc98a857c84d14be1'),
         ('config.json', 547, None), ('preprocessor_config.json', 436, None)]
cache = owned_path(Path(os.environ['HF_HUB_CACHE']), SCRATCH_ROOT)
for name, _, _ in files:
    owned_path(cache / 'models--facebook--dinov2-small' / 'snapshots' / revision / name, SCRATCH_ROOT)
for name in ('models--facebook--dinov2-small', '.locks/models--facebook--dinov2-small'):
    owned_path(cache / name, SCRATCH_ROOT)
run_id = datetime.now(timezone.utc).strftime('encoder_assets_%Y%m%dT%H%M%SZ_') + uuid4().hex[:8]
run = owned_path(HOME_ROOT / 'research_revision/runs' / run_id, HOME_ROOT)
run.mkdir()
quota = subprocess.run(['diskusage_report', '--home', '--scratch', '--no-color'],
                       capture_output=True, text=True, timeout=30, check=True)
(run / 'quota.txt').write_text(quota.stdout)
if 'Unable to retrieve quota' in quota.stdout or '/scratch' not in quota.stdout:
    raise RuntimeError('quota unavailable')
if shutil.disk_usage(SCRATCH_ROOT).free < 180 * 1024**2:
    raise RuntimeError('insufficient 180 MiB transfer headroom')
print('Receipt directory: ' + str(run), flush=True)
for name, size, expected in files:
    start = time.monotonic()
    receipt = {'request': 'M2', 'repository': 'facebook/dinov2-small', 'revision': revision,
               'file': name, 'expected_bytes': size, 'expected_sha256': expected,
               'license': 'Apache-2.0', 'approval': 'Approve these three files, 2026-10-19'}
    try:
        path = Path(hf_hub_download(repo_id='facebook/dinov2-small', filename=name,
                                   revision=revision, cache_dir=str(cache), token=True))
        owned_path(path, SCRATCH_ROOT)
        actual_hash = sha256(path)
        if path.stat().st_size != size or (expected and actual_hash != expected):
            raise RuntimeError('asset integrity mismatch')
        receipt.update(status='verified', destination=str(path), actual_bytes=path.stat().st_size,
                       actual_sha256=actual_hash)
    except Exception as exc:
        receipt.update(status='failed', error_type=type(exc).__name__)
    receipt['elapsed_seconds'] = round(time.monotonic() - start, 3)
    with (run / (name + '.receipt.json')).open('x') as f:
        json.dump(receipt, f, indent=2)
    print(json.dumps(receipt), flush=True)
    if receipt['status'] != 'verified':
        raise SystemExit(1)
