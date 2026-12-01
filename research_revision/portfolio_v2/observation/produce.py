import os,json,hashlib,time,resource,traceback,math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
import instrument as I
ROOT=Path(__file__).resolve().parent;M=json.loads((ROOT/'manifest.json').read_text());OUT=Path(M['output_directory']);START=time.monotonic()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def integrate(f):return quad(f,-np.inf,np.inf,epsabs=1e-11,epsrel=1e-11,limit=160)[0]
def main():
 report=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],cases=[],max_map_error=0.,max_realification_error=0.);arrays={}
 try:
  assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid()
  assert {p.name for p in OUT.iterdir()}=={'dependencies.json'}
  base=[np.array([[.5,.4],[.4,.5]]),np.array([[.5,-.4],[-.4,.5]])];complex_fixture=np.array([[.6,.2+.1j],[.2-.1j,.4]])
  for d in (0.,1.,3.,6.):
   means=np.array([-d/2,d/2]);g=I.overlap(means);quadmap=np.empty((2,2))
   for i in range(2):
    for j in range(2):quadmap[i,j]=integrate(lambda z: float(np.sqrt(I.emission(z,means)[i]*I.emission(z,means)[j])))
   err=float(np.max(abs(g-quadmap)));report['max_map_error']=max(report['max_map_error'],err);assert err<1e-8
   arrays[f'overlap_{d}']=g;arrays[f'quadrature_{d}']=quadmap
   for z in (-8.,-2.,0.,2.,8.):
    rho,prob=I.observed(complex_fixture,z,means);assert np.isfinite(rho).all() and abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho).min()>-1e-12
    k=np.diag(np.sqrt(I.emission(z,means))).astype(complex);raw=I.real_operator(k)@I.real_state(complex_fixture)@I.real_operator(k).T;rr=raw/np.trace(raw)
    error=float(np.max(abs(rr-I.real_state(rho))));assert error<1e-12;report['max_realification_error']=max(report['max_realification_error'],error)
    arrays[f'conditional_{d}_{z}']=rho;arrays[f'likelihood_{d}_{z}']=np.array(prob);arrays[f'real_{d}_{z}']=rr
   for L in (0,4,12):
    post=[]
    for state in base:
     rho=state.copy()
     for step in range(L):rho=I.missing(rho,means)
     post.append(rho)
    trace_distance=float(np.sum(abs(np.linalg.eigvalsh(post[0]-post[1])))/2);expected_memory=.8*np.exp(-d*d/8)**L;assert abs(trace_distance-expected_memory)<1e-12
    for theta in (0.,np.pi/4):
     if time.monotonic()-START>45:raise TimeoutError('45s producer boundary')
     final=[I.action(p,theta) for p in post]
     for state in final:assert abs(np.trace(state)-1)<1e-12 and np.linalg.eigvalsh(state).min()>-1e-12
     density=lambda z,k:float(np.diag(final[k])@I.emission(z,means))
     tv=integrate(lambda z:abs(density(z,0)-density(z,1)))/2
     mean_gap=abs(integrate(lambda z:z*(density(z,0)-density(z,1))))
     predicted_tv=expected_memory*abs(np.sin(2*theta))*math.erf(d/(2*np.sqrt(2)));predicted_mean=expected_memory*abs(np.sin(2*theta))*d
     assert abs(tv-predicted_tv)<1e-8 and abs(mean_gap-predicted_mean)<1e-8
     # Exact Bloch evolution and explicitly different missing-output controls.
     bloch=[]
     for sign in (1.,-1.):
      x=sign*.8*np.exp(-d*d/8)**L;z=-np.sin(2*theta)*x;x=np.cos(2*theta)*x;bloch.append(np.array([[(1+z)/2,x/2],[x/2,(1-z)/2]]))
     assert max(np.max(abs(a-b)) for a,b in zip(final,bloch))<1e-12
     skip=[I.action(p,theta) for p in base]
     dephase=[I.action(np.diag(np.diag(p)) if L>0 else p,theta) for p in base]
     skip_tv=integrate(lambda z:abs(float(np.diag(skip[0]-skip[1])@I.emission(z,means))))/2
     dephase_tv=integrate(lambda z:abs(float(np.diag(dephase[0]-dephase[1])@I.emission(z,means))))/2
     tag=f'd{d}_L{L}_theta{theta}';arrays[tag]=np.array(final)
     report['cases'].append(dict(d=d,gap=L,theta=theta,trace_distance=trace_distance,expected_memory=expected_memory,tv=tv,expected_tv=predicted_tv,mean_gap=mean_gap,expected_mean_gap=predicted_mean,skip_tv=skip_tv,dephase_tv=dephase_tv))
  assert all(np.isfinite(a).all() for a in arrays.values())
  with (OUT/'fixture.npz').open('xb') as f:np.savez(f,**arrays)
  for f,h in M['sha256'].items():assert sha(ROOT/f)==h
  report['status']='passed'
 except Exception:report['status']='failed';report['failure']=traceback.format_exc();raise
 finally:
  report['elapsed_seconds']=time.monotonic()-START;report['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
  report['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
  with (OUT/'report.json').open('x') as f:json.dump(report,f,indent=2,allow_nan=False)
if __name__=='__main__':main()
