"""Bounded metadata audit, no images/features/training, no split chosen post-score."""
from pathlib import Path
import os,json,hashlib,io,zipfile,time
import torch
root=Path('/home/euhid/qiwm_nibi/research_revision')
assert os.environ.get('SLURM_JOB_ID')
torch.set_num_threads(1)
receipt=json.loads((root/'runs/assets_20261019T100016Z_865c8837/D1.json').read_text())
archive=Path(receipt['destination']).resolve(strict=True)
assert archive.is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and archive.stat().st_uid==os.getuid()
assert archive.stat().st_size==receipt['actual_bytes']
started=time.monotonic();tensors={};hashes={}
with zipfile.ZipFile(archive) as z:
 for name in ('states','actions','wall_locations','door_locations'):
  member='wall_single/'+name+'.pth';assert z.getinfo(member).file_size<32*1024**2
  payload=z.read(member);hashes[member]=hashlib.sha256(payload).hexdigest()
  tensors[name]=torch.load(io.BytesIO(payload),map_location='cpu',weights_only=True)
  assert torch.isfinite(tensors[name]).all()
 n=len(tensors['states']);rows=[]
 for i in range(n):
  wall=tensors['wall_locations'][i].flatten();door=tensors['door_locations'][i].flatten()
  assert (wall==wall[0]).all() and (door==door[0]).all()
  geometry=[float(wall[0]),float(door[0])]
  trajectory=hashlib.sha256(tensors['states'][i].numpy().tobytes()+tensors['actions'][i].numpy().tobytes()).hexdigest()
  image=z.getinfo(f'wall_single/obses/episode_{i:03d}.pth')
  rows.append({'episode':i,'geometry':geometry,'state_action_sha256':trajectory,'image_zip_crc32':image.CRC,'image_expanded_bytes':image.file_size})
summary={'status':'passed','kind':'metadata audit only; no model/evaluation scores','job_id':os.environ['SLURM_JOB_ID'],'dataset_revision':receipt['revision'],'archive_verified_sha256':receipt['actual_sha256'],'member_hashes':hashes,'episodes':n,'geometry_count':len({tuple(r['geometry']) for r in rows}),'unique_state_action_trajectories':len({r['state_action_sha256'] for r in rows}),'unique_image_zip_crc':len({r['image_zip_crc32'] for r in rows}),'state_min':float(tensors['states'].min()),'state_max':float(tensors['states'].max()),'rows':rows,'elapsed_seconds':time.monotonic()-started}
with Path('data_audit.json').open('x') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='rows'},indent=2))
