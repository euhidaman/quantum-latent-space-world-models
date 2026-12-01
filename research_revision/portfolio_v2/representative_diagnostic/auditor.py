"""Independent saved-output checks; no producer import in case replay."""
import numpy as np
import audit_ops as v
import replay
from source_io import selected,ORIGINS,validate_output
from runtime import deadline

def audit_case(z,meta,reference):
 n,seed,ci=(meta[k] for k in ['n','seed','condition']);inputs=selected(n,seed,ci);row=(seed-63001)*4+ci
 assert set(meta)=={'n','seed','condition','origins','load_seconds','arms'}
 assert n in [2,3,4] and seed in range(63001,63017) and ci in range(4);validate_output(z,n)
 assert meta['arms']==['pre','saved_post','root4','direct4'] and reference[n]['case'][row].tolist()==[seed,ci]
 _,_,out,index=replay.space(n);expected=set();assert len(meta['origins'])==4
 for oi,(item,record) in enumerate(zip(inputs,meta['origins'])):
  deadline();assert all(record[k]==item[k] for k in ['origin','operation','pre_id','post_id']);assert record['origin']==ORIGINS[oi]
  assert set(record)=={'origin','operation','pre_id','post_id','state_bytes','source_pre_bytes','shape_cost','decode_seconds','compression_seconds','forecast_seconds','local_future_mean','total_future_mean','local_state_tv','total_state_tv'}
  def get(s):expected.add(f'o{oi}_{s}');return z[f'o{oi}_{s}']
  pre=v.dense(item['pre']);post=v.dense(item['post']);assert pre.min()>=0 and post.min()>=0;p=get('probabilities');v.close(p.sum(1),np.ones(4));v.close(p[0],pre);v.close(p[1],post)
  truth=get('truth');v.close(truth,reference[n]['q'][row,oi]);payload=[pre.nbytes,sum(c.nbytes for c in item['post'])];diagnostics=[]
  for ai,name in [(2,'root4'),(3,'direct4')]:
   cores=[get(f'{name}_core{j}') for j in range(n)];spectra=[get(f'{name}_spectrum{j}') for j in range(n-1)]
   raw=v.contraction(cores);root=name=='root4';value=raw**2 if root else np.maximum(raw,0);mass=value.sum();assert np.isfinite(mass) and mass>0;v.close(value/mass,p[ai])
   # Right canonical validation: reverse axes AND both virtual bonds explicitly.
   reverse=[c.transpose(2,1,0) for c in cores[::-1]];input_value=np.sqrt(pre) if root else pre
   right_input=input_value.reshape((6,)*n).transpose(tuple(range(n-1,-1,-1))).reshape(-1)
   v.spectra_check(reverse,spectra,right_input,n,4)
   payload.append(sum(c.nbytes for c in cores));assert payload[-1]<=8*(48+96*(n-2))
   diagnostics.append([raw.sum(),np.linalg.norm(raw),-np.minimum(raw,0).sum(),mass,abs(p[ai]-(raw**2 if root else raw)).sum()])
  assert record['state_bytes']==payload and record['source_pre_bytes']==sum(c.nbytes for c in item['pre'])
  cost=record['shape_cost'];assert set(cost)=={'source_core_shapes','source_shape_site_int64_bytes','pure_shape_site_int64_bytes','dense_probability_bytes','contraction_explicit_allowance_bytes','svd','svd_explicit_allowance_bytes','scope'}
  assert cost['dense_probability_bytes']==8*6**n and cost['pure_shape_site_int64_bytes']==32*n
  for phase in ['pre','post']:
   cs=item[phase];assert cost['source_core_shapes'][phase]==[list(c.shape) for c in cs] and cost['source_shape_site_int64_bytes'][phase]==40*n
   estimates=[]
   for j,c in enumerate(cs):
    l,_,k,r=c.shape;S=6**j;pair=max(6*S*l*k*r,6*l*l*r*r,6*S*r*r)
    estimates.append(8*(S*l*l+c.size+2*pair+12*S*r*r))
   assert cost['contraction_explicit_allowance_bytes'][phase]==sum(c.nbytes for c in cs)+max(estimates)+16*6**n
  left=1;temporary=[];assert len(cost['svd'])==n-1
  for j,entry in enumerate(cost['svd']):
   rows=6*left;cols=6**(n-j-1);thin=min(rows,cols);b=8*(rows*cols+rows*thin+thin+thin*cols+min(4,thin)*cols)
   assert entry==dict(rows=rows,cols=cols,thin=thin,explicit_arrays_bytes=b);temporary.append(b);left=min(4,thin)
  assert cost['svd_explicit_allowance_bytes']==24*6**n+8*(48+96*(n-2))+2*max(temporary)
  v.close(get('raw_diagnostics'),np.array(diagnostics));forecast=replay.query(p,n,index,out);v.close(get('forecasts'),forecast)
  trueforecast=replay.query(truth[None],n,index,out)[0];v.close(get('true_forecast'),trueforecast);v.close(trueforecast,reference[n]['forecasts'][row,oi,0])
  local=.5*np.sum(abs(forecast-forecast[:1]),axis=-1);total=.5*np.sum(abs(forecast-trueforecast),axis=-1)
  state=.5*np.sum(abs(p-pre),axis=-1);h2=.5*np.sum((np.sqrt(p)-np.sqrt(pre))**2,axis=-1);state_total=.5*np.sum(abs(p-truth),axis=-1)
  for name,value in [('local_future_tv',local),('total_future_tv',total),('local_state_tv',state),('local_h2',h2),('total_state_tv',state_total)]:v.close(get(name),value)
  assert np.max(local-state[:,None,None])<=1e-10
  assert np.max(total-local-total[:1])<=1e-10 and np.max(state_total-state-state_total[:1])<=1e-10
  for name,value in [('local_future_mean',local.mean((1,2))),('total_future_mean',total.mean((1,2))),('local_state_tv',state),('total_state_tv',state_total)]:v.close(record[name],value)
  for key in ['decode_seconds','forecast_seconds']:assert np.isfinite(record[key]) and record[key]>=0
  assert len(record['compression_seconds'])==2 and all(np.isfinite(t) and t>=0 for t in record['compression_seconds'])
 assert set(z)==expected and all(a.dtype==np.float64 and np.isfinite(a).all() and a.nbytes<=64*1024**2 for a in z.values())
 assert np.isfinite(meta['load_seconds']) and meta['load_seconds']>=0
 return meta

