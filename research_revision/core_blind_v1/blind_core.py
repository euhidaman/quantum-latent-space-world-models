"""Only experimental change: remove action content inside the rollout boundary."""
import torch
from latent_core import LatentCore as RecordedCore
ACTION_MEAN=(-.005564616061747074,.013197818771004677)
ACTION_STD=(.752332866191864,.7466897964477539)
def blind_actions(actions):
    if actions.ndim!=3 or actions.shape[2]!=10 or not torch.isfinite(actions).all():raise ValueError('action shape/finiteness')
    constant=-actions.new_tensor(ACTION_MEAN)/actions.new_tensor(ACTION_STD)
    return constant.repeat(actions.shape[0],actions.shape[1],5)
class LatentCore(RecordedCore):
    def rollout(self,initial_features,initial_proprio,actions):
        return super().rollout(initial_features,initial_proprio,blind_actions(actions))
