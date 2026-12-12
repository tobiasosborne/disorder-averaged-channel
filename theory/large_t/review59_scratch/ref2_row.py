"""Referee check of REPORT59 2A <1>3 / summary item 5: 'inputs confined to the boundary row give
only field-even drift'.  Test input: psi = (delta_(0,0) + delta_(1,0))/sqrt2 on the wall row (real,
symmetric coherence at separation one).  Original gauge of the report; on row 0 it coincides with the
horizontal gauge.  K = -A_phi + lam V on the half-plane y >= 0, U = exp(-iuK), d(u) = <X>_u - <X>_0.

Part 1 (EXACT, rational): clean Taylor coefficients of d(u) through degree 9 at phi = +-2 pi/3
          (numbers a + b*sqrt(-3), box large enough that no walk of <= 9 steps sees its walls).
Part 2 (FLOATING POINT): d(u) at u = .5, 1, 2 for phi = +-2pi/3, clean and one disorder sample
          with the potential reflected for the reversed field.
"""
from fractions import Fraction as Q
from math import factorial
def mul(a,b): return (a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def coeffs(sign,N=9,R=14):
    OM=[(Q(1),Q(0)),(Q(-1,2),Q(sign,2)),(Q(-1,2),Q(-sign,2))]   # omega^k, omega=exp(sign*2 pi i/3)
    psi={(0,0):(Q(1),Q(0)),(1,0):(Q(1),Q(0))}                  # unnormalised, norm^2 = 2
    a=[psi]
    for _ in range(N):
        out={}
        for (x,y),z in a[-1].items():
            for (i,j,ph) in [(x+1,y,OM[0]),(x-1,y,OM[0]),(x,y+1,OM[x%3]),(x,y-1,OM[(-x)%3])]:
                if j<0 or abs(i)>R or j>R: continue
                t=mul(z,ph); w=out.get((i,j),(Q(0),Q(0))); out[(i,j)]=(w[0]+t[0],w[1]+t[1])
        a.append(out)
    # d0(u) = sum_{m,n} i^{n-m} u^{m+n} <a_m, X a_n>/(m! n! 2)  - <X>_0, with exp(-iuK0)=exp(iuA)
    Rr=[Q(0)]*(N+1); Sr=[Q(0)]*(N+1)
    for m in range(N+1):
        for n in range(N+1-m):
            p=q=Q(0)
            for key,val in a[m].items():
                if key in a[n]:
                    t=mul(cj(val),a[n][key]); p+=key[0]*t[0]; q+=key[0]*t[1]
            den=Q(1,factorial(m)*factorial(n)*2)
            e=(n-m)%4
            if e==0: Rr[m+n]+=p*den
            elif e==1: Sr[m+n]+=-q*den
            elif e==2: Rr[m+n]+=-p*den
            else: Sr[m+n]+=q*den
    Rr[0]-=Q(1,2)   # <X>_0 = 1/2
    return Rr,Sr
for sign in (1,-1):
    Rr,Sr=coeffs(sign)
    print('EXACT clean, phi = %+d * 2pi/3: d(u) = sum_k (R_k + S_k sqrt3) u^k' % sign)
    print('   R =',[str(x) for x in Rr]); print('   S =',[str(x) for x in Sr])
import numpy as np
from scipy.sparse import lil_matrix, diags
from scipy.sparse.linalg import expm_multiply
r=22; sx=2*r+1; sy=30
def build(alpha):
    H=lil_matrix((sx*sy,sx*sy),dtype=complex)
    for y in range(sy):
        for x in range(-r,r+1):
            p=y*sx+r+x
            if x<r: H[p+1,p]=1
            if y+1<sy: H[p+sx,p]=np.exp(2j*np.pi*alpha*x)
    return (H+H.getH()).tocsr()
X=np.tile(np.arange(-r,r+1),sy).astype(float)
psi=np.zeros(sx*sy,dtype=complex); psi[r+0]=psi[r+1]=2**-.5
rng=np.random.default_rng(7)
v=rng.standard_normal((sy,sx))
for lam,lab in ((0.,'clean'),(.2,'one disorder sample, lam=.2')):
    for alpha in (1/3,-1/3):
        A=build(alpha)
        vv=v if alpha>0 else v[:, ::-1]   # reflect the potential about the bond centre x=1/2 ~ reflect columns (x -> 1-x differs by a shift; clean case unaffected)
        out=[]
        for u in (.5,1.,2.):
            w=expm_multiply(-1j*u*(-A+lam*diags(vv.ravel())),psi)
            out.append(np.sum(X*abs(w)**2)-.5)
        print('FLOAT %-28s alpha=%+.3f  d(.5), d(1), d(2) = %+.6f %+.6f %+.6f   (sin(phi)/3 u^3 at u=.5: %+.6f)'%(lab,alpha,*out,np.sin(2*np.pi*alpha)/3*.125))
