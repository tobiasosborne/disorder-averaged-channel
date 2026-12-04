"""First two signed cone coefficients for a diagonal displacement in an 11x11 patch."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import factorial, comb, pi, prod
import numpy as np
from scipy.integrate import quad
from scipy.special import wofz
from scipy.stats import norm,qmc

def walks(n,word):
    i,j=word[-1]
    if abs(i-6)+abs(j-6)>n:
        return
    if n==0:
        yield Counter(word)
    else:
        for x,y in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]:
            if 0<=x<11 and 0<=y<11:
                yield from walks(n-1,word+[(x,y)])

@lru_cache(None)
def gaussian_moment(signature):
    def integrand(k):
        zero=np.sqrt(pi/2)*wofz(k/np.sqrt(2))
        moments=[zero,1+1j*k*zero]
        for j in range(2,1+max(n for sign,n in signature)):
            moments.append((j-1)*moments[-2]+1j*k*moments[-1])
        return np.real(prod(moments[n] if sign>0 else moments[n].conjugate() for sign,n in signature))/pi
    return quad(integrand,0,np.inf,epsabs=3e-10,limit=150)[0]

def polynomial(counts,signs):
    k=len(counts)
    common=[i for i,(v,w) in enumerate(counts) if v and w]
    den=prod(factorial(n-1) for pair in counts for n in pair if n)
    # Choose powers contributed by the positive or negative part of u.
    ranges=[]
    for (v,w),sgn in zip(counts,signs):
        active=(v if sgn>0 else w)-1
        ranges.append(range(active+1) if v*w else [active])
    out=Counter()
    for powers in product(*ranges):
        shared_deg=[sum(counts[i])-2-powers[i] for i in common]
        p=len(common)-1+sum(shared_deg)
        coeff=prod(factorial(q) for q in shared_deg)/(den*factorial(p))
        coeff*=prod(comb((counts[i][0] if signs[i]>0 else counts[i][1])-1,powers[i]) for i in common)
        row={powers:coeff}
        for _ in range(p):
            new=defaultdict(float,row)
            for exp,val in row.items():
                for j,sgn in enumerate(signs):
                    if sgn>0:
                        v=list(exp);v[j]+=1
                        new[tuple(v)]-=val
            row=new
        out.update(row)
    return out

def one(counts,bs):
    k=len(counts)
    normals=norm.ppf(qmc.Sobol(k,scramble=True,seed=795+k).random_base2(16))
    normals-=normals.mean(axis=1)[:,None]
    S=np.maximum(normals,0).sum(axis=1)
    ext=np.zeros(len(bs));physical=np.zeros(len(bs))
    for signs in product([-1,1],repeat=k):
        if abs(sum(signs))==k or any((not v and s>0) or (not w and s<0) for (v,w),s in zip(counts,signs)):
            continue
        select=np.all(normals*np.array(signs)>0,axis=1)
        z=abs(normals[select])
        for powers,val in polynomial(counts,signs).items():
            sig=tuple(sorted(zip(signs,powers)))
            d=k-1+sum(powers)
            ext+=val*gaussian_moment(sig)*bs**(-d/2)
            mon=np.prod(z**np.array(powers),axis=1)
            for j,b in enumerate(bs):
                physical[j]+=val*mon[S[select]<np.sqrt(b)].sum()/len(normals)*(2*pi)**((k-1)/2)/np.sqrt(k)*b**(-d/2)
    return ext,physical

if __name__=='__main__':
    bs=np.array([9.,144.,441.])
    for m in [2,4]:
        classes=Counter()
        for p,q in product(walks(m,[(5,5)]),walks(2,[(5,5)])):
            classes[tuple(sorted((p[v],q[v]) for v in set(p)|set(q)))]+=1
        ext=np.zeros(len(bs));physical=np.zeros(len(bs))
        for counts,num in classes.items():
            a,b=one(counts,bs)
            ext+=num*a;physical+=num*b
        sign=1 if m==2 else -2
        print('degree,b,deterministic cone,clipped tangent cubature')
        for b,a,c in zip(bs,sign*ext,sign*physical):print(m+2,b,a,c)
