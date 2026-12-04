"""Select parameters using floats, then verify only the selected analytic inequalities with interval endpoints."""
from scipy.special import ndtr
from math import sqrt,exp,log,ceil,pi
from mpmath import iv
iv.dps=35;I=iv.mpf
cases=[('21',4,'1.8','.78'),('12',4,'2.1','1.02'),('6',5,'2.5','1.26'),('4',6,'3','1.50'),('2.309',8,'4','2.25')]
for sig,m,ec,kc in cases:
 h=1/float(sig);e=float(ec);s=1-1/m;q=4*h**s/float(kc);r=(1-q/2+sqrt(1-q))/(q/2);g=(s/2)**(s/2)*(1-s/2)**(1-s/2);norm=lambda x:exp(-x*x/2)/sqrt(2*pi);mill=lambda x:norm(x)/x
 K=e+4*h+1;mass=norm(e)*e/(1+e*e)*(1-mill(e))**4-mill(K-4*h);best=(0,None)
 for i in range(5,ceil(100*(e-4*h)),3):
  a=i/100;p=min(1.,mill(a));c=1-(4*h/(e-a))**2
  if p>=.8:continue
  for l in range(2,61):
   V=(2*l+1)**2;t=(K-e)*g/sqrt(2*pi)*4/r**(l+1)/(sqrt(1-q)*(1-1/r));vv=(V-1)*p
   for j in (3,4,5,6,7):
    n=ceil(vv+j*sqrt(vv)+j);bad=exp(n-vv-n*log(n/vv));v=(c*c*mass-t-2*p*bad)/n
    if v>best[0]:best=v,(i,l,n)
 i,l,n=best[1];h=1/I(sig);e=I(ec);s=1-1/I(m);q=4*h**s/I(kc);r=(1-q/2+iv.sqrt(1-q))/(q/2);g=(s/2)**(s/2)*(1-s/2)**(1-s/2); rho=1/iv.sqrt(2*iv.pi); normal=lambda x:rho*iv.exp(-x*x/2); mill=lambda x:normal(x)/x
 a=I(i)/100;p=mill(a);c=1-(4*h/(e-a))**2;K=e+4*h+1;mass=normal(e)*e/(1+e*e)*(1-mill(e))**4-mill(K-4*h); vv=p*((2*l+1)**2-1); assert vv<n and c>0
 bad=iv.exp(n-vv-n*iv.ln(n/vv));t=(K-e)*g*rho*4/r**(l+1)/(iv.sqrt(1-q)*(1-1/r)); bound=2*(c*c*mass-t-2*p*bad)/n
 print(sig,'cut',i/100,'radius',l,'high-site cap',n,'return lower',bound,flush=True)
