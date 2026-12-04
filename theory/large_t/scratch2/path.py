"""Small connected animals by Gaussian quadrature, straight minimal animals by
randomized Sobol quadrature of the projective-eigenvector integral."""
import numpy as np
from scipy.special import erfcx,logsumexp
from scipy.stats import qmc
from numpy.polynomial.legendre import leggauss
import sys
sigmas=np.array([21.,12.,6.,4.,2.309])

def trimers(n):
    x,w=leggauss(n)
    v=10*x
    w=w*10*np.exp(-v**2/2)/np.sqrt(2*np.pi)
    a,contrast=np.meshgrid(v,v,indexing='ij')
    a=a.ravel()
    contrast=contrast.ravel()
    weight=np.outer(w,w).ravel()
    for sigma in sigmas:
        totals=np.zeros(2)
        for j in range(0,len(a),4000):
            k=slice(j,j+4000)
            h=np.zeros((len(a[k]),3,3))
            h[:,0,0]=sigma*(a[k]/np.sqrt(2)+contrast[k]/np.sqrt(6))
            h[:,1,1]=-sigma*2*contrast[k]/np.sqrt(6)
            h[:,2,2]=sigma*(-a[k]/np.sqrt(2)+contrast[k]/np.sqrt(6))
            h[:,0,1]=h[:,1,0]=h[:,1,2]=h[:,2,1]=-1
            u=np.linalg.eigh(h)[1]**2
            totals+=np.einsum('a,aj,akj->k',weight[k],u[:,0,:],u[:,1:,:])
        b,c=totals
        f=np.sqrt(np.pi)/(2*sigma)*erfcx(1/sigma)
        # 6 trimers rooted in the middle, 12 at an endpoint.
        print("animals",n,sigma,"bond",f,"trimer",b,c,"sum",1-4*f+24*(f-b)-12*c,f+6*(b-f),flush=True)

def paths(d,p,nrep):
    # Independent random signs and y_i = log|r_i|. Logistic proposal keeps tails.
    for sigma in sigmas:
        scale=(np.log(sigma)+1.2)/2.3
        vals=[]
        for rep in range(nrep):
            eng=qmc.Sobol(2*d,scramble=True,seed=1922+rep)
            chunks=[]
            for _ in range(2**max(0,p-14)):
                v=eng.random(2**min(p,14))
                z=np.clip(v[:,:d],1e-14,1-1e-14)
                y=scale*(np.log(z)-np.log1p(-z))
                signs=np.where(v[:,d:]>.5,1,-1)
                r=signs*np.exp(y)
                q=np.column_stack([r[:,0],1/r[:,:-1]+r[:,1:],1/r[:,-1]])
                sq=((q-q.mean(axis=1,keepdims=True))**2).sum(axis=1)
                S=np.column_stack([np.zeros(len(y)),y.cumsum(axis=1)])
                lw=(d*np.log(2/(sigma*np.sqrt(2*np.pi)))-.5*np.log(d+1)
                    -sq/(2*sigma**2)+S[:,-1]-logsumexp(2*S,axis=1)
                    +np.log(scale/(z*(1-z))).sum(axis=1))
                chunks.append(np.exp(lw).mean())
            vals.append(4*np.mean(chunks))
        print("straight",d,p,nrep,sigma,np.mean(vals),np.std(vals,ddof=1)/np.sqrt(nrep),"replicates",*vals,flush=True)
if sys.argv[1]=='animals':
    for n in [192,384,768]:trimers(n)
else:
    paths(*map(int,sys.argv[1:]))
