import torch

def cpu(x):
    if isinstance(x, torch.Tensor): return x.detach().cpu()
    if isinstance(x, dict): return {k:cpu(v) for k,v in x.items()}
    if isinstance(x, list): return [cpu(v) for v in x]
    return x


def subset(x, ix): return {k:v[ix] for k,v in x.items()}


def metrics(pred, target, rows):
    f=(pred['features'].double()-target['features'].double()).square().mean((-1,-2)).cpu()
    p=(pred['proprio'].double()-target['proprio'].double()).square().mean(-1).cpu()
    assert torch.isfinite(f).all() and torch.isfinite(p).all()
    if f.ndim==1:f=f[:,None];p=p[:,None]
    windows=[{**row,'feature_mse':f[i].tolist(),'proprio_mse':p[i].tolist()} for i,row in enumerate(rows)]
    trajectories=[]
    for ep in dict.fromkeys(r['episode'] for r in rows):
        ids=[i for i,r in enumerate(rows) if r['episode']==ep]
        trajectories.append({'episode':ep,'split':rows[ids[0]]['split'],
                             'feature_mse':f[ids].mean(0).tolist(),'proprio_mse':p[ids].mean(0).tolist()})
    return {'per_window':windows,'per_trajectory':trajectories,
            'feature_mse':f.mean(0).tolist(),'proprio_mse':p.mean(0).tolist()}


@torch.no_grad()
def predict(model, inputs, h0=False, batch=3):
    pieces=[]
    for start in range(0,len(inputs['actions']),batch):
        x=subset(inputs,slice(start,start+batch))
        if h0:
            z=model.decode(model.initial_state(x['initial_features'],x['initial_proprio']))
            z={k:z[k] for k in ('features','proprio')}
        else:z=model.rollout(**x)
        assert all(torch.isfinite(v).all() for v in z.values())
        pieces.append(cpu(z))
    return {k:torch.cat([p[k] for p in pieces]) for k in pieces[0]}

