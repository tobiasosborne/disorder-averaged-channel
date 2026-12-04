"""Structure of the interpolating family F(mu,t) near mu=1 at large t (sigma=2.309, J=1).
Claim (inner layer): with nu=(1-mu)*sigma^2 t^2 held fixed and t->infinity,
   F -> E_V[ Pi_V exp(-nu (1-Pi_V)) ],   Pi_V(x,y)=sum_n |psi_n(x)|^2 |psi_n(y)|^2  (infinite-time kernel of the sample).
nu=0 is the true plateau E[Pi_V].  Light: single thread, about a minute."""
import numpy as np, scipy.linalg as sl
src=open("ko_mu_check.py").read().split("print(\"(a) dimer")[0]; ns={}; exec(src,ns)
F_dimer=ns['F_dimer']; liou=ns['liou']; Qproj=ns['Qproj']; g=ns['g']; J=1.0; eps=J/g
rng=np.random.default_rng(3)
print("A. dimer, t=40 (sigma^2 t^2 = %.0f): transfer probability along the family"%(g*g*1600))
d=np.linspace(-12*np.sqrt(2)*g,12*np.sqrt(2)*g,400001); wd=np.exp(-d*d/(4*g*g)); wd/=wd.sum(); q=0.5*J*J/(J*J+d*d/4)
print("   1-mu      family    outer exp-walk   inner formula")
for w in (1.0,0.3,0.1,0.03,0.01,0.003,0.001,3e-4,1e-4,0.0):
    t=40.0; b=g*g*t*t; nu=w*b
    fam=F_dimer(1-w,t)[3,0].real
    outer=(1-np.exp(-4*eps*eps/w))/2 if w>0 else float('nan')
    inner=float((wd*(1-(1-2*q)*np.exp(-2*q*nu))/2).sum())
    print(f"   {w:<8g} {fam:.5f}   {outer:.5f}          {inner:.5f}    (nu={nu:.3g})")
print("B. 5-site chain from the centre, t=300: populations at fixed nu, family vs inner formula (same 3000 samples)")
n=5; H0=np.zeros((n,n))
for i in range(n-1): H0[i,i+1]=H0[i+1,i]=-J
Qn=Qproj(n); c=(n//2)*n+n//2; t=300.0; NS=3000
for nu in (0.0,0.5,2.0,8.0):
    fam=np.zeros(n); inn=np.zeros(n); sq=np.zeros(n)
    rs=np.random.default_rng(11)
    for k in range(NS):
        V=g*rs.standard_normal(n); H=H0+np.diag(V)
        E=sl.expm(t*liou(H.astype(complex))-nu*Qn)
        f=E[:,c].reshape(n,n).diagonal().real
        w_,U=np.linalg.eigh(H); P2=U*U; Pi=P2@P2.T
        i_=(Pi@sl.expm(-nu*(np.eye(n)-Pi)))[:,n//2]
        fam+=f; inn+=i_; sq+=(f-i_)**2
    fam/=NS; inn/=NS; se=np.sqrt(sq/NS)/np.sqrt(NS)
    print(f"   nu={nu:<4g} family "+" ".join(f"{x:.4f}" for x in fam)+"\n           inner  "+" ".join(f"{x:.4f}" for x in inn)+"   (paired s.e. up to %.4f)"%se.max())
