"""Referee checks of clean-band facts used by REPORT58 (FLOATING POINT unless stated; decide nothing
by themselves, they test formulas and conventions).
 1. band edges of flux 1/3 and the identity p(K0) = -(T_{3e1}+T_{-3e1}+T_{3e2}+T_{-3e2}) on a torus (exact integers)
 2. Chern number of the lowest band at alpha=1/3 by the lattice (Fukui-Hatsugai-Suzuki) method,
    and the congruence p*c = m mod q for other p/q
 3. the real-space formula (4.1) for the clean lowest-band projection (truncated lattice sum)
 4. the triangle integral  int prod(1-u_j conj u_{j+1}) da = 2 pi i x^y
 5. section 9A: |det[e0,Ke0,K^2e0]| = 2 sqrt(sin^2 k1 + 3 sin^2 k2) and ||P_j e0|| >= r/200
 6. section 10B: v_2 = T(V_2'^2) > .45^2
"""
import numpy as np, itertools, math
from fractions import Fraction
# ---------- 1. exact identity on a 9x9 torus with integer/cyclotomic arithmetic via sympy-free approach
L=9
om=np.exp(2j*np.pi/3)
idx=lambda x,y:(x%L)*L+(y%L)
A=np.zeros((L*L,L*L),dtype=complex)
for x in range(L):
    for y in range(L):
        A[idx(x+1,y),idx(x,y)]+=1; A[idx(x,y),idx(x+1,y)]+=1
        A[idx(x,y+1),idx(x,y)]+=om**x; A[idx(x,y),idx(x,y+1)]+=np.conj(om**x)
K0=-A
T=np.zeros_like(A)
for x in range(L):
    for y in range(L):
        for dx,dy in [(3,0),(-3,0),(0,3),(0,-3)]:
            T[idx(x+dx,y+dy),idx(x,y)]+=1
pK=K0@K0@K0-6*K0
print("1. max |p(K0)+sum of translations by 3| on the 9x9 torus:",np.abs(pK+T).max())
ev=np.linalg.eigvalsh(K0)
print("   spectrum on torus within bands [-1-sqrt3,-2],[1-sqrt3,sqrt3-1],[2,1+sqrt3]:",
      all((-1-3**.5-1e-9<=e<=-2+1e-9) or (1-3**.5-1e-9<=e<=3**.5-1+1e-9) or (2-1e-9<=e<=1+3**.5+1e-9) for e in ev))
# ---------- fibre
def fibre(k1,k2,p=1,q=3):
    phi=2*np.pi*p/q
    S=np.zeros((q,q),dtype=complex)
    for r in range(q-1): S[r+1,r]=1
    S[0,q-1]=np.exp(-1j*k1)        # forward cyclic shift with e^{-ik1} on wrap
    return -S-S.conj().T-np.diag([2*np.cos(k2-phi*r) for r in range(q)])
# check characteristic polynomial E^3-6E+2cos k1+2cos 3k2
rng=np.random.default_rng(1)
mx=0
for _ in range(200):
    k1,k2,E=rng.uniform(-np.pi,np.pi),rng.uniform(-np.pi,np.pi),rng.uniform(-3,3)
    mx=max(mx,abs(np.linalg.det(E*np.eye(3)-fibre(k1,k2))-(E**3-6*E+2*np.cos(k1)+2*np.cos(3*k2))))
print("   max |det(E-K_f)-(E^3-6E+2cos k1+2cos 3k2)| over 200 random points:",mx)
# ---------- 2. FHS Chern numbers
def chern(p,q,m,n=None):
    n=n or 12*q
    # BZ: k1 in [0,2pi), k2 in [0,2pi/q)*q copies -> use full torus [0,2pi)^2 of the q-site fibre
    ks1=np.arange(n)*2*np.pi/n; ks2=np.arange(n)*2*np.pi/n
    Pm=np.empty((n,n,q,m),dtype=complex)
    for i,k1 in enumerate(ks1):
        for j,k2 in enumerate(ks2):
            w,v=np.linalg.eigh(fibre(k1,k2,p,q)); Pm[i,j]=v[:,:m]
    tot=0
    for i in range(n):
        for j in range(n):
            a=Pm[i,j];b=Pm[(i+1)%n,j];c=Pm[(i+1)%n,(j+1)%n];d=Pm[i,(j+1)%n]
            tot+=np.angle(np.linalg.det(a.conj().T@b)*np.linalg.det(b.conj().T@c)*np.linalg.det(c.conj().T@d)*np.linalg.det(d.conj().T@a))
    return tot/(2*np.pi)
c13=chern(1,3,1)
print("2. lattice Chern number, alpha=1/3, one band below the cut:",round(c13,6)," two bands:",round(chern(1,3,2),6))
for p,q in [(1,4),(1,5),(2,5),(1,7),(3,7),(1,6),(1,8)]:
    res=[]
    for m in range(1,q):
        w=np.array([np.linalg.eigvalsh(fibre(a,b,p,q)) for a in np.linspace(0,2*np.pi,40) for b in np.linspace(0,2*np.pi/q,40)])
        gap=w[:,m].min()-w[:,m-1].max()
        if gap>1e-3:
            c=chern(p,q,m,n=6*q); res.append((m,int(round(c)),(p*int(round(c))-m)%q,(p*int(round(c))+m)%q))
        else: res.append((m,'closed'))
    print("   p/q=%d/%d: (m, c, (p c - m) mod q, (p c + m) mod q):"%(p,q),res)
