"""Referee check (FLOATING POINT, decides nothing): the single-site overflow coefficient of (3.4),
  c(A',z') = E[(|v|-A')_+^s |v-z'|^{-s}] / E[|v-z'|^{-s}] / (M exp(-A'^2/2) A0^{s-1}),  s=2/3, A0=23/8,
maximised over A'>=A0 and real z' (and a sample of complex z').  Certified: < 2.49; (2.2) gives 3.42."""
import mpmath as mp
mp.mp.dps=20
s=mp.mpf(2)/3; A0=mp.mpf(23)/8; M=1/mp.sqrt(2*mp.pi)
def coef(A,z):
    z=mp.mpc(z)
    f=lambda v: abs(v-z)**(-s)*mp.e**(-v*v/2)*M
    pts=[-12,-A,0,A,12]
    if abs(z.imag)<1e-12:
        pts=sorted(set(pts+[z.real]))
        den=mp.quad(f,pts)
    else:
        pts=sorted(set(pts+[z.real])); den=mp.quad(f,pts)
    g=lambda v: (abs(v)-A)**s*f(v)
    pr=[A]+([z.real] if z.real>A and z.real<A+9 else [])+[A+9]
    num=mp.quad(g,sorted(pr))+mp.quad(g,[-A-9,-A])
    return num/den/(M*mp.e**(-A*A/2)*A0**(s-1))
best=0;arg=None
for A in [A0,3,3.25,3.5,4,5,6]:
    A=mp.mpf(A)
    for y in [0,0.25,0.5,0.75,1,1.25,1.5,2,2.5,3,4,6,8,12]:
        z=A+mp.mpf(y)/A
        c=coef(A,z)
        if c>best: best=c;arg=(float(A),float(y))
    for z in [0,1,2,A-0.5,A-0.1]:
        c=coef(A,z)
        if c>best: best=c;arg=(float(A),'z',float(z))
print('floating sup over the grid, real poles:',mp.nstr(best,8),arg)
# refine around argmax
A=A0
vals=[(coef(A,A+mp.mpf(y)/A),y) for y in [mp.mpf(k)/20 for k in range(0,60)]]
print('refined at A0: max',mp.nstr(max(vals)[0],8),'at y=',float(max(vals)[1]))
cb=0
for A in [A0,3.25]:
    for re in [2.5,2.875,3.0,3.2,3.5]:
        for im in [0.01,0.1,0.3,1]:
            cb=max(cb,coef(mp.mpf(A),mp.mpc(re,im)))
print('complex poles sample max:',mp.nstr(cb,8))