def aggregate(cases,timing_only=False):
 if not timing_only:assert [(r['n'],r['seed'],r['condition']) for r in cases]==[(n,s,c) for n in [2,3,4] for s in range(63001,63017) for c in range(4)]
 result={}
 for n in [2,3,4]:
  rows=[r for r in cases if r['n']==n];assert len(rows)==64
  local=np.array([[o['local_future_mean'] for o in r['origins']] for r in rows]);total=np.array([[o['total_future_mean'] for o in r['origins']] for r in rows])
  seeds=np.array([local[4*i:4*i+4].mean((0,1)) for i in range(16)])
  result[str(n)]=dict(local_future_mean=local.mean((0,1)).tolist(),total_future_mean=total.mean((0,1)).tolist(),per_seed_local=seeds.tolist(),per_condition_local=np.array([local[i::4].mean((0,1)) for i in range(4)]).tolist(),per_origin_local=local.mean(0).tolist())
 values=np.array(result['4']['per_seed_local']);draws=np.random.default_rng(74021).integers(0,16,(10000,16));decisions={}
 for key,j in [('saved_post',1),('direct4',3)]:
  delta=values[:,2]-values[:,j];bootstrap=np.sum(delta[draws],axis=1)/16;interval=np.percentile(bootstrap,[2.5,97.5]);threshold=max(.002,.1*np.sum(values[:,j])/16)
  decisions[key]=dict(delta=float(np.sum(delta)/16),bootstrap95=interval.tolist(),threshold=float(threshold),passed=bool(-np.sum(delta)/16>=threshold and interval[1]<0))
 return dict(by_n=result,decisions=decisions,primary_passed=decisions['saved_post']['passed'],specificity_passed=decisions['direct4']['passed'])

