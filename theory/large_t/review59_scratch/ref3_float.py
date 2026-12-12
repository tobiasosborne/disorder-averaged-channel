"""Referee: FLOATING-POINT spot checks for REPORT59 section 3 (decide nothing; they test the
formulas and the integer programs).
 (a) clean constants of 3A <1>1: column norm .76, sublattice norm .05, second inverse moment .27^2
 (b) scalar bound (3.3) on a grid of real and complex poles
 (c) tail percentages (3.4) and capped moment <= 3 on a grid of real numerators and poles
 (d) the clipping inequality ||V_c g|| <= (r b/Delta) ||(K0-gamma) g|| on random Gaussian fields
     on a 2D torus (flux 1/3), computed from the definition of V_c in 3A <1>2.
"""
import numpy as np, sys
from scipy import integrate
rng=np.random.default_rng(59)
s=2/3
g=-(1+np.sqrt(3))/2; Delta=(3-np.sqrt(3))/2; b0=-g
# (a)
n=600
q1=(np.arange(n)+.5)*2*np.pi/n
S0=2*np.cos(q1)[:,None]+2*np.cos(q1)[None,:]
pg=g**3-6*g
m1=np.mean(1/(pg+S0)); m2=np.mean(1/(pg+S0)**2)
print('(a) p(gamma)=%.6f  col norm^2 at eta=0 = %.6f (claim < .76^2=%.4f)  sqrt=%.5f'%(pg,(6*b0*m1+(3*b0**2-6)**2*m2)/3,.76**2,np.sqrt((6*b0*m1+(3*b0**2-6)**2*m2)/3)))
print('    second inverse moment sqrt = %.5f (claim < .27)'%np.sqrt(m2))
# direct: column of (K0-gamma-i eta)^-1 on a torus 3m x 3m
def torus(m):
    L=3*m; idx=lambda x,y:(x%L)*L+(y%L)
    A=np.zeros((L*L,L*L),dtype=complex)
    for x in range(L):
        for y in range(L):
            A[idx(x+1,y),idx(x,y)]+=1
            A[idx(x,y+1),idx(x,y)]+=np.exp(2j*np.pi*x/3)
    A=A+A.conj().T
    return L,idx,A
