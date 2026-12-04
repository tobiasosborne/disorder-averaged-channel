"""Plaquette diagonal endpoint, independent projective integral and direct ED."""
import numpy as np
from scipy.stats import qmc
A=np.array([[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]],float)
h=.25
edges=[(0,1),(0,2),(1,3),(2,3)]
ans=[]
for rep in range(20):
    eng=qmc.Sobol(6,scramble=True,seed=82210+rep); vals=[]
    for i in range(64):
        v=eng.random(16384);t=v[:,:3]
        z=1.65*(np.log(t)-np.log1p(-t))
        u=np.column_stack([np.ones(len(z)),np.exp(z)*np.where(v[:,3:]>.5,1,-1)])
        q=u@A/u
        b=np.array([u[:,i]*u[:,j] for i,j in edges])
        tau=sum(np.prod(np.delete(b,j,axis=0),axis=0) for j in range(4))
        den=np.sum(u*u,axis=1)*np.prod(u*u,axis=1)
        w=h**3*8/((2*np.pi)**1.5*2)*np.exp(-.5*h*h*np.sum((q-q.mean(axis=1,keepdims=True))**2,axis=1))
        vals.append(np.mean(w*abs(tau)*u[:,3]**2/den*np.prod(1.65/(t*(1-t)),axis=1)))
    ans.append(np.mean(vals))
print('plaquette projective',np.mean(ans),np.std(ans,ddof=1)/np.sqrt(len(ans)))
rng=np.random.default_rng(11690); vals=[]
for i in range(256):
    m=np.repeat((-h*A)[None,:,:],2048,axis=0)
    m[:,np.arange(4),np.arange(4)]=rng.normal(size=(2048,4))
    u=np.linalg.eigh(m)[1]**2
    vals.append(np.sum(u[:,0]*u[:,3],axis=1))
x=np.concatenate(vals)
print('iid diagonal ensemble',x.mean(),x.std(ddof=1)/np.sqrt(len(x)))
