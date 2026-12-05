"""Infinite-lattice certificate. Fraction, isqrt and range-checked int64 products."""
from fractions import Fraction as Q
from math import factorial as fac,isqrt
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import numpy as np
import csv
D=Path(__file__).parent
N=19; DORD=150; w=Q(2309,1000); scale=10**8; cs=10**7; G=256
primes=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67)
@lru_cache(None)
def poly(code):
    if code==1:return (1,)+(0,)*DORD
    m,p=next((m,p) for m,p in enumerate(primes,1) if code%p==0)
    old=poly(code//p); a=[fac(m+2*j-1)//(fac(m-1)*fac(j)) for j in range(DORD+1)]
    return tuple(sum(a[i]*old[j-i] for i in range(j+1)) for j in range(DORD+1))
def ceilq(x):return -(-x.numerator//x.denominator)
def cos_table():
    # sqrt((1+cos a)/2) eight times, starting at cos(pi)=-1.
    s=10**65; lo=hi=-s
    for _ in range(8):
        lo=isqrt((s+lo)*s//2); hi=1+isqrt((s+hi)*s//2)
    # Chebyshev recurrence centred at lo; use |T'_n|<=n^2 and exact rationals.
    u=Q(lo,s); vals=[Q(1),u]
    for j in range(2,G+1):vals.append(2*u*vals[-1]-vals[-2])
    c=[round(z*cs) for z in vals]
    assert G**2*(hi-lo)*cs < s//2
    return np.array([[c[min((a*j)%(2*G),2*G-(a*j)%(2*G))] for a in range(N+1)] for j in range(G+1)],dtype=np.int64)
def main():
    grouped=defaultdict(lambda:[0]*(DORD+1)); totals=[0]*(N+1)
    for line in (D/'counts.txt').read_text().splitlines():
        n,a,b,code,count=map(int,line.split()); totals[n]+=count
        assert count%(1 if a==b else 2)==0
        row=grouped[n,a,b]; pp=poly(code)
        for j in range(DORD+1):row[j]+=count*pp[j]
    assert totals==[4**n for n in range(N+1)]
    # Normalized hopping derivatives. Integer Horner uses s=(2z/7)^2 in [0,1].
    prec=10**36; bmax=Q(49,8)*w*w
    series={}
    for (n,a,b),row in grouped.items():
        divisor=4**n*(1 if a==b else 2)
        co=[round(Q(prec*fac(n)*v,divisor*fac(n+2*j))*(-bmax)**j) for j,v in enumerate(row)]
        series[n,a,b]=co
    cheb=[[1],[0,1]]
    for m in range(2,N+1):
        cs0=[0]+[2*c for c in cheb[-1]]
        for k,c in enumerate(cheb[-2]):cs0[k]-=c
        cheb.append(cs0)
    def bessel(m,z):
        x=2*z
        term=x**m/fac(m); answer=term
        for l in range(1,55):
            term=-term*x*x/(l*(m+l));answer+=term
        return round(answer*prec)
    # Dropped J_m terms bounded by twice first omitted term for all z<=7/2.
    jb=2*Q(7**55,fac(55))**2*7**N
    gauss=bmax**(DORD+1)/fac(DORD+1)
    evalerr=2*(DORD+1)/Q(prec)
    # sum over at most (N+1)^2 trig coefficients at any hopping degree.
    approx=2*(N+1)*3**N*(jb+1/Q(prec)+(1+jb+1/Q(prec))*
                          (gauss+(N+1)**2*evalerr))
    assert approx<Q(1,10**11)
    tab=cos_table()
    with (D/'curve.csv').open('w') as summ,(D/'grid.csv').open('w') as grid,(D/'beam_cells.csv').open('w') as cells:
        f=csv.writer(summ); g=csv.writer(grid)
        f.writerow(['z','sup_abs_L','sup_abs_U','origin_L','origin_U','point_disk_radius'])
        g.writerow(['z','k1_in_pi_over_8','k2_in_pi_over_8','Re_center','Im_center','disk_radius'])
        cf=csv.writer(cells)
        cf.writerow(['left_z','right_z','left_L','right_L','left_U','right_U','width_ceiling'])
        for it in range(225):
            z=Q(it,64); arg=(2*z/7)**2
            # Resolved modes 19..44 use the Fourier L1 bound 3 sqrt(m+1).
            err=approx+4*46*(2*z)**45/fac(45)/(1-2*z*47/46**2)
            for m in range(N+1,45):
                # Alternating Bessel tail bounded by first omitted term.
                jmerr=Q(7**(m+110),fac(55)*fac(m+55))+1/Q(prec)
                err+=2*(isqrt(9*(m+1))+1)*(abs(bessel(m,z))/Q(prec)+jmerr)
            js=[bessel(m,z) for m in range(N+1)]
            weights=[sum((1 if m==0 else 2)*(-1)**(m//2)*cheb[m][n]*js[m]
                         for m in range(n,N+1,2)) for n in range(N+1)]
            mat=[[[0]*(N+1) for i in range(N+1)] for h in range(2)]
            for (n,a,b),co in series.items():
                v=0
                for c in reversed(co):v=v*arg.numerator//arg.denominator+c
                val=weights[n]*v
                mat[n%2][a][b]+=val
                if a!=b:mat[n%2][b][a]+=val
            arrays=np.array([[[round(Q(v*scale,prec**2)) for v in row] for row in plane]
                             for plane in mat],dtype=np.int64)
            amp=[]; arithmetic=Q(0)
            for ar in arrays:
                size=sum(abs(int(x)) for x in ar.flat)
                assert size*cs<2**62 and ((size+(N+1)**2)*cs)<2**62
                tmp=tab@ar//cs
                assert int(abs(tmp).max())*cs*(N+1)<2**62
                amp.append(tmp@tab.T//cs)
                arithmetic+=Q((N+1)**2,2*scale)+Q(size,scale)*(Q(2,cs)+Q(1,cs**2))+Q(N+2,scale)
            radius=ceilq((err+arithmetic)*scale)
            # Supremum by bilinear interpolation of the exact g, curvature 2z+4z^2.
            interp=ceilq((2*z+4*z*z)*Q(22,7*G)**2/4*scale)
            re,im=amp
            assert int(abs(re).max())<2**30 and int(abs(im).max())<2**30
            v=isqrt(int((re*re+im*im).max()))
            lo=max(0,v-radius); hi=min(scale,v+1+radius+interp)
            # Origin is the (0,0) cosine coefficient (real).
            center=int(arrays[0,0,0]); origerr=ceilq((err+Q(1,2*scale))*scale)
            f.writerow([str(z),lo,hi,max(-scale,center-origerr),min(scale,center+origerr),radius])
            for i in range(9):
                for j in range(i+1):
                    g.writerow([str(z),i,j,re[i*G//8,j*G//8],im[i*G//8,j*G//8],radius])
            power=re*re+im*im
            if it:
                oldpower,oldradius,oldhi=previous
                k=np.unravel_index(oldpower.argmax(),oldpower.shape)
                # Same grid momentum for both lower endpoints.
                l0=Q(max(0,isqrt(int(oldpower[k]))-oldradius),scale)**2
                l1=Q(max(0,isqrt(int(power[k]))-radius),scale)**2
                u0=Q(oldhi,scale)**2;u1=Q(hi,scale)**2
                gap=w*w*Q(1,64)**2/4
                L0=(l0-gap)*scale; L1=(l1-gap)*scale
                U0=(u0+gap)*scale; U1=(u1+gap)*scale
                ends=[int(L0//1),int(L1//1),ceilq(U0),ceilq(U1)]
                cf.writerow([str(z-Q(1,64)),str(z),*ends,max(ends[2]-ends[0],ends[3]-ends[1])])
            previous=power,radius,hi
            if it%8==0:print(z,lo,hi,center-origerr,center+origerr,radius,flush=True)
if __name__=='__main__':main()
