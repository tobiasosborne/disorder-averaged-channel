"""Referee recomputation of the constants of REPORT58 (exact rationals / mpmath intervals, outward)."""
from fractions import Fraction as Q
from math import comb
import mpmath as mp
from mpmath import iv
iv.dps=50; mp.mp.dps=50
s3=iv.sqrt(3)
Delta=(3-s3)/2; gam=-(1+s3)/2; b0=-gam
print('Delta in',Delta,' L0 = 6b0-b0^3 in',6*b0-b0**3)
L0=6*b0-b0**3
# inverse moments  int 1/(L0+S0)^p dHaar  via the series (rigorous: tail bound with moments<=4^{2n})
def moment(p,Lval,terms=400):
    tot=iv.mpf(0)
    for n in range(terms):
        tot+= (1+(p-1)*2*n)*iv.mpf(comb(2*n,n)**2)/Lval**(p+2*n)
    x=(4/Lval)**2
    tail=x**terms/Lval**p*((1+(p-1)*2*terms)/(1-x)+2*(p-1)*x/(1-x)**2)
    return tot+iv.mpf([0,tail.b])
m1=moment(1,L0); m2=moment(2,L0)
print('int 1/(L0+S0) in',m1,'\nint 1/(L0+S0)^2 in',m2)
col2=(6*b0*m1+(3*b0**2-6)**2*m2)/3
print('clean column norm at the cut: sqrt in',iv.sqrt(col2),' (report: <.76)')
print('sublattice part: sqrt(m2) in',iv.sqrt(m2),'(report <.27)')
# independent floating check of the same norm by direct k-space quadrature (FLOATING)
import numpy as np
n=600
k1=(np.arange(n)+.5)*2*np.pi/n
S0=2*np.cos(k1)[:,None]+2*np.cos(3*k1)[None,:]
b0f=float(mp.mpf(b0.mid)); L0f=6*b0f-b0f**3
print('floating k-quadrature of the column norm:',np.sqrt(np.mean(6*b0f/(L0f+S0)+(3*b0f**2-6)**2/(L0f+S0)**2)/3))
M=1/iv.sqrt(2*iv.pi); A0=iv.mpf(23)/8; s=iv.mpf(2)/3
print('M in',M,' exp(-A0^2/2) in',iv.exp(-A0**2/2))
br=A0**(s-1)*(iv.mpf('2.56')+s*(iv.mpf('3.32')+iv.mpf('1.28'))/A0**2)+2*A0**(-1-s)
print('.2^s M e^{-A0^2/2} bracket(A0) in',iv.mpf('0.2')**s*M*iv.exp(-A0**2/2)*br,'(report <.00531)')
def row3A(lam,eps,w,k):
    r=iv.mpf(lam)/iv.mpf('0.2'); g=Delta-r*iv.mpf('0.575')-iv.mpf(eps)-iv.mpf('2.733')*(iv.exp(iv.mpf(k))-1)
    Kc=(Delta*iv.mpf('0.76')/g)**s*(1+2/(iv.mpf(k)-iv.mpf(w)/s))**(2-s)
    q=Kc*iv.mpf('0.00531')*r*iv.mpf('0.02614')
    return g,Kc,q,Kc/(1-q)
for row in [('0.2','0.0005','0.0004','0.014'),('0.201','0.00005','0.00005','0.0135')]:
    g,Kc,q,Bv=row3A(*row); print('3A row',row,'g',mp.nstr(g.a,6),'K_c<=',mp.nstr(Kc.b,8),'q<=',mp.nstr(q.b,6),'B>=',mp.nstr(Bv.b,8))
def row3C(lam,eps,w,k):
    r=iv.mpf(lam)/iv.mpf('0.2'); g=Delta-r*iv.mpf('0.575')-iv.mpf(eps)-iv.mpf('2.733')*(iv.exp(iv.mpf(k))-1)
    Y=iv.mpf('0.76')+(iv.mpf('0.268')*r+iv.mpf('0.76')*(iv.mpf(eps)+iv.mpf('2.733')*(iv.exp(iv.mpf(k))-1)))/g
    Kav=Y**s*(1+2/(iv.mpf(k)-iv.mpf(w)/s))**(2-s)
    q=Kav*M*iv.exp(-A0**2/2)*iv.mpf('2.49')*(iv.mpf(lam)**2/A0)**(iv.mpf(1)/3)*iv.mpf('0.02614')
    return g,Kav,q,Kav/(1-q)
for row in [('0.201','0.003','0.002','0.012'),('0.206','0.00005','0.00005','0.010')]:
    g,Kav,q,Bv=row3C(*row); print('3C row',row,'g',mp.nstr(g.a,6),'K_av<=',mp.nstr(Kav.b,8),'q<=',mp.nstr(q.b,6),'K_av/(1-q)<=',mp.nstr(Bv.b,8))
    # with the report's rounded K_av
    for Kr,qr in [(8700,'0.90'),(9300,'0.96')]:
        pass
print('with rounded K: 8700/(1-.90)=',8700/(1-.90),' 9300/(1-.96)=',9300/(1-.96))
# |eta|>=.04 branch
for w,Bv in [('0.002',100000),('0.00005',250000)]:
    val=(iv.mpf('0.04')-4*(iv.exp(iv.mpf('0.0075'))-1))**(-s)*(1+2/(iv.mpf('0.0075')-iv.mpf(w)/s))**(2-s)
    print('high |eta| branch, w=',w,':',mp.nstr(val.b,8),'<=',Bv)
# sublattice compression modulus |z0'^2-2| at |eta|<=.04
eta=iv.mpf([0,'0.04'])
z2=(gam**2-eta**2-2)**2+(2*gam*eta)**2
print('|z^2-2| <=',mp.nstr(iv.sqrt(z2).b,8),'(report .18);  times sqrt(m2):',mp.nstr((iv.sqrt(z2)*iv.sqrt(m2)).b,8),'(report .05)')
print('(.12*.76^2+.927*.05^2)^.5 =',mp.nstr(mp.sqrt(mp.mpf('.12')*mp.mpf('.76')**2+mp.mpf('.927')*mp.mpf('.05')**2),8),'(report .268)')
# 2A
for d in ['2','1','0.5','0.01']:
    d=iv.mpf(d); lam=iv.mpf('0.9')*d/iv.sqrt(2*iv.log(10000/d**(iv.mpf(4)/3)))
    print('lambda_g(',mp.nstr(d.a,4),') in',mp.nstr(lam.a,10))
# onsets
def R0(C,w):
    C=iv.mpf(C); w=iv.mpf(w)
    return (4/w)*iv.log(100*iv.sqrt(24*C)/(1-iv.exp(-w/2))**2)
print('R0 row1 <=',mp.nstr(R0(2*(100000+4),'0.002').b,10),' R0 row2 <=',mp.nstr(R0(2*(250000+4),'0.00005').b,10))
print('83^2 pi^2/2 =',mp.nstr(83**2*mp.pi**2/2,10),'  2+8+4pi^2=',mp.nstr(10+4*mp.pi**2,8),' 20pi(.124)^2=',mp.nstr(20*mp.pi*mp.mpf('.124')**2,8),' 3pi/83+.01=',mp.nstr(3*mp.pi/83+mp.mpf('.01'),8))
