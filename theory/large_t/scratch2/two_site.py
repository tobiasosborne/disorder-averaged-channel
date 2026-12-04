"""Two-site spectral average for the whole exterior in a Dirichlet square.
Sample a symmetry representative of the target; tilt the internal sites of
a random shortest path. Balance the mixture over every shortest path by DP."""
import sys,time
from functools import lru_cache
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu
L,R,N,seed=map(int,sys.argv[1:5])
sigma=float(sys.argv[5])
coarse=int(sys.argv[6]) if len(sys.argv)>6 else 0
rng=np.random.default_rng(seed)
h=1/sigma
k=2*L+1
n=k*k
o=n//2
c0=1/np.sqrt(2*np.pi)
rho=lambda z:c0*np.exp(-z*z/2)
def proposal(m):
    p=.65**np.arange(m)
    return .92*p/p.sum()+.08/m
pr=proposal(L-R)
pt=[proposal(r+1) for r in range(L+1)]
@lru_cache(maxsize=80)
def system(l,r,t):
    side=2*l+1
    nn=side**2
    center=nn//2
    hops=np.full(nn-1,-h)
    hops[side-1::side]=0
    M=diags([np.ones(nn),hops,hops,np.full(nn-side,-h),np.full(nn-side,-h)],[0,-1,1,-side,side],format='csc')
    keep=np.setdiff1d(np.arange(nn),[center,center+r*side+t],assume_unique=True)
    rhs=np.zeros((nn,2))
    for j,(i0,j0) in enumerate([(0,0),(r,t)]):
        for i,jj in [(i0-1,j0),(i0+1,j0),(i0,j0-1),(i0,j0+1)]:
            if abs(i)<=l and abs(jj)<=l:rhs[(i+l)*side+jj+l,j]=h
    return keep,M[keep,:][:,keep].tocsc(),rhs[keep,:]
def integral(l,r,t,v,E,angle):
    keep,mat,rhs=system(l,r,t)
    mat.setdiag(v[keep]-E)
    u=splu(mat,permc_spec='COLAMD',diag_pivot_thresh=.05).solve(rhs)
    eff=rhs.T@u
    g=eff[0,1]+(h if r+t==1 else 0.)
    gram=u.T@u+np.eye(2)
    B,C=gram[0,1],gram[1,1]
    det=C*(1+(B/C)**2+np.sum((u[:,0]-(B/C)*u[:,1])**2))
    rat=(-B+np.sqrt(det)*angle)/C
    dens=np.mean(rho(E+eff[0,0]+g*rat)*rho(E+eff[1,1]+g/rat))
    return abs(g)*np.pi/np.sqrt(det)*dens
tot=tot2=peak=0
start=time.monotonic()
for zcount in range(1,N+1):
    r=R+1+rng.choice(L-R,p=pr)
    t=rng.choice(r+1,p=pt[r])
    E=rng.normal(scale=.9)
    v=rng.normal(size=n)
    if rng.random()<.9:
        steps=rng.permutation([k]*r+[1]*t)
        path=o+steps.cumsum()[:-1]
        a=rng.random(len(path))
        lo=a<.15
        mid=(a>=.15)&(a<.80)
        v[path[lo]]=E+rng.uniform(-h,h,lo.sum())
        v[path[mid]]=E+rng.choice([-1,1],mid.sum())*h**rng.uniform(0,1,mid.sum())
    coords=o+k*np.arange(r+1)[:,None]+np.arange(t+1)[None,:]
    field=v[coords]
    dv=abs(field-E)
    importance=.20+(.15*(dv<h)/(2*h)+.65*((dv>=h)&(dv<=1))/(2*np.maximum(dv,h)*np.log(1/h)))/rho(field)
    importance[0,0]=importance[-1,-1]=1.
    # Average product on a uniform monotone path from (0,0) to (r,t).
    for i in range(r+1):
        for j in range(t+1):
            if i+j:
                importance[i,j]*=((i*importance[i-1,j] if i else 0)+(j*importance[i,j-1] if j else 0))/(i+j)
    likelihood=1/(.10+.90*importance[-1,-1])
    angle=np.tan(np.pi*((np.arange(12)+rng.random())/12-.5))
    val=integral(L,r,t,v,E,angle)
    if coarse and r<=coarse:
        pad=L-coarse
        vc=v.reshape(k,k)[pad:-pad,pad:-pad].ravel()
        val-=integral(coarse,r,t,vc,E,angle)
    val*=likelihood/(rho(E/.9)/.9)
    val*= (4 if t in (0,r) else 8)/(pr[r-R-1]*pt[r][t])
    tot+=val
    tot2+=val*val
    peak=max(peak,val)
    if zcount in [512,2048,8192,32768,65536] or zcount==N:
        print(sigma,L,R,zcount,tot/zcount,np.sqrt(max(0,(tot2/zcount-(tot/zcount)**2)/(zcount-1))),peak,time.monotonic()-start,flush=True)
