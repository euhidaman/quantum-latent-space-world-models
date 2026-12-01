"""Explicit complete-workload components; profile fixtures only, no DEV access."""
import io,json,time
import numpy as np
import torch
import data,metrics,independent,audit,audit_schema,checkpoint_validation
from runtime import OUT,sha
from check_evidence import require

def timed(call):
    start=time.monotonic();value=call();return time.monotonic()-start,value
def npz_bytes(**arrays):
    b=io.BytesIO();np.savez(b,**arrays);return b.getvalue()
def components(arm,ck,train,cal,p32,p64,pgap,fixture):
    out={};gap={k:v.copy() for k,v in cal.items()};gap['dt'][:]=2
    for tag,d,h in [('cal',cal,32),('id',cal,64),('gap',gap,64)]:
        out['independent_'+tag+'_seconds'],_=timed(lambda:independent.predict(ck['state'],arm,d,h))
    out['reference_id_seconds'],reference=timed(lambda:independent.reference(cal))
    out['reference_gap_seconds'],_=timed(lambda:independent.reference(gap))
    out['producer_reference_id_seconds'],_=timed(lambda:data.oracle(cal))
    out['producer_reference_gap_seconds'],_=timed(lambda:data.oracle(gap))
    out['markov_fit_seconds'],transition=timed(lambda:data.markov_fit(train))
    out['markov_id_seconds'],_=timed(lambda:data.markov_predict(transition,cal))
    out['markov_gap_seconds'],_=timed(lambda:data.markov_predict(transition,gap))
    out['seeded_initial_validation_seconds'],_=timed(lambda:[audit_schema.initial(f,s) for f in ['q_tree','c_multiscale'] for s in [92101,92901,92902,92903]])
    out['canonical_validation_seconds'],_=timed(lambda:checkpoint_validation.validate(ck,arm,92101,.001,7))
    out['max_rng_validation_seconds'],_=timed(lambda:np.random.default_rng(92101).integers(0,4096,size=(8000,32)))
    def reductions():
        return {k:metrics.summary(p64[:,sl],reference[:,sl],cal['y'][:,64:][:,sl]) for k,sl in [('full',slice(None)),('primary',slice(0,32)),('long',slice(32,None))]}
    out['producer_three_slice_reduction_seconds'],reduced=timed(reductions)
    def independent_reductions():
        for k,sl in [('full',slice(None)),('primary',slice(0,32)),('long',slice(32,None))]:
            independent_result=audit.reductions(p64[:,sl],reference[:,sl],cal['y'][:,64:][:,sl]);audit.check_reduction('profile_'+arm+k,reduced[k],independent_result)
    out['audited_three_slice_reduction_seconds'],_=timed(independent_reductions)
    contrast=np.tile(data.kl(reference,p64).mean(1),(3,1))
    out['bootstrap_seconds'],_=timed(lambda:metrics.bootstrap(contrast))
    event_times=[]
    for i in range(10):
        sec,_=timed(lambda:require('profile_durable_event',True,arm=arm,index=i));event_times.append(sec)
    out['durable_event_seconds']=max(event_times)
    constructors={
        'cal':lambda:npz_bytes(pred=p32),'dev':lambda:npz_bytes(pred=p64),
        'final_cal':lambda:npz_bytes(pred=p32,fixture_initial=fixture,fixture_final=fixture),
        'reference':lambda:npz_bytes(prob=reference),
        'simple':lambda:npz_bytes(markov=reference,persistence=reference),
        'reductions':lambda:json.dumps(reduced,allow_nan=False).encode(),
    }
    examples={};serialization_seconds={}
    for name,call in constructors.items():serialization_seconds[name],examples[name]=timed(call)
    write_seconds={};read_hash_seconds={};sizes={}
    for name,blob in examples.items():
        path=OUT/f'{arm}_cost_sample_{name}.bin';start=time.monotonic()
        with path.open('xb') as f:f.write(blob);f.flush()
        write_seconds[name]=time.monotonic()-start;sizes[name]=len(blob)
        read_hash_seconds[name],_=timed(lambda:sha(path))
    out.update(serialization_build_seconds=serialization_seconds,serialization_write_seconds=write_seconds,serialized_bytes=sizes,read_hash_seconds=read_hash_seconds)
    # Explicit conservative metadata/events/log bounds; no assumed compressed-array savings.
    ckbytes=(OUT/(arm+'_profile_checkpoint.pt')).stat().st_size
    out['checkpoint_bytes']=ckbytes
    out['fit_output_bytes_for_arm']=57*(ckbytes+sizes['cal'])+5*sizes['final_cal']+6*sizes['dev']+26000*256+5*1024**2+6*sizes['reductions']+5*ckbytes
    out['hash_seconds_per_byte']=max(read_hash_seconds[k]/max(1,sizes[k]) for k in sizes)
    return out

def cache_scope(arm,batch=32,length=128):
    if arm.startswith('q'):
        rows=[dict(name=n,shape=[batch,length,16],dtype='complex64',bytes=batch*length*16*8,alias='reshape views share their underlying returned map arrays') for n in ['leaf','channel','positive']]
        if arm=='q_tree':
            rows.append(dict(name='all normalized bottom-up levels',shapes=[[batch,n,16] for n in [128,64,32,16,8,4,2,1]],dtype='complex64',bytes=batch*(2*length-1)*16*8,alias='level0 is a new normalized array; other levels distinct'))
            rows.append(dict(name='outside construction peak explicit arrays',shapes=[[batch,64,16],[batch,64,16],[batch,64,16],[batch,128,16]],dtype='complex64',bytes=batch*320*16*8,alias='old env,left,right,stacked next env; reshape aliases stack; not all levels persist without autograd'))
        else:
            rows.extend([dict(name='normalized prefix list',shape=[batch,length,16],dtype='complex64',bytes=batch*length*16*8,alias='length separate arrays'),dict(name='outside list plus stacked result',shape=[2,batch,length,16],dtype='complex64',bytes=2*batch*length*16*8,alias='stack allocates a copy before list is released')])
        rows.append(dict(name='fusion Gamma',shape=[16,16,16],dtype='complex64',bytes=4096*8,alias='permute views can allocate contraction temporaries separately'))
    else:
        rows=[dict(name='recurrent hidden state',shape=[batch,32],dtype='float32',bytes=batch*32*4,alias='previous/current/cell intermediates coexist during step'),dict(name='forecast output list and stacked output',shape=[2,batch,64],dtype='float32',bytes=2*batch*64*4,alias='stack duplicates list entries until return')]
    return dict(named_arrays=rows,named_scope_bytes=sum(v['bytes'] for v in rows),qualification='Analytic named-array accounting at stated batch/history, not measured total or exact lifetime peak. Parameters/optimizer, input casts, contraction/GRU temporaries and saved autograd tensors are additional; measured CUDA peak and saved-storage instrumentation cover actual allocation. No scalar coefficient-count memory claim.')
