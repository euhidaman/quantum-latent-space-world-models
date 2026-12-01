"""Fetch only the two explicitly approved assets; never load their contents.

Run with the user's HF CLI venv and sourced qiwm_research_env.sh. All writes
stay in the two project roots. Credentials are used only by huggingface_hub.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from datetime import datetime, timezone
from uuid import uuid4

HOME_ROOT = Path('/home/euhid/qiwm_nibi')
SCRATCH_ROOT = Path('/scratch/euhid/qiwm_nibi')


def owned_path(path: Path, root: Path) -> Path:
    resolved_root = root.resolve(strict=True)
    if resolved_root != root or root.stat().st_uid != os.getuid():
        raise RuntimeError('project root is not a directly owned directory')
    resolved = path.resolve(strict=False)
    if not resolved.is_relative_to(resolved_root):
        raise RuntimeError('destination resolves outside its authorized root')
    for parent in (path, *path.parents):
        if parent == root.parent:
            break
        if parent.exists() and parent.stat().st_uid != os.getuid():
            raise RuntimeError('destination includes a directory/file owned by someone else')
    return resolved


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    os.umask(0o027)
    # These affect this transfer process only, not the user's global settings.
    os.environ['HF_HUB_DISABLE_XET'] = '1'
    os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'
    os.environ['HF_HUB_DISABLE_PROGRESS_BARS'] = '1'
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    run_id = datetime.now(timezone.utc).strftime('assets_%Y%m%dT%H%M%SZ_') + uuid4().hex[:8]
    run = owned_path(HOME_ROOT / 'research_revision' / 'runs' / run_id, HOME_ROOT)
    run.mkdir(parents=True, exist_ok=False)
    quota = subprocess.run(['diskusage_report', '--home', '--scratch', '--no-color'],
                           capture_output=True, text=True, timeout=30, check=True)
    (run / 'quota.txt').write_text(quota.stdout)
    if 'Unable to retrieve quota' in quota.stdout or '/scratch' not in quota.stdout:
        raise RuntimeError('quota verification unavailable; no transfer attempted')
    if shutil.disk_usage(SCRATCH_ROOT).free < 4 * 1024**3:
        raise RuntimeError('less than 4 GiB filesystem headroom')
    cache = owned_path(Path(os.environ['HF_HUB_CACHE']), SCRATCH_ROOT)
    metadata = json.loads((HOME_ROOT / 'research_revision' / 'asset_metadata.json').read_text())
    # Explicit allowlist, not a general snapshot or a newly discovered file list.
    expected = {
        'M1': ('model', '9b9c41ef249466630dbf1a20e78391865d07b3b9',
               'jepa_wm_wall.pth.tar', 211639231),
        'D1': ('dataset', '6116f042ae7ae4c8e3f1fd2f194f432615664182',
               'wall/wall_single.zip', 1668205895),
    }
    from huggingface_hub import hf_hub_download
    from huggingface_hub.utils import disable_progress_bars
    disable_progress_bars()
    print(json.dumps({'run_id': run_id, 'receipt_directory': str(run)}), flush=True)
    for asset in metadata['assets']:
        request = asset['request']
        spec = (asset['repo_type'], asset['revision'], asset['file'], asset['bytes'])
        if expected.get(request) != spec or asset['repository'] != 'facebook/jepa-wms':
            raise RuntimeError('metadata is outside the approved asset allowlist')
        started = time.monotonic()
        receipt = {k: asset[k] for k in ('request', 'repo_type', 'repository', 'revision', 'file', 'bytes', 'sha256')}
        receipt['started_utc'] = datetime.now(timezone.utc).isoformat()
        options = dict(repo_id=asset['repository'], repo_type=asset['repo_type'],
                       revision=asset['revision'], filename=asset['file'], cache_dir=str(cache),
                       token=True, force_download=False)
        if request == 'D1':
            local = owned_path(SCRATCH_ROOT / 'data' / 'jepa_wm_wall' / asset['revision'], SCRATCH_ROOT)
            owned_path(local / asset['file'], SCRATCH_ROOT)
            local.mkdir(parents=True, exist_ok=True)
            options['local_dir'] = str(local)
        try:
            print(json.dumps({'request': request, 'status': 'transferring'}), flush=True)
            result = Path(hf_hub_download(**options))
            owned_path(result, SCRATCH_ROOT)
            receipt['destination'] = str(result)
            receipt['actual_bytes'] = result.stat().st_size
            receipt['actual_sha256'] = sha256(result)
            if receipt['actual_bytes'] != asset['bytes'] or receipt['actual_sha256'] != asset['sha256']:
                raise RuntimeError('download integrity mismatch')
            receipt['status'] = 'verified'
        except Exception as exc:
            receipt['status'] = 'failed'
            receipt['error_type'] = type(exc).__name__
            receipt['http_status'] = getattr(getattr(exc, 'response', None), 'status_code', None)
            # Do not log exception text that might contain credential-bearing URLs.
        receipt['elapsed_seconds'] = round(time.monotonic() - started, 3)
        receipt['finished_utc'] = datetime.now(timezone.utc).isoformat()
        (run / (request + '.json')).write_text(json.dumps(receipt, indent=2) + '\n')
        print(json.dumps(receipt), flush=True)
        if receipt['status'] != 'verified':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
