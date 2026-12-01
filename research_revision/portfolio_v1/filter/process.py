import torch
from models import DT

def law(positions=8):
 n=positions*2;t=torch.zeros(3,4,n,n,dtype=DT)
 for a in range(3):
  for x in range(positions):
   for v in range(2):
    i=2*x+v
    for vv,weight in ((v,.9),(1-v,.1)):
     xx=(x+(2*vv-1)+(a-1))%positions;j=2*xx+vv
     for y in range(4):t[a,y,j,i]+=weight*(.95*(y==xx%4)+.05/4)
 return t

def oracle(actions,outcomes,visible,positions=8):
 t=law(positions);b=torch.full((len(actions),positions*2),1/(positions*2),dtype=DT);ps=[]
 for k in range(actions.shape[1]):
  post=torch.einsum('byji,bi->byj',t[actions[:,k]],b);p=post.sum(-1);ps.append(p)
  ix=torch.arange(len(actions));chosen=post[ix,outcomes[:,k]]/p[ix,outcomes[:,k],None]
  b=torch.where(visible[:,k,None],chosen,post.sum(1))
 return torch.stack(ps,1)

def generate(n,seed):
 g=torch.Generator().manual_seed(seed);x=torch.randint(8,(n,),generator=g);v=torch.randint(2,(n,),generator=g);actions=torch.randint(3,(n,24),generator=g);ys=[];hidden=[]
 for k in range(24):
  v=torch.where(torch.rand(n,generator=g)<.1,1-v,v);x=(x+2*v-1+actions[:,k]-1)%8
  y=x%4;noise=torch.rand(n,generator=g)<.05;y=torch.where(noise,torch.randint(4,(n,),generator=g),y);ys.append(y);hidden.append(2*x+v)
 y=torch.stack(ys,1);mask=torch.ones_like(y,dtype=torch.bool);mask[:,8:16]=False
 return {'actions':actions,'outcomes':y,'visible':mask,'hidden_audit_only':torch.stack(hidden,1),'oracle':oracle(actions,y,mask),'generator_seed':seed}