L,idx,A=torus(8)
K0=-A
for eta in (0.,.04):
    col=np.linalg.solve(K0-(g+1j*eta)*np.eye(L*L),np.eye(L*L)[:,idx(0,0)])
    sub=[idx(3*i,3*j) for i in range(L//3) for j in range(L//3)]
    print('    torus 24x24 eta=%.2f: ||g||=%.5f (claim<=.76), sublattice norm=%.5f (claim<=.05)'%(eta,np.linalg.norm(col),np.linalg.norm(col[sub])))
ev=np.linalg.eigvalsh(K0)
print('    torus spectrum gap around gamma: nearest eigenvalue distance %.5f (Delta=%.5f)'%(np.min(np.abs(ev-g)),Delta))
# (b) (3.3)
M=1/np.sqrt(2*np.pi); A0=23/8
def E_abs(f):
    return f
def ratio33(a,beta):
    # complex beta allowed
    num=lambda v:(abs(v)-a)**s*abs(v-beta)**(-s)*np.exp(-v*v/2)
    den=lambda v:abs(v-beta)**(-s)*np.exp(-v*v/2)
    pts=[beta.real] if abs(beta.imag)<1e-12 else None
    N1=integrate.quad(num,a,np.inf,points=None,limit=400)[0] if (pts is None or beta.real<=a) else (integrate.quad(num,a,beta.real,limit=400)[0]+integrate.quad(num,beta.real,np.inf,limit=400)[0])
    N2=integrate.quad(num,-np.inf,-a,limit=400)[0]
    if pts is None:
        D=integrate.quad(den,-np.inf,np.inf,limit=400)[0]
    else:
        D=integrate.quad(den,-np.inf,beta.real,limit=400)[0]+integrate.quad(den,beta.real,np.inf,limit=400)[0]
    return (N1+N2)/D/(M*np.exp(-a*a/2)*A0**(-1/3))
worst=0
for a in [A0,3.0,3.25,3.5,4,5,7,10]:
    for y in list(np.linspace(-a*a,0,5))+list(np.linspace(0.05,12,60)):
        beta=a+y/a
        r=ratio33(a,complex(beta,0)); worst=max(worst,r)
    for im in [.05,.3,1,3]:
        for re in np.linspace(0,a+3,13):
            r=ratio33(a,complex(re,im)); worst=max(worst,r)
print('(b) sup over grid of coefficient in (3.3): %.4f (claim <= 2.49; program maxima 2.4812, 2.3728, 2.2405)'%worst)
for a in [A0,13/4,4.0,50.]:
    w=max(ratio33(a,complex(a+y/a,0)) for y in np.linspace(.2,8,118))
    print('    a=%.4f sup_y in (0,8] coefficient %.4f'%(a,w))
# (c)
def tails(kind,c,beta,scaled=False):
    if kind=='v-c': numf=lambda v:abs(v-c)**s
    else: numf=lambda v:abs(1-c*v)**s
    dens=lambda v:numf(v)*abs(v-beta)**(-s)*np.exp(-v*v/2)
    brk=sorted(set([-9.,9.,beta,-beta]+([c] if kind=='v-c' else [])+[j/8 for j in range(4,24)]+[-j/8 for j in range(4,24)]))
    brk=[x for x in brk if -9<=x<=9]
    seg=[integrate.quad(dens,brk[i],brk[i+1],limit=200)[0] for i in range(len(brk)-1)]
    tot=sum(seg)
    out=[]
    for j in range(4,24):
        t=j/8
        inside=sum(sg for sg,(l,r) in zip(seg,zip(brk,brk[1:])) if l>=-t-1e-12 and r<=t+1e-12)
        out.append(1-inside/tot)
    mom=integrate.quad(lambda v:min(v*v,24)*dens(v),-9,9,points=[x for x in brk[1:-1]],limit=400)[0]/tot
    return np.array(out),mom
claim=np.array([93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8])/100
wt=np.zeros(20); wm=0
betas=[0,.25,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75,2.9,3,3.1,3.25,3.5,4,5,8,15.9,40,1e4]
for beta in betas:
    for c in [-8,-5,-3,-2,-1,-.5,0,.5,1,1.5,2,2.5,3,3.5,5,8]:
        t,m=tails('v-c',c,beta); wt=np.maximum(wt,t); wm=max(wm,m)
    for c in [-.125,-.06,0,.06,.125]:
        t,m=tails('1-cv',c,beta); wt=np.maximum(wt,t); wm=max(wm,m)
print('(c) worst tail probabilities found on grid (percent):',np.round(100*wt,1))
print('    claimed (3.4)                                  :',(100*claim).astype(int))
print('    all below claim:',bool(np.all(wt<=claim)),'  worst capped second moment %.4f (claim <= 3)'%wm)
# (d) clipping inequality on a torus, flux 1/3
def clip(v,lam,lamstar,L):
    r=lamstar/.2; b=.575; a0=.149
    high=np.abs(v)>A0
    u=np.maximum(b*b-.04*v*v,0.)
    nb=lambda x,y:[((x+3)%L,y),((x-3)%L,y),(x,(y+3)%L),(x,(y-3)%L)]
    Lm=lambda m,U:a0*U/(m*a0+U) if U>0 else 0.
    Vc=lam*v.copy()
    def Rprime(ax,ay):
        hi=high.copy(); hi[ax,ay]=True
        R=0.
        for (x,y) in nb(ax,ay):
            if hi[x,y]: continue
            mx=sum(hi[p] for p in nb(x,y))
            U=u[x,y]
            for (p,q) in nb(x,y):
                if not hi[p,q] and sum(hi[t] for t in nb(p,q))==0:
                    U+=Lm(4,u[p,q])
            R+=Lm(mx,U)
        return R
    for ax in range(L):
        for ay in range(L):
            thr=r*np.sqrt(b*b+Rprime(ax,ay))
            if abs(Vc[ax,ay])>thr: Vc[ax,ay]=np.sign(v[ax,ay])*thr
            elif not high[ax,ay]: pass
    return Vc
L,idx,A=torus(6)   # 18 x 18
K0=-A
Rm=np.linalg.inv(K0-g*np.eye(L*L))
worst=0
for trial in range(40):
    # heavy-tailed sampling so that high sites and clusters of high sites occur often
    v=rng.standard_normal((L,L))*rng.choice([1,1,2.5,4],size=(L,L))
    lamstar=.206; lam=lamstar
    Vc=clip(v,lam,lamstar,L)
    d=np.array([Vc[x,y] for x in range(L) for y in range(L)])
    Mx=Rm.conj().T@(d[:,None]**2*Rm)
    top=np.sqrt(np.linalg.eigvalsh((Mx+Mx.conj().T)/2)[-1])
    worst=max(worst,top/((lamstar/.2)*.575/Delta))
print('(d) max over 40 random fields of ||V_c (K0-gamma)^-1|| / (r b/Delta) = %.5f (claim <= 1)'%worst)
