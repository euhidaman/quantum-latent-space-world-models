"""Bounded nonpickle case schema, validated before loading numerical arrays."""
import json,zipfile,math
from pathlib import Path
import numpy as np

def write_case(root,name,z,meta,storage):
    assert len(z)<=320 and all(v.nbytes<=128*1024**2 for v in z.values())
    document=json.dumps(meta,allow_nan=False);assert len(document.encode())<=128*1024
    payload=sum(v.nbytes for v in z.values());bound=2387840 if meta['n']==2 else 4696064
    assert payload+256*1024<=bound;storage(payload+256*1024)
    assert not (root/(name+'.npz')).exists();np.savez(root/(name+'.npz'),**z)
    (root/(name+'.json')).write_text(document)
    total=sum((root/(name+ext)).stat().st_size for ext in ['.npz','.json']);assert total<=bound
    return total

def load_case(root,name):
    meta_path=root/(name+'.json');p=root/(name+'.npz');assert meta_path.resolve()==meta_path and p.resolve()==p
    assert meta_path.stat().st_size<=128*1024
    meta=json.loads(meta_path.read_text());n=meta['n'];assert n in [2,3] and meta['seed'] in range(75001,75017) and meta['condition'] in [0,1]
    assert p.stat().st_size+meta_path.stat().st_size<=(2387840 if n==2 else 4696064)
    total=0;names=[]
    with zipfile.ZipFile(p) as f:
        for member in f.infolist():
            assert member.filename.endswith('.npy') and '/' not in member.filename and member.file_size<=128*1024**2
            with f.open(member) as h:
                version=np.lib.format.read_magic(h);assert version==(1,0);shape,order,dtype=np.lib.format.read_array_header_1_0(h)
                assert not order and dtype in [np.dtype('float64'),np.dtype('int64'),np.dtype('bool')]
                size=math.prod(shape)*dtype.itemsize;assert size<=128*1024**2;total+=size
            names.append(member.filename[:-4])
    assert len(names)==len(set(names))<=320 and total<=128*1024**2
    with np.load(p,allow_pickle=False) as src:z={k:src[k] for k in src.files}
    assert sum(v.nbytes for v in z.values())==total
    exact={'path':((17,n),'int64'),'heading_uniform':((n,),'float64'),'process_uniform':((16,n),'float64'),'detection_uniform':((16,n),'float64'),'observations':((16,9),'int64'),'q':((4,36**n),'float64'),'forecasts':((4,5,2,2,math.comb(8+n,n)),'float64'),'identity_forecasts':((4,5,2,2,n,9),'float64'),'valid':((4,5),'bool'),'tv':((4,5,2,2),'float64'),'identity_tv':((4,5,2,2),'float64'),'outcomes':((math.comb(8+n,n),9),'int64')}
    for key,(shape,dtype) in exact.items():assert z[key].shape==shape and z[key].dtype==np.dtype(dtype),key
    for key,a in z.items():
        assert np.isfinite(a).all(),key
        if key in exact:continue
        bits=key.split('_');assert len(bits)==3 and bits[0][0]=='t' and 1<=int(bits[0][1:])<=16 and bits[1] in ['k8','k32','k128'];k=int(bits[1][1:]);part=bits[2]
        if part=='f':assert a.ndim==3 and a.shape[0]<=k and a.shape[1:]==(n,36) and a.dtype==np.float64
        else:assert a.ndim==1 and a.size<=6*k and a.dtype==(np.float64 if part in ['w','raw'] else np.int64) and part in ['w','raw','groups','first','selected']
        if part in ['w','f','raw']:
            assert not a.size or a.min()>=0,key
            if part=='w' and a.size:assert abs(a.sum()-1)<=1e-10,key
            if part=='f' and a.size:assert np.max(abs(a.sum(-1)-1))<=1e-10,key
    assert z['q'].min()>=0 and np.max(abs(z['q'].sum(1)-1))<=1e-10
    for key in ['forecasts','identity_forecasts']:
        a=z[key];assert a.min()>=0 and np.max(abs(a[z['valid']].sum(-1)-1))<=1e-10,key
        assert np.all(a[~z['valid']]==0),key
    for key in ['tv','identity_tv']:assert z[key].min()>=0 and z[key].max()<=1+1e-10
    return z,meta
