"""Reusable normalized Gaussian emission instrument; fixed pre-observation means."""
import numpy as np

def validate(means,sigma,rho=None):
    means=np.asarray(means,dtype=float)
    if means.ndim!=1 or not len(means) or not np.isfinite(means).all() or not np.isfinite(sigma) or sigma<=0:raise ValueError('finite vector means and positive scalar sigma required')
    if rho is not None and (np.asarray(rho).shape!=(len(means),len(means)) or not np.isfinite(rho).all()):raise ValueError('incompatible/nonfinite state')
    return means

def emission(z,means,sigma=1.):
    means=validate(means,sigma)
    if not np.isfinite(z):raise ValueError('finite observation required')
    return np.exp(-.5*((z-means)/sigma)**2)/(sigma*np.sqrt(2*np.pi))

def overlap(means,sigma=1.):
    means=validate(means,sigma)
    return np.exp(-(means[:,None]-means[None,:])**2/(8*sigma*sigma))

def observed(rho,z,means,sigma=1.):
    means=validate(means,sigma,rho)
    root=np.sqrt(emission(z,means,sigma));raw=root[:,None]*rho*root[None,:];likelihood=np.trace(raw).real
    if not np.isfinite(likelihood) or likelihood<=0:raise FloatingPointError('nonpositive/underflow likelihood')
    return raw/likelihood,float(likelihood)

def missing(rho,means,sigma=1.):
    means=validate(means,sigma,rho)
    return overlap(means,sigma)*rho

def rotation(theta):return np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
def action(rho,theta):
    r=rotation(theta);return r@rho@r.T

def real_state(rho):return .5*np.block([[rho.real,-rho.imag],[rho.imag,rho.real]])
def real_operator(k):return np.block([[k.real,-k.imag],[k.imag,k.real]])
