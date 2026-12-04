"""Directed Euler counts, face weights and the first two population coefficients."""
from collections import Counter
from math import factorial,prod,pi
import numpy as np
from scipy.stats import qmc,norm
from scipy.linalg import det
L=11
o=(5,5);target=(6,6)
def paths(n,p):
    x,y=p[-1]
    if abs(x-target[0])+abs(y-target[1])>n:
        return
    if n==0:
        yield p
        return
    for v in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
        if all(0<=a<L for a in v):
            yield from paths(n-1,p+[v])
def cls(p):
    return tuple(sorted(Counter(zip(p,p[1:])).items()))
for m in [2,4,6,8]:
    c=Counter(cls(p) for p in paths(m,[o]))
    err=0
    for k,num in c.items():
        vs=sorted({v for (u,v),a in k}|{o}); ids={v:i for i,v in enumerate(vs)}
        A=np.zeros((len(vs),)*2,dtype=int)
        for (u,v),a in k:A[ids[u],ids[v]]=a
        deg=A.sum(axis=1); lap=np.diag(deg)-A
        mask=np.arange(len(vs))!=ids[target]
        trees=round(det(lap[np.ix_(mask,mask)]))
        pred=trees*prod(factorial(int(d)-1+int(v==target)) for d,v in zip(deg,vs))//prod(factorial(a) for _,a in k)
        err=max(err,abs(pred-num))
    print('hops trails classes max multiplicity discrepancy',m,sum(c.values()),len(c),err)

def kernel_integral(m,n,b):
    # Direct normalized residence times for all literal walk pairs.
    z=-np.log(qmc.Sobol(m+n+2,scramble=True,seed=711+m).random_base2(15))
    a,c=np.split(z,[m+1],axis=1)
    a/=a.sum(axis=1)[:,None];c/=c.sum(axis=1)[:,None]
    total=0.
    for p in paths(m,[o]):
        for q in paths(n,[o]):
            v2=sum((a[:,[u==v for u in p]].sum(axis=1)-c[:,[u==v for u in q]].sum(axis=1))**2 for v in set(p+q))
            total+=np.exp(-b*v2/2).mean()
    return total/(factorial(m)*factorial(n))
b=9
print('b=9 J^4 and J^6 coefficients from times',kernel_integral(2,2,b),-2*kernel_integral(4,2,b))
# Independent averaged block triangular exponential computes amplitudes through J^4.
rng=np.random.default_rng(42)
# Batching independent columns as matrix-free Taylor propagation at unit time.
N=16384
vals=[]
for batch in range(N//64):
    v=3*rng.normal(size=(1,L,L,64))
    start=np.zeros((5,L,L,64),complex);start[0,o[0],o[1]]=1
    cur=start.copy();out=start.copy()
    # Four short steps bound the Taylor arguments for the sampled fields.
    for _ in range(4):
        cur=out.copy()
        for order in range(1,21):
            z=-1j*v*cur
            z[1:,1:]+=1j*cur[:-1,:-1]
            z[1:,:-1]+=1j*cur[:-1,1:]
            z[1:,:,1:]+=1j*cur[:-1,:,:-1]
            z[1:,:,:-1]+=1j*cur[:-1,:,1:]
            cur=z/(4*order);out+=cur
    q=out[:,target[0],target[1]]
    vals.extend(zip(abs(q[2])**2,2*(q[4]*q[2].conj()).real))
v=np.array(vals)
print('direct Gaussian Taylor blocks N mean se',N,v.mean(axis=0),v.std(axis=0,ddof=1)/np.sqrt(N))
# Cone comparison for paths visiting different intermediate corners.
z=norm.ppf(qmc.Sobol(4,scramble=True,seed=936).random_base2(19))
z-=z.mean(axis=1)[:,None]
S=np.maximum(z,0).sum(axis=1);mask=(z[:,1]>0)&(z[:,2]<0)
print('face probability numerical analytic',mask.mean(),.25+np.arcsin(1/3)/(2*pi))
for b in [3,20,144,1e3]:
    true=np.maximum(1-S/np.sqrt(b),0)
    ext=1-S/np.sqrt(b)
    print('face b normalized integral, extended, missed outside layer',b,true[mask].sum()/len(z),ext[mask].sum()/len(z),((true-ext)*mask).mean())
