"""Directed residuals, site squares and exact rational readouts for archived inputs."""
import csv, ctypes as ct, math, sys
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
here=Path(__file__).resolve().parent
src=here.parent/'scratch54'
sys.path.insert(0,str(src))
from finite import GRID,cos
from sample import layer
verify=ct.CDLL(str(here/'verify_step.so')).verify_step
verify.argtypes=[ct.c_int]+[ct.c_void_p]*5+[ct.c_double]*2+[ct.c_void_p]*4
verify.restype=None
arch=list(csv.DictReader(open(src/'fields_final.csv')))
scale=10**22
def sint(x,up):
    n=math.isqrt(int(x*scale**2))
    return Q(n+up,scale)
def cosiv(j):
    lo,hi=cos(j)
    return Q(math.floor(lo*scale),scale),Q(math.ceil(hi*scale),scale)
costab=list(map(cosiv,range(32)))
def run(rows):
    row=rows[0]; seed=int(row['seed']); R=int(row['L']); rate=Q(row['rate']); K=int(row['terms'])
    rng=np.random.default_rng(seed)
    pts=[]; vs=[]
    for r in range(R+1):
        ps=layer(r);pts.extend(ps);vs.extend(2.309*rng.standard_normal(len(ps)))
    v=np.array(vs); n=len(v); idx={p:i for i,p in enumerate(pts)}
    ng=np.array([[idx.get((x+1,y),n),idx.get((x-1,y),n),idx.get((x,y+1),n),idx.get((x,y-1),n)] for x,y in pts],dtype=np.int32)
    ii,jj=np.where(ng<n)
    d=4+rate/2; alpha2=8*rate; af=sint(alpha2,1)
    D=sparse.diags(float(d)+1j*v)-1j*sparse.csr_matrix((np.ones(len(ii)),(ii,ng[ii,jj])),shape=(n,n))
    solve=splu(D.tocsc(),permc_spec='MMD_AT_PLUS_A').solve
    dl=np.nextafter(float(d),-np.inf);du=np.nextafter(float(d),np.inf)
    h=np.zeros(n,complex);h[0]=1
    ml=np.zeros(n);mu=ml.copy();mem=np.empty(4*n);out=np.empty(3);w=np.zeros(n+1,complex)
    e=Q(0)
    for k in range(K):
        w[:-1]=solve(h); hn=h-8*w[:-1]
        verify(n,*(x.ctypes.data for x in (ng,v,h,w,hn)),dl,du,*(x.ctypes.data for x in (mem,ml,mu,out)))
        e+=(8+af)*Q(out[0])/d+Q(out[1]);h=hn
    e+=Q(out[2])
    lo=list(map(Q,ml));hi=list(map(Q,mu));zl=sum(lo);zu=sum(hi)
    # Boundary columns have disjoint exterior targets, multiplicity 1 or 2.
    flux2=alpha2*sum(u*int(np.sum(neigh==n)) for u,neigh in zip(hi,ng))
    delta=e+2*(sint(flux2,1)+sint(Q(2),1)*e)/rate
    def wave(i,j,shift):
        l=u=Q(0)
        for (x,y),a,b in zip(pts,lo,hi):
            cl,cu=costab[(i*x+j*y+shift)%32]
            l+=min(cl*a,cl*b);u+=max(cu*a,cu*b)
        return min(l/zl,l/zu)-2*delta,max(u/zl,u/zu)+2*delta
    bounds={'ret':(lo[0]/zu-delta,hi[0]/zl+delta)}
    for i,j in GRID:
        bounds[f'{i}:{j}']=wave(i,j,0)
        # cos(theta+pi/2) is the imaginary part of exp(-i theta).
        bounds[f'Im({i}:{j})']=(Q(0),Q(0)) if i%16==0 and j%16==0 else wave(i,j,8)
    c=sum(a*a for a in lo)/zu**2;C=sum(b*b for b in hi)/zl**2
    er=sint(Q(2),1)*delta
    bounds['C']=(max(c-2*delta,max(Q(0),sint(c,0)-er)**2),min(C+2*delta,(sint(C,1)+er)**2))
    tau=min(Q(1,10),1/(1+abs(Q(v[0])-Q(v[idx[1,0]]))))
    bounds['Abel(C)']=(bounds['C'][0],1-rate*(1-rate*tau)*7*tau**3/48)
    for row in rows:
        l,u=bounds[row['observable']]; assert Q(row['low'])<=l<=u<=Q(row['high']), (row,l,u)
    fmt=lambda i:f'{i//10**8}.{i%10**8:08d}' if i>=0 else '-'+fmt(-i)
    for name,(l,u) in bounds.items():
        print(seed,rate,R,K,name,fmt(math.floor(l*10**8)),fmt(math.ceil(u*10**8)),sep=',')
    sys.stdout.flush()
for key in dict.fromkeys((r['seed'],r['rate']) for r in arch):
    run([r for r in arch if (r['seed'],r['rate'])==key])
