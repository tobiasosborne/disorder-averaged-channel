"""One process per rate. Open patches, directional Weyl disc, verified sparse solves."""
import argparse, csv, sys, time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

# Store each dyadic IEEE potential as the exact input of the numerical test.
def layer(L):
    if L==0: return [(0,0)]
    return [(x,y) for x in range(-L,L+1) for y in sorted(set([L-abs(x),abs(x)-L]))]
def build(points, field):
    n=len(points)
    idx={p:i for i,p in enumerate(points)}
    outer={}
    ii=[]; jj=[]; oi=[]; oj=[]
    for j,(x,y) in enumerate(points):
        for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
            if p in idx:
                ii.append(idx[p]); jj.append(j)
            else:
                oi.append(outer.setdefault(p,len(outer))); oj.append(j)
    V=np.array([field[p] for p in points])
    H=sparse.diags(V)-sparse.csr_matrix((np.ones(len(ii)),(ii,jj)),shape=(n,n))
    C=sparse.csr_matrix((np.ones(len(oi)),(oi,oj)),shape=(len(outer),n))
    mask=np.array([max(abs(x),abs(y))>10 for x,y in points])
    return H.tocsc(),C,mask,idx[(0,0)],max(abs(V))
def evaluate(points,field,b,plain=False,fine=False):
    H,C,Q,origin,vm=build(points,field)
    a=4.
    N=len(points)
    size=vm+6+a+b
    D=((a+b)*sparse.eye(N,format="csc")+1j*H)
    lu=splu(D,permc_spec="MMD_AT_PLUS_A")
    D=D.tocsr()
    h=np.zeros(N,dtype=complex); h[origin]=1.
    p2=r2=defect=0.
    k=0
    while k<100000:
        w=lu.solve(h)
        # Sparse row residual, complex arithmetic in double with <=5 entries per row.
        wn=np.linalg.norm(w); hn=np.linalg.norm(h)
        res=1.00000001*np.linalg.norm(h-D@w)+2e-14*(hn+size*wn)+1e-140
        defect+=(2*a+np.sqrt(4*a*b))*res/(a+b)+3e-15*(hn+2*a*wn)
        ww=w[Q]
        p2+=ww.real@ww.real+ww.imag@ww.imag
        if not plain:
            c=C@w
            r2+=c.real@c.real+c.imag@c.imag
            # Rounding in applying the cut, in the unscaled source-coefficient sequence.
            defect+=1e-14*np.sqrt(4*a*b)*wn
        h=h-2*a*w
        k+=1
        if k%16: continue
        if max(N,k)>1000000: raise ValueError("arithmetic budget")
        tail=np.linalg.norm(h)*1.00000001+defect+1e-135
        if (fine and np.linalg.norm(h)<1e-11) or (not fine and tail < (2e-6 if plain else min(2e-6, b*1e-5))): break
    else: raise RuntimeError("iteration limit")
    scale=np.sqrt(4*a*b)
    err=1.00000001*defect+1e-130
    pn=scale*np.sqrt(p2)
    pnlo=max(0.,pn*(1-1e-8)-err)
    pnhi=np.hypot(pn*(1+1e-8)+err,tail)*(1+1e-12)+1e-130
    if plain:
        return pn**2, max(0,pnlo**2-1e-12), min(1,pnhi**2+1e-12),k
    rn=scale*np.sqrt(r2)
    dlo=max(0.,(rn*(1-1e-8)-4*err)/(2*b)-1e-12)
    dhi=np.hypot(rn*(1+1e-8)+4*err,4*tail)/(2*b)*(1+1e-12)+1e-12
    allout=max(abs(x)+abs(y) for x,y in points)>=20
    # For a diamond with L>=20 all residual sites are outside the detector square.
    low=max(0.,np.hypot(pnlo,dlo if allout else 0)-dhi)**2
    high=(np.hypot(pnhi,dhi)+dhi)**2
    return pn**2, max(0,low-1e-12), min(1,high+1e-12),k

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("rate",type=float)
    parser.add_argument("count",type=int)
    parser.add_argument("--square",type=int,default=0)
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--stride",type=int,default=4)
    args=parser.parse_args()
    rate=args.rate
    out=csv.writer(sys.stdout);out.writerow("seed rate shape L sites terms open low high seconds".split())
    for trial in range(args.start,args.start+args.count):
        seed=510000+trial; rng=np.random.default_rng(seed)
        field={}; points=[]
        for L in range(0,(2*args.square if args.square else 280)+1):
            fresh=layer(L)
            field.update(zip(fresh,2.309*rng.standard_normal(len(fresh))))
            points.extend(fresh)
            if args.square:
                if L!=2*args.square:continue
                points=[p for p in points if max(map(abs,p))<=args.square]
            elif L<10 or (L-10)%args.stride:continue
            then=time.perf_counter()
            p,low,high,k=evaluate(points,field,rate/2,bool(args.square))
            out.writerow([seed,rate,"square" if args.square else "diamond",args.square or L,len(points),k,p,low,high,time.perf_counter()-then])
            sys.stdout.flush()
            if high-low<=.001:break
        else: raise RuntimeError("radius cap")
