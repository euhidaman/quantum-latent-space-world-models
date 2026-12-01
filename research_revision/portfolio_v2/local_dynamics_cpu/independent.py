"""NumPy FP64 replay, separately constructed dense complex Pauli operators."""
import numpy as np
from scipy.special import expit

def operators():
    p={'X':np.array([[0,1],[1,0]],complex),'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1,-1]).astype(complex),'I':np.eye(2)}
    labels=[]
    for i in range(4):
        for k in 'XYZ':labels.append('I'*i+k+'I'*(3-i))
    obs=labels.copy()
    for i in range(3):
        for k in 'XYZ':
            for j in 'XYZ':obs.append('I'*i+k+j+'I'*(2-i))
    labels+=['I'*i+'ZZ'+'I'*(2-i) for i in range(3)]
    def make(label):
        mat=np.array([[1.]])
        for char in label:mat=np.kron(mat,p[char])
        return mat
    return np.stack([make(v) for v in labels]),np.stack([make(v) for v in obs])
GATES,OBS=operators()
def layer(x,s,prefix):return x@s[prefix+'.weight'].T+s[prefix+'.bias']
def mlp(x,s,prefix):
    x=layer(x,s,prefix+'.0');return layer(x*expit(x),s,prefix+'.2')
def read(z,s):
    psi=z[:,:16]+1j*z[:,16:];den=(abs(psi)**2).sum(-1,keepdims=True)
    assert np.all(den>1e-12)
    f=np.einsum('bi,oij,bj->bo',psi.conj(),OBS,psi).real/den
    return mlp(f,s,'decoder')
def step(z,a,s,arm):
    if arm.startswith('Q'):
        psi=z[:,:16]+1j*z[:,16:];theta=.2*np.tanh(a@s['coeff'][:,:4].T+s['coeff'][:,4])
        for i in range(len(s['coeff'])):psi=np.cos(theta[:,i,None])*psi-1j*np.sin(theta[:,i,None])*(psi@GATES[i].T)
        return np.concatenate([psi.real,psi.imag],-1)
    if arm=='O-full':
        v=.2*np.tanh(a@s['coeff'][:,:4].T+s['coeff'][:,4]);mat=np.zeros((len(z),32,32));i,j=np.triu_indices(32,1);mat[:,i,j]=v;mat-=mat.transpose(0,2,1).copy()
        return np.linalg.solve(np.eye(32)-mat/2,((np.eye(32)+mat/2)@z[...,None]))[...,0]
    ix=a@s['gru.weight_ih'].T+s['gru.bias_ih']
    hz=z@s['gru.weight_hh'].T+s['gru.bias_hh'];ir,iz,inn=np.split(ix,3,-1);hr,hzz,hn=np.split(hz,3,-1)
    r=expit(ir+hr);g=expit(iz+hzz);n=np.tanh(inn+r*hn)
    return (1-g)*n+g*z

def predict(state,arm,x,a):
    s={k:np.asarray(v,dtype=np.float64) for k,v in state.items() if k not in ['gindex','gsign','observable','upper']}
    z=mlp(x,s,'encoder');den=(z*z).sum(-1,keepdims=True);assert np.all(den>1e-12);z=z/np.sqrt(den);out=[read(z,s)]
    for t in range(a.shape[1]):z=step(z,a[:,t],s,arm);out.append(read(z,s))
    result=np.stack(out,1);assert np.isfinite(result).all();return result

def reference(x,a):
    """DOP853 per constant action interval; independent RHS expression."""
    from scipy.integrate import solve_ivp
    y=[x.copy()]
    for action in a:
        def rhs(t,state):
            q=state[:4];lap=np.array([q[0]-q[1],2*q[1]-q[0]-q[2],2*q[2]-q[1]-q[3],q[3]-q[2]])
            return np.r_[state[4:],-np.array([.64,1,1.44,1.96])*q-.1*q**3-.6*lap+action]
        sol=solve_ivp(rhs,(0,.1),x,method='DOP853',rtol=1e-12,atol=1e-14);assert sol.success;x=sol.y[:,-1];y.append(x.copy())
    return np.array(y)