# ---------- 3. real-space formula (4.1) for the clean lowest band at 1/3, cells in Fourier space
n=48
ks=np.arange(n)*2*np.pi/n
Pk=np.empty((n,n,3,3),dtype=complex)
for i,k1 in enumerate(ks):
    for j,k2 in enumerate(ks):
        w,v=np.linalg.eigh(fibre(k1,k2)); Pk[i,j]=np.outer(v[:,0],v[:,0].conj())
# P((3m+r, x2),(3m'+r', x2')) = mean_k P_k[r,r'] e^{-i(k1(m-m') + k2(x2-x2'))}  (convention of the report)
Pr=np.fft.fft2(Pk,axes=(0,1))/n**2     # index (dm,dx2) -> sum_k P_k e^{-i(k1 dm+k2 dx2)}/n^2
def Pent(x,y):  # entry P(x,y), x=(x1,x2)
    m,r=divmod(x[0],3); mp,rp=divmod(y[0],3)
    return Pr[(m-mp)%n,(x[1]-y[1])%n,r,rp]
Rr=7
pts=[(a,b) for a in range(-Rr,Rr+1) for b in range(-Rr,Rr+1)]
tot=0
o=(0,0)
Po={x:Pent(o,x) for x in pts}; Pxo={x:Pent(x,o) for x in pts}
for x in pts:
    for y in pts:
        if abs(x[0]-y[0])>Rr or abs(x[1]-y[1])>Rr: continue
        tot+=(x[0]*y[1]-x[1]*y[0])*Po[x]*Pent(x,y)*Pxo[y]
# average over the three launch residues: trace per site
tot3=0
for r0 in range(3):
    o=(r0,0); t=0
    for x in pts:
        X=(x[0]+r0,x[1])
        for y in pts:
            Y=(y[0]+r0,y[1])
            if abs(x[0]-y[0])>Rr or abs(x[1]-y[1])>Rr: continue
            t+=(x[0]*y[1]-x[1]*y[0])*Pent(o,X)*Pent(X,Y)*Pent(Y,o)
    tot3+=t/3
print("3. 2 pi i * truncated sum of (4.1), lowest band alpha=1/3 (trace per site):",np.round(2j*np.pi*tot3,5), " (lattice Chern number above:",round(c13,4),")")
# ---------- 4. triangle integral
def tri(x,y,Lbox=400.0,n=4001):
    g=np.linspace(-Lbox,Lbox,n)+0.123456
    a1,a2=np.meshgrid(g,g,indexing='ij')
    def u(p): 
        z=(p[0]-a1)+1j*(p[1]-a2); return z/np.abs(z)
    u0,u1,u2=u((0,0)),u(x),u(y)
    f=(1-u0*np.conj(u1))*(1-u1*np.conj(u2))*(1-u2*np.conj(u0))
    return f.sum()*(g[1]-g[0])**2
for x,y in [((3,0),(0,2)),((2,1),(-1,3)),((1,0),(0,1))]:
    val=tri(x,y); print("4. triangle integral for x,y=",x,y,":",np.round(val,3)," 2 pi i x^y =",np.round(2j*np.pi*(x[0]*y[1]-x[1]*y[0]),3))
# ---------- 5. section 9A
mx=0;mn=1e9
for _ in range(4000):
    k1,k2=rng.uniform(-np.pi,np.pi),rng.uniform(-np.pi,np.pi)
    Kf=fibre(k1,k2); e0=np.array([1,0,0],dtype=complex)
    d=abs(np.linalg.det(np.column_stack([e0,Kf@e0,Kf@Kf@e0])))
    mx=max(mx,abs(d-2*np.sqrt(np.sin(k1)**2+3*np.sin(k2)**2)))
    w,v=np.linalg.eigh(Kf)
    r=np.sqrt(min(abs(k1),np.pi-abs(k1))**2+min(abs(k2),np.pi-abs(k2))**2)
    mn=min(mn,min(abs(v[0,j]) for j in range(3))/r)
print("5. max |det formula error|:",mx,"  min over samples of ||P_j e0||/r:",mn," (report: >= 1/200 =",1/200,")")
# ---------- 6. v_2
n=400; ks=(np.arange(n)+.5)*2*np.pi/n
acc=0
for k1 in ks:
    for k2 in ks[:n//1]:
        w=np.linalg.eigvalsh(fibre(k1,k2)); acc+=np.sum((6*np.sin(3*k2)/(3*w**2-6))**2)
print("6. v_2 = T(V_2'^2) =",acc/n/n/3,"  (report: > .45^2 =",.45**2,")")