def compare_summary(observed,expected):
 assert set(observed)==set(expected)
 assert set(observed['by_n'])=={'2','3','4'} and set(observed['decisions'])=={'saved_post','direct4'}
 assert type(observed['primary_passed']) is bool and type(observed['specificity_passed']) is bool
 for n,z in expected['by_n'].items():
  assert set(observed['by_n'][n])==set(z)
  for k,value in z.items():v.close(observed['by_n'][n][k],value)
 for name,z in expected['decisions'].items():
  assert set(observed['decisions'][name])=={'delta','bootstrap95','threshold','passed'} and type(observed['decisions'][name]['passed']) is bool
  assert observed['decisions'][name]['passed']==z['passed']
  for key in ['delta','bootstrap95','threshold']:v.close(observed['decisions'][name][key],z[key])
 assert observed['primary_passed']==expected['primary_passed'] and observed['specificity_passed']==expected['specificity_passed']

def fixtures():
 # Producer dependency only for explicit correctness fixtures, never case replay.
 import kernel,process
 for n in [2,3,4]:
  grid=np.indices((6,)*n);q=(1+sum((i+1)*grid[i] for i in range(n))).astype(float).reshape(-1);q/=q.sum()
  _,_,out,idx=replay.space(n);v.close(process.forecasts(q[None],process.geometry(n)),replay.query(q[None],n,idx,out))
  for root in [False,True]:
   val=np.sqrt(q) if root else q;rev=val.reshape((6,)*n).transpose(tuple(range(n-1,-1,-1))).reshape(-1);rc,sp=kernel.decompose(rev,n,36);cs=[c.transpose(2,1,0).copy() for c in rc[::-1]];v.close(v.contraction(cs),val);v.spectra_check(rc,sp,rev,n,36)
   p,_,_,_=kernel.compress(q,n,root);assert p.min()>=0;v.close(p.sum(),1.)
   # Product/rank-deficient input, repeated singular values included at zero.
   prod=np.zeros(6**n);prod[sum(i*6**(n-i-1) for i in range(n))]=1.;p,cs,sp,_=kernel.compress(prod,n,root);v.close(p,prod)
   if root:cs[-1]*=-1;v.close(kernel.decode(cs,True)[0],prod)
 raw=np.array([-1.,2.,0.,0.,0.,0.]).reshape(1,6,1);p,d=kernel.decode([raw],False);v.close(p,[0,1,0,0,0,0]);v.close(d[2],1.)
 try:kernel.decode([np.full((1,6,1),-1.)],False)
 except AssertionError:pass
 else:raise AssertionError('zero clipped mass must fail')
 tied=np.zeros((6,6));tied[np.arange(5),np.arange(5)]=.2
 for root in [False,True]:
  p,cs,sp,_=kernel.compress(tied.reshape(-1),2,root);reverse=[c.transpose(2,1,0) for c in cs[::-1]];value=np.sqrt(tied) if root else tied
  v.close(sp[0][:5],np.full(5,np.sqrt(.2) if root else .2));v.spectra_check(reverse,sp,value.T.reshape(-1),2,4);assert p.min()>=0;v.close(p.sum(),1.)
 return dict(asymmetric_axis_and_action=True,full_rank=True,rank_deficient=True,positive_boundary_tie=True,global_sign=True,negative_clipping=True,zero_mass_failure=True,maximum_error=v.MAX)
