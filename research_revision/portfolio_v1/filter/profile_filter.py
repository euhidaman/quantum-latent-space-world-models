import hashlib,json,os,resource,time,traceback
from pathlib import Path
import torch
from models import create,nll,realblock,DT,CD
from process import generate,oracle,law
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def checks():
 torch.manual_seed(17);model=create('hqmm3');data=generate(8,12001);a,y,v=[data[k] for k in ('actions','outcomes','visible')]
 p,states=model(a,y,v,True);k=model.operators();identity=(k.mH@k).sum((1,2));completeness=float((identity-torch.eye(3)).abs().max());assert completeness<1e-9
 eig=float(torch.linalg.eigvalsh(states).min());trace=float((states.diagonal(dim1=-2,dim2=-1).sum(-1)-1).abs().max());assert eig>=-1e-9 and trace<1e-9 and float((p.sum(-1)-1).abs().max())<1e-9
 rho=model.initial_state(8);op=k[a[:,0]];q,post=model.step(rho,a[:,0],k);rb=(realblock(op)@realblock(rho)[:,None,None]@realblock(op).mT).sum(2)
 realerr=float((rb-realblock(post)).abs().max());assert realerr<1e-9
 real_probability=rb.diagonal(dim1=-2,dim2=-1).sum(-1)/2;real_probability_error=float((real_probability-q).abs().max());assert real_probability_error<1e-9
 y2=y.clone();y2[:,8:16]=(y2[:,8:16]+1)%4
 assert torch.equal(model(a,y2,v),p)
 y3=y.clone();y3[:,18:]=(y3[:,18:]+1)%4
 assert torch.equal(model(a,y3,v)[:,:19],p[:,:19])
 quo=float((oracle(a,y,v,4)-data['oracle']).abs().max());assert quo<1e-9
 # Classical joint transition/emission as an explicit Kraus lift on a diagonal density.
 t=torch.rand(4,2,2,dtype=DT);t=t/t.sum((0,1),keepdim=True);ks=torch.zeros(4,4,2,2,dtype=CD)
 for o in range(4):
  for j in range(2):
   for i in range(2):ks[o,2*j+i,j,i]=t[o,j,i].sqrt()
 b=torch.tensor([.3,.7],dtype=DT);lift=(ks@torch.diag(b).to(CD)@ks.mH).sum(1);classical=torch.einsum('yji,i->yj',t,b);lift_error=float((lift.diagonal(dim1=-2,dim2=-1).real-classical).abs().max());assert lift_error<1e-9
 loss=nll(p,y);loss.backward();assert all(x.grad is not None and torch.isfinite(x.grad).all() for x in model.parameters())
 direction=torch.randn_like(model.raw);direction=direction/torch.linalg.vector_norm(direction);analytic=float((model.raw.grad.conj()*direction).sum().real);original=model.raw.detach().clone();eps=1e-5
 with torch.no_grad():
  model.raw.copy_(original+eps*direction);plus=float(nll(model(a,y,v),y));model.raw.copy_(original-eps*direction);minus=float(nll(model(a,y,v),y));model.raw.copy_(original)
 numerical=(plus-minus)/(2*eps);diff=abs(analytic-numerical);assert diff<=1e-7+1e-4*abs(numerical)
 blind=oracle(torch.ones_like(a),y,v);action=float((blind-data['oracle']).abs().max());assert action>1e-6
 for kind in ('classical9','classical4','gru8'):
  m=create(kind);z=m(a,y,v);assert torch.equal(m(a,y2,v),z);assert torch.equal(m(a,y3,v)[:,:19],z[:,:19]);assert float((z.sum(-1)-1).abs().max())<1e-9
 return {'completeness_max_abs':completeness,'minimum_density_eigenvalue':eig,'trace_max_abs':trace,'realification_max_abs':realerr,'realified_likelihood_max_abs':real_probability_error,'quotient_max_abs':quo,'classical_lift_max_abs':lift_error,'directional_gradient_abs_error':diff,'directional_gradient_analytic':analytic,'directional_gradient_finite_difference':numerical,'masked_target_invariance':True,'causal_prefix':True,'action_oracle_sensitivity':action}

def main():
 root=Path(__file__).resolve().parent;manifest=json.loads((root/'manifest.json').read_text());out=Path(manifest['output_directory']);assert out.resolve()==out
 start=time.monotonic();report={'status':'failed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'arms':[]}
 try:
  for f,h in manifest['sha256'].items():assert sha(root/f)==h
  torch.set_num_threads(1);torch.use_deterministic_algorithms(True);report['checks']=checks();assert torch.cuda.is_available()
  data={'train':generate(256,31001),'development':generate(128,31002)};torch.save(data,out/'data.pt');report['data_sha256']=sha(out/'data.pt')
  for kind in ('hqmm3','classical9','classical4','gru8'):
   torch.manual_seed(17);model=create(kind).cuda();opt=torch.optim.Adam(model.parameters(),lr=.003);batch=[data['train'][k][:32].cuda() for k in ('actions','outcomes','visible')]
   torch.save(model.state_dict(),out/(kind+'_initial.pt'));initial_hash=sha(out/(kind+'_initial.pt'));times=[];losses=[];gradient_norms=[];torch.cuda.reset_peak_memory_stats()
   for step in range(25):
    if time.monotonic()-start>110:raise RuntimeError('profile runner110s stop')
    torch.cuda.synchronize();t=time.perf_counter();opt.zero_grad();pred=model(*batch);loss=nll(pred,batch[1]);loss.backward();assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters());gn=float(torch.nn.utils.clip_grad_norm_(model.parameters(),1));assert gn>0;gradient_norms.append(gn);opt.step();torch.cuda.synchronize()
    if step>=5:times.append(time.perf_counter()-t)
    losses.append(float(loss.detach()))
   with torch.no_grad():prediction=model(*batch).cpu()
   torch.save({'model':model.state_dict(),'predictions':prediction,'outcomes':batch[1].cpu()},out/(kind+'_profile.pt'))
   report['arms'].append({'kind':kind,'seed':17,'raw_real_parameters':sum(p.numel()*(2 if p.is_complex() else 1) for p in model.parameters()),'intrinsic_state_dof':{'hqmm3':8,'classical9':8,'classical4':3,'gru8':8}[kind],'stored_state_reals':{'hqmm3':18,'classical9':9,'classical4':4,'gru8':8}[kind],'initial_sha256':initial_hash,'final_sha256':sha(out/(kind+'_profile.pt')),'losses':losses,'gradient_norms_before_clip':gradient_norms,'step_seconds':times,'mean_step_seconds':sum(times)/len(times),'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'peak_reserved_bytes':torch.cuda.max_memory_reserved()});print(json.dumps(report['arms'][-1]),flush=True)
  report['status']='passed'
 except Exception as e:report['error']=repr(e);report['traceback']=traceback.format_exc();raise
 finally:
  report.update(elapsed_seconds=time.monotonic()-start,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,created_files=[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in out.iterdir() if p.is_file()]);(out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
