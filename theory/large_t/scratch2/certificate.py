"""Finite-memory tilted SAW majorants (incoming east). All energies in sigma units."""
import numpy as np
from scipy.special import gamma
from scipy.optimize import minimize_scalar,brentq
from pathlib import Path
hist=np.loadtxt(Path(__file__).with_name('blocks.dat')).T
n,x,y,dir,count=hist
k=int(max(n))
m=count[n==k].sum()**(1/k)
def cs(s):return 2**(-s/2)*gamma((1-s)/2)/np.sqrt(np.pi)
def mat(n0,t):
    ix=n==n0
    return np.array([np.bincount((dir[ix].astype(int)+d)%4,weights=count[ix]*np.exp(t*z[ix]),minlength=4) for d,z in enumerate([x,-y,-x,y])])
def spectral(A):return max(abs(np.linalg.eigvals(A)))
def susceptibility(a,t):
    B=a**k*mat(k,t)
    if spectral(B)>=1:return np.inf
    E=sum(a**j*mat(j,t)@np.ones(4) for j in range(k))
    return 1+a*np.exp([t,0,-t,0])@np.linalg.solve(np.eye(4)-B,E)
def bound(L,h,s,t):
    a=cs(s)*h**s
    X=susceptibility(a,0)
    D=4*np.exp(-t*L)*susceptibility(a,t)
    C=(3+2*h/np.sqrt(np.e))/np.sqrt(2*np.pi)
    err=C*h**(s/2)*np.sqrt(2*D*(8*L+4)*cs(s)*X)
    return err
scrit=minimize_scalar(lambda s:(m*cs(s))**(1/s),bounds=(.05,.99),method='bounded')
print('k m critical s',k,m,scrit.fun,scrit.x)
for sigma in [21,12,6,4,2.309]:
    h=1/sigma
    rr=minimize_scalar(lambda s:cs(s)*h**s,bounds=(.001,.999),method='bounded')
    s=rr.x
    a=rr.fun
    print('sigma, s, q',sigma,s,m*a)
    if a*m<1:
        tstar=brentq(lambda t:spectral(a**k*mat(k,t))-1,0,2)
        print('tilt critical',tstar)
        for t in [.3,.4,.5,.6,tstar*.96]:
            if t>=tstar:continue
            print('tilt chi0 chit',t,susceptibility(a,0),susceptibility(a,t))
            for L in [12,32,48,64,80,96,112,128,160]:
                K=9
                print('remainder',L,2*K*bound(L,h,s,t)+4*np.exp(-(K-4*h)**2/2))
