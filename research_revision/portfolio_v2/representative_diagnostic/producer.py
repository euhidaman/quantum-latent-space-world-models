"""Fixed same-input local counterfactual; never feeds predictions into J7."""
import time
import numpy as np
import kernel,process
from source_io import selected,ORIGINS,validate_output
from runtime import deadline
ARMS=('pre','saved_post','root4','direct4')

def shape_cost(inputs,n):
 shapes={phase:[list(c.shape) for c in inputs[phase]] for phase in ['pre','post']};dense=6**n*8;contraction={}
 for phase,cs in [(k,inputs[k]) for k in ['pre','post']]:
  history=1;allowances=[]
  for c in cs:
   l,x,k,r=c.shape
   pair=max(history*l*6*k*r,6*l*l*r*r,history*6*r*r)
   allowances.append(8*(history*l*l+c.size+2*pair+2*history*6*r*r));history*=6
  contraction[phase]=sum(c.nbytes for c in cs)+max(allowances)+2*dense
 left=1;svd=[]
 for j in range(n-1):
  rows=left*6;cols=6**(n-j-1);thin=min(rows,cols)
  svd.append(dict(rows=rows,cols=cols,thin=thin,explicit_arrays_bytes=8*(rows*cols+rows*thin+thin+thin*cols+min(4,thin)*cols)))
  left=min(4,thin)
 return dict(source_core_shapes=shapes,source_shape_site_int64_bytes={k:8*sum(len(shape)+1 for shape in v) for k,v in shapes.items()},pure_shape_site_int64_bytes=32*n,dense_probability_bytes=dense,contraction_explicit_allowance_bytes=contraction,svd=svd,svd_explicit_allowance_bytes=3*dense+8*(48+96*(n-2))+2*max(x['explicit_arrays_bytes'] for x in svd),scope='Shape-derived explicit-array allowances; logical shape/site metadata, not Python object memory or opaque LAPACK allocations; process RSS separately measured')

def make_case(n,seed,ci,reference):
 begin=time.perf_counter();inputs=selected(n,seed,ci);loading=time.perf_counter()-begin;g=process.geometry(n);row=(seed-63001)*4+ci
 assert reference[n]['case'][row].tolist()==[seed,ci];records={};summaries=[]
 for oi,item in enumerate(inputs):
  deadline();start=time.perf_counter();pre=kernel.dense(item['pre']);post=kernel.dense(item['post']);decode_seconds=time.perf_counter()-start
  for q in (pre,post):assert q.shape==(6**n,) and np.isfinite(q).all() and q.min()>=0 and abs(q.sum()-1)<=1e-10
  probabilities=[pre,post];times=[];payload=[pre.nbytes,sum(c.nbytes for c in item['post'])];diags=[]
  for name,root in [('root4',True),('direct4',False)]:
   start=time.perf_counter();q,cores,spectra,diag=kernel.compress(pre,n,root);times.append(time.perf_counter()-start);probabilities.append(q);payload.append(sum(c.nbytes for c in cores));diags.append(diag)
   for j,c in enumerate(cores):records[f'o{oi}_{name}_core{j}']=c
   for j,s in enumerate(spectra):records[f'o{oi}_{name}_spectrum{j}']=s
  probabilities=np.stack(probabilities);truth=reference[n]['q'][row,oi];start=time.perf_counter();forecast=process.forecasts(probabilities,g);forecast_seconds=time.perf_counter()-start
  trueforecast=reference[n]['forecasts'][row,oi,0]
  records[f'o{oi}_probabilities']=probabilities;records[f'o{oi}_truth']=truth;records[f'o{oi}_forecasts']=forecast;records[f'o{oi}_true_forecast']=trueforecast;records[f'o{oi}_raw_diagnostics']=np.stack(diags)
  local=.5*abs(forecast-forecast[:1]).sum(-1);total=.5*abs(forecast-trueforecast).sum(-1)
  records[f'o{oi}_local_future_tv']=local;records[f'o{oi}_total_future_tv']=total
  state=.5*abs(probabilities-pre).sum(-1);h2=.5*((np.sqrt(probabilities)-np.sqrt(pre))**2).sum(-1);state_total=.5*abs(probabilities-truth).sum(-1)
  records[f'o{oi}_local_state_tv']=state;records[f'o{oi}_local_h2']=h2;records[f'o{oi}_total_state_tv']=state_total
  assert np.max(local-state[:,None,None])<=1e-10
  summaries.append(dict(origin=item['origin'],operation=item['operation'],pre_id=item['pre_id'],post_id=item['post_id'],state_bytes=payload,source_pre_bytes=sum(c.nbytes for c in item['pre']),shape_cost=shape_cost(item,n),decode_seconds=decode_seconds,compression_seconds=times,forecast_seconds=forecast_seconds,local_future_mean=local.mean((1,2)).tolist(),total_future_mean=total.mean((1,2)).tolist(),local_state_tv=state.tolist(),total_state_tv=state_total.tolist()))
 validate_output(records,n)
 return records,dict(n=n,seed=seed,condition=ci,origins=summaries,load_seconds=loading,arms=list(ARMS))

def aggregate(cases,allow_timing_replication=False):
 if not allow_timing_replication:assert [(c['n'],c['seed'],c['condition']) for c in cases]==[(n,s,c) for n in (2,3,4) for s in range(63001,63017) for c in range(4)]
 answer={}
 for n in (2,3,4):
  rows=[c for c in cases if c['n']==n];assert len(rows)==64
  values=np.array([[o['local_future_mean'] for o in c['origins']] for c in rows]);total=np.array([[o['total_future_mean'] for o in c['origins']] for c in rows]);assert values.shape==(64,4,4)
  seeds=values.mean(1).reshape(16,4,4).mean(1)
  answer[str(n)]=dict(local_future_mean=values.mean((0,1)).tolist(),total_future_mean=total.mean((0,1)).tolist(),per_seed_local=seeds.tolist(),per_condition_local=values.reshape(16,4,4,4).mean((0,2)).tolist(),per_origin_local=values.mean(0).tolist())
 a=np.array(answer['4']['per_seed_local']);idx=np.random.default_rng(74021).integers(0,16,(10000,16));decisions={}
 for name,j in [('saved_post',1),('direct4',3)]:
  d=a[:,2]-a[:,j];interval=np.quantile(d[idx].mean(1),[.025,.975]);threshold=max(.002,.1*a[:,j].mean())
  decisions[name]=dict(delta=float(d.mean()),bootstrap95=interval.tolist(),threshold=float(threshold),passed=bool(-d.mean()>=threshold and interval[1]<0))
 return dict(by_n=answer,decisions=decisions,primary_passed=decisions['saved_post']['passed'],specificity_passed=decisions['direct4']['passed'])
