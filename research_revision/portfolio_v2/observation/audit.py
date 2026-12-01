"""Independent Hermite/closed-form audit, no import of instrument or producer."""
import os,json,hashlib,time,math,resource,traceback
from pathlib import Path
import numpy as np
from approved_routing import validate_actual_route
ROOT=Path(__file__).resolve().parent;M=json.loads((ROOT/'manifest.json').read_text());OUT=Path(M['output_directory']);START=time.monotonic()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 report=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],max_replay_error=0.,max_quadrature_error=0.)
 try:
  assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid();assert {p.name for p in OUT.iterdir()}=={'dependencies.json'}
  target=M['target']
  for label in ('manifest','report','allocation','accounting'):
   p=Path(target[label]['path']);assert p.resolve()==p and p.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'));assert sha(p)==target[label]['sha256']
  ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text());j=next(x for x in ledger['jobs'] if x['job_id']==target['job_id']);assert j['status']=='accounted' and j['scheduler_state']=='COMPLETED' and j['exit_code']=='0:0'
  mp=Path(target['manifest']['path']);pm=json.loads(mp.read_text());pr=json.loads(Path(target['report']['path']).read_text());assert pr['status']=='passed' and pr['job_id']==j['job_id'];assert j['run_directory']==str(mp.parent) and pm['request']==j['request'];assert j['manifest_sha256']==target['manifest']['sha256'];assert j['accounting_receipt']==target['accounting']['path']
  alloc=json.loads(Path(target['allocation']['path']).read_text());assert alloc['status']=='passed' and alloc['manifest_sha256']==j['manifest_sha256'] and alloc['job_id']==j['job_id']
  receipt=json.loads(Path(target['accounting']['path']).read_text());f=next(x.split('|') for x in receipt['sacct_stdout'].splitlines() if x.split('|')[0]==j['job_id']);assert f[1:3]==['euhid','rrg-lajoiepy_cpu'] and f[4]=='COMPLETED' and f[6]=='1' and f[8]=='0:0';validate_actual_route(f[2],'cpubase_bycore_b1',f[3])
  for f,h in pm['sha256'].items():assert sha(mp.parent/f)==h
  expected_files={str(Path(pm['output_directory'])/f) for f in ('fixture.npz','dependencies.json')};assert {x['path'] for x in pr['created_files']}==expected_files
  for f in pr['created_files']:assert sha(f['path'])==f['sha256']
  with np.load(Path(pm['output_directory'])/'fixture.npz',allow_pickle=False) as archive:data={k:archive[k] for k in archive.files}
  assert all(np.isfinite(v).all() for v in data.values())
  expected={(d,L,theta) for d in (0.,1.,3.,6.) for L in (0,4,12) for theta in (0.,np.pi/4)};assert len(pr['cases'])==24 and {(x['d'],x['gap'],x['theta']) for x in pr['cases']}==expected
  keys={f'{kind}_{d}' for d in (0.,1.,3.,6.) for kind in ('overlap','quadrature')}|{f'{kind}_{d}_{z}' for kind in ('conditional','likelihood','real') for d in (0.,1.,3.,6.) for z in (-8.,-2.,0.,2.,8.)}|{f'd{d}_L{L}_theta{theta}' for d,L,theta in expected};assert set(data)==keys
  nodes,weights=np.polynomial.hermite.hermgauss(128);z=np.sqrt(2)*nodes;weights=weights/np.sqrt(np.pi);maxq=0.;maxerr=0.
  for d in (0.,1.,3.,6.):
   means=np.array([-d/2,d/2]);ratio=np.exp(z[:,None]*means-means*means/2);gh=(np.sqrt(ratio)*weights[:,None]).T@np.sqrt(ratio);analytic=np.exp(-(means[:,None]-means[None,:])**2/8)
   maxq=max(maxq,float(np.max(abs(gh-analytic))));maxerr=max(maxerr,float(np.max(abs(data[f'overlap_{d}']-analytic))),float(np.max(abs(data[f'quadrature_{d}']-analytic))))
   fixture=np.array([[.6,.2+.1j],[.2-.1j,.4]])
   for value in (-8.,-2.,0.,2.,8.):
    likelihood=np.exp(-(value-means)**2/2)/np.sqrt(2*np.pi);out=fixture*np.sqrt(likelihood[:,None]*likelihood[None,:]);prob=np.trace(out).real;out/=prob;saved=data[f'conditional_{d}_{value}'];assert saved.shape==(2,2) and np.linalg.eigvalsh(saved).min()>-1e-12 and abs(np.trace(saved)-1)<1e-12
    assert abs(float(data[f'likelihood_{d}_{value}'])-prob)<1e-12 and np.max(abs(out-saved))<1e-12
    real=.5*np.block([[out.real,-out.imag],[out.imag,out.real]]);assert data[f'real_{d}_{value}'].shape==(4,4) and np.max(abs(data[f'real_{d}_{value}']-real))<1e-12
    maxerr=max(maxerr,float(np.max(abs(out-saved))))
   for row in [x for x in pr['cases'] if x['d']==d]:
    if time.monotonic()-START>45:raise TimeoutError('audit45sboundary')
    assert all(np.isfinite(v) for v in row.values());L=row['gap'];theta=row['theta'];r=.8*np.exp(-d*d/8)**L;s=np.sin(2*theta);co=np.cos(2*theta)
    states=np.array([[[.5-sign*r*s/2,sign*r*co/2],[sign*r*co/2,.5+sign*r*s/2]] for sign in (1,-1)])
    assert data[f'd{d}_L{L}_theta{theta}'].shape==(2,2,2)
    for state in data[f'd{d}_L{L}_theta{theta}']:assert abs(np.trace(state)-1)<1e-12 and np.linalg.eigvalsh(state).min()>-1e-12
    maxerr=max(maxerr,float(np.max(abs(states-data[f'd{d}_L{L}_theta{theta}']))))
    expected_tv=r*abs(s)*math.erf(d/(2*np.sqrt(2)));expected_mean=r*abs(s)*d;full_tv=.8*abs(s)*math.erf(d/(2*np.sqrt(2)))
    for key,value in dict(trace_distance=r,expected_memory=r,tv=expected_tv,expected_tv=expected_tv,mean_gap=expected_mean,expected_mean_gap=expected_mean,skip_tv=full_tv,dephase_tv=0. if L>0 else full_tv).items():maxerr=max(maxerr,abs(row[key]-value))
    mean_values=[float(weights@(z*(ratio@np.diag(state)))) for state in states];maxq=max(maxq,abs(abs(mean_values[0]-mean_values[1])-expected_mean))
  assert maxerr<1e-8 and maxq<1e-7
  for f,h in pm['sha256'].items():assert sha(mp.parent/f)==h
  for f,h in M['sha256'].items():assert sha(ROOT/f)==h
  report.update(status='passed',case_count=24,max_replay_error=maxerr,max_quadrature_error=maxq)
 except Exception:report.update(status='failed',failure=traceback.format_exc());raise
 finally:
  report['elapsed_seconds']=time.monotonic()-START;report['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;report['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
  with (OUT/'report.json').open('x') as f:json.dump(report,f,indent=2,allow_nan=False)
if __name__=='__main__':main()
