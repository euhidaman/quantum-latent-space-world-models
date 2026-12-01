"""Small CPU interface checks inside allocated job; no optimizer updates."""
import torch
from latent_core import LatentCore,sanitize
from train_core import errors

def main():
    torch.set_num_threads(2)
    rows=[{'initial_features':torch.ones(256,384)*i,'initial_proprio':torch.tensor([i,0.]),'actions':torch.arange(30.).reshape(3,10),'target_features':torch.full((3,256,384),float('nan')),'host_predictions':torch.full((3,256,384),float('nan'))} for i in (1,2)]
    x=sanitize(rows);assert set(x)=={'initial_features','initial_proprio','actions'}
    reverse=x['actions'].reshape(2,15,2).flip(1).reshape(2,3,10)
    assert reverse[0,0,0]==28 and reverse[0,0,1]==29 and reverse[0,-1,-1]==1
    mean=torch.tensor([-.005564616061747074,.013197818771004677]);std=torch.tensor([.752332866191864,.7466897964477539]);zero=(-mean/std).repeat(2,15,1).reshape(2,3,10)
    torch.testing.assert_close(zero.reshape(2,15,2)*std+mean,torch.zeros(2,15,2),atol=1e-8,rtol=0)
    outs=[]
    for arm in ('purified','orthogonal'):
        torch.manual_seed(17);m=LatentCore(arm)
        with torch.no_grad():out=m.rollout(**x);dec=m.decode(m.initial_state(x['initial_features'],x['initial_proprio']))
        for k in out:torch.testing.assert_close(out[k],dec[k][:,None].expand_as(out[k]),atol=1e-6,rtol=0)
        outs.append(out)
    for k in outs[0]:torch.testing.assert_close(outs[0][k],outs[1][k],atol=1e-6,rtol=0)
    target={'features':torch.zeros(2,3,256,384),'proprio':torch.zeros(2,3,2)};pred={'features':torch.ones_like(target['features'])*2,'proprio':torch.ones_like(target['proprio'])*3}
    met=errors(pred,target,[{'episode':7,'start':0,'split':'train'},{'episode':7,'start':15,'split':'train'}]);assert met['per_trajectory'][0]['feature_mse']==4 and met['per_trajectory'][0]['proprio_mse']==9
    print('interface checks passed',flush=True)
if __name__=='__main__':main()
