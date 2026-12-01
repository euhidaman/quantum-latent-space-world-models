"""Prospective D2 reductions, per independent trajectory and paired seed."""
import numpy as np
import data

def summary(p,oracle,observed):
    y=(observed+1)/2
    arrays=dict(kl=data.kl(oracle,p),bce=-(y*np.log(p)+(1-y)*np.log1p(-p)),brier=(p-y)**2,probability_mse=(p-oracle)**2)
    return {k:dict(mean=float(v.mean()),per_horizon=v.mean(0).tolist(),per_trajectory=v.mean(1).tolist()) for k,v in arrays.items()}
def bootstrap(contrasts):
    # contrasts shape seeds,trajectories; resampling unit is trajectory.
    v=np.asarray(contrasts).mean(0);rng=np.random.default_rng(93901);means=[]
    for _ in range(100):means.extend(v[rng.integers(0,len(v),size=(100,len(v)))].mean(1))
    return dict(mean=float(v.mean()),conditional_trajectory_ci95=np.quantile(means,[.025,.975]).tolist(),independent_units=len(v),training_seeds=len(contrasts),resamples=10000)
def decisions(primary,secondary,cal,persistence_markov,cost):
    selected=min(['c_multiscale','c_gru'],key=lambda a:(np.mean(cal[a]),a))
    q=np.array(primary['q_tree']);chain=np.array(primary['q_chain']);c=np.array(primary[selected])
    gate=dict(tree_vs_chain_all_seeds=bool(np.all(q<=.9*chain)),tree_vs_classical=bool(q.mean()<=.9*c.mean()),tree_vs_current_only=bool(q.mean()<=.8*persistence_markov))
    for condition in ['long','gap']:gate[condition]=bool(np.mean(secondary['q_tree'][condition])<=1.1*np.mean(secondary[selected][condition]))
    qc,cc=cost['q_tree'],cost[selected]
    for label in ['training_seconds','latency_seconds','peak_rss_kib','peak_cuda_allocated_bytes']:gate['cost_'+label]=bool(qc[label]<=2*cc[label])
    return dict(selected_classical=selected,criteria=gate,advance=all(gate.values()))
