"""Infinite-relative-lattice renewal resolvent, Eq. (29) covariance insertion, Laplace inversion."""
import ctypes as ct
from pathlib import Path
import math,sys,time
import numpy as np
from scipy.special import elliprf,bdtrc,ive
from scipy.stats import binom
ptr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib=ct.CDLL(str(Path('pair.so').resolve()))
lib.pair_block.argtypes=[ct.c_double]*4+[ct.c_int]*3+[ptr,ct.c_double,ptr]
lib.pair_block.restype=None
RADII=(0,3,10)
def weights(n):
    q=np.arange(n//2+1)*2*np.pi/n
    mult=np.full(len(q),2.);mult[0]=1;mult[-1]=1
    D=np.array([1+2*sum((np.cos(j*q) for j in range(1,r+1)),start=np.zeros_like(q)) for r in RADII])
    i,j=np.triu_indices(len(q))
    w=(D[:,i]*D[:,j]*(1+(i!=j).astype(int))*mult[i]*mult[j])/n**2
    return q[i],q[j],w
def bromwich(alpha,N,M):
    k=np.arange(N+M+1)
    w=(-1.)**k*binom.sf(k-N-1,M,.5)*np.exp(alpha)
    w[0]*=.5
    return k*np.pi,w
def solve(W,t,n,refine=False,with_pair=False,nk=4,np_=12):
    b=(W*t)**2/12
    x,y,proj=weights(n)
    alpha=11. if refine else 10.
    freq,iw=bromwich(alpha,48 if refine else 36,32 if refine else 26)
    a=4*t*np.sin(x/2);c=4*t*np.sin(y/2)
    moments=[]
    for j in range(1,9):
        moments.append(sum(math.comb(2*j,2*l)*math.comb(2*l,l)*math.comb(2*(j-l),j-l)*a**(2*l)*c**(2*(j-l))/4**j for l in range(j+1)))
    p0=np.zeros_like(x);p2=np.zeros_like(x)
    for f,w in zip(freq,iw):
        h=alpha+1j*f+b
        g=(2/np.pi)*elliprf(0j,h*h+(a-c)**2,h*h+(a+c)**2)
        den=1/g-b
        small=(a+c)<.1*abs(h)
        dm=sum((-1)**j*moment[small]/h**(2*j) for j,moment in enumerate(moments,1))
        z=h-b
        shift=-h*dm/(1+dm)
        deficit=1/z-1/den
        deficit[small]=shift/(z*(z+shift))
        p0+=w*deficit.real
    if with_pair:
        for i,(qx,qy) in enumerate(zip(x,y)):
            out=np.empty(len(freq))
            lib.pair_block(t,b,qx,qy,np_,nk,len(freq),freq,alpha,out)
            p2[i]=iw@out
    # Inversion of the constant mode is exactly 1; subtract it when evaluating tiny escapes.
    return proj@p0,-(proj@p2)
def heat(W,n=128):
    x,y,proj=weights(n)
    u=48/W**2*(2-np.cos(x)-np.cos(y))
    e=np.exp(-u)
    return np.array([proj@(1-e),proj@(u*e),proj@((u-u*u/2)*e)])
def main():
    mode,W=sys.argv[1:];W=int(W)
    if mode=='leading':
        for t in [.25,.5,1,2,4,8,16,32,64,128,256]:
            start=time.monotonic()
            coarse=solve(W,t,64)[0]; fine=solve(W,t,128,True)[0]
            np.savez(f'data/lead_{W}_{t:g}.npz',p=fine,delta=fine-coarse,wall=time.monotonic()-start)
    else:
        for t in [.25,.5,1,2,4,64]:
            start=time.monotonic()
            # At large b the internal resolvents vary on momentum scales O(1).
            p=12 if t<=2 or bval(W,t)>=3*t else 24
            a=solve(W,t,24,False,True,3,p)[1]
            b=solve(W,t,32,True,True,4,p)[1]
            np.savez(f'data/pair_{W}_{t:g}.npz',c=b,delta=b-a,wall=time.monotonic()-start)
def bval(W,t):return (W*t)**2/12
if __name__=='__main__':main()
