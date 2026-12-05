"""Use an actual boundary resolvent to select parent atoms, at each height."""
import sys
import numpy as np
from scipy import linalg
import patch
D=patch.D
original=patch.features
def features(V,n,mode):
    if not isinstance(mode,float):return original(V,n,mode)
    _,h,w=V.shape
    adj=patch.hopping(w,h)
    idx=(h//2)*w+w-1 if w==h else (h-1)*w+w//2
    src=np.eye(h*w)[idx]
    feats=[]
    for field in V:
        K=adj.astype(complex)
        K.flat[::h*w+1]=field.ravel()-1j*mode
        g=linalg.solve(K,src,assume_a='sym',check_finite=False)
        # One genuine marked boundary column. Diagonal Cayley scalar then
        # edge amplitudes around the perimeter in deterministic cyclic order.
        c=(1+1j*g[idx])/(1-1j*g[idx])
        boundary=[j for j in range(w*h) if j!=idx and
            (j%w in (0,w-1) or j//w in (0,h-1))]
        row=[1.,c.real,c.imag]
        for j in sorted(boundary,key=lambda j:(abs(j%w-idx%w)+abs(j//w-idx//w),j))[:2]:
            row.extend([mode*g[j].real,mode*g[j].imag])
        for k in range(2,n+1):row.extend([(c**k).real,(c**k).imag])
        feats.append(row[:n])
    return np.array(feats)
patch.features=features

def evaluate(V,b,ids):
    w=len(V)
    H=patch.hopping(w,w)
    H.flat[::w*w+1]=V.ravel()
    e,u=linalg.eigh(H,driver='evd',check_finite=False)
    y,x=np.indices(V.shape)
    keep=np.maximum(abs(x-w//2),abs(y-w//2))<=1
    o=(w//2)*w+w//2
    z=u[o]; marks=u[keep.ravel()]*z
    M=int(np.ceil(64/b))
    E=-16+(ids+.5)*(32/M)
    resol=1/(e[:,None]-E-1j*b)
    integ=(z*z)@resol.imag-b*np.sum(abs(marks@resol)**2,axis=0)
    return 32/np.pi*integ.mean()

def run(n,b):
    V,w,rec=patch.tree(n,float(b))
    m=int(np.ceil(64/b)); ids=np.arange(m)
    result=w@np.array([evaluate(v,b,ids) for v in V])
    pilot=sum(k[0] for k in rec)
    full,rem=divmod(len(V)*m+pilot,m)
    rng=np.random.default_rng(47909+n+round(100*b))
    values=[evaluate(2.309*rng.normal(size=(16,16)),b,ids) for _ in range(full)]
    # Exactly exhaust the query budget. Random cyclic shift of evenly spread subset.
    if rem:
        pick=(np.floor(np.arange(rem)*m/rem).astype(int)+rng.integers(m))%m
        last=evaluate(2.309*rng.normal(size=(16,16)),b,pick)
    else:last=0.
    plain=(sum(values)+(rem/m)*last)/(full+rem/m)
    print(n,b,len(V),pilot,full,rem,result,plain,np.std(values,ddof=1)/np.sqrt(full),max(z[-1] for z in rec),flush=True)
if __name__=='__main__':
    for n in (4,8,16):
        for b in patch.heights: run(n,b)
