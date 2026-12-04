import sys,time,csv
import numpy as np
from scipy.linalg import expm
from scipy.sparse import bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import roots_hermitenorm,jv
from bridge import graph
from endpoint import evolve,anderson
from diffusion import solve

def choi():
    rows=[]
    A=graph(2);n=len(A);ident=np.eye(n);Q=np.diag((np.ones((n,n))-ident).ravel())
    for W in [1,4,16]:
        for t in [.25,2,64]:
            K=-1j*t*(np.kron(A,ident)-np.kron(ident,A))-((W*t)**2/12)*Q
            S=expm(K);J=S.reshape(n,n,n,n).transpose(2,0,3,1).reshape(n*n,n*n)
            rows.append([W,t,np.linalg.eigvalsh(J).min(),np.max(abs(ident.ravel()@S-ident.ravel()))])
    np.savetxt('data/choi.csv',rows,delimiter=',',header='W,t,min_choi,tp_residual',comments='')
def dimer():
    """Taylor in lambda with residual white noise and static Gaussian energy difference.
    Degree k is exact at Gauss-Hermite nodes of quadrature degree >=k."""
    nodes,weights=roots_hermitenorm(16);weights/=np.sqrt(2*np.pi)
    fine,fw=roots_hermitenorm(160);fw/=np.sqrt(2*np.pi)
    values=[];m=20
    # Bloch coords (x,y,z), ket phase H=-X+delta Z/2. xyz cross-product generator.
    q=csr_matrix(np.diag([1.,1.,0.]))
    for W,t in [(1,1),(4,1),(8,1),(4,2),(8,2),(16,2),(8,4)]:
        b=(W*t)**2/12
        h=csr_matrix([[0.,0.,0.],[0.,0.,2*t],[0.,-2*t,0.]])
        K=h-b*q;v=np.zeros(3*(m+1));v[2]=1
        z=np.zeros(m+1)
        for g,w in zip(nodes,weights):
            omega=g*np.sqrt(2*b)
            V=csr_matrix([[0.,-omega,0.],[omega,0.,0.],[0.,0.,0.]])
            mat=bmat([[{0:K,1:V,2:b*q}.get(i-j) for j in range(m+1)] for i in range(m+1)],format='csr')
            z+=w*expm_multiply(mat,v)[2::3]
        # independent quadrature at lambda=1; cross-check via adaptive real integration
        from scipy.integrate import quad
        def prob(g):
            om=np.sqrt((g*W)**2/24+1)
            return (np.sin(t*om)/om)**2
        exact=quad(lambda g:2*np.exp(-g*g/2)/np.sqrt(2*np.pi)*prob(g),0,13,epsabs=1e-13,limit=250)[0]
        for j,y in enumerate((1-z[::2].cumsum())/2):
            values.append([W,t,j,y,exact,y-exact,fw@prob(fine)-exact])
    np.savetxt('data/dimer.csv',values,delimiter=',',header='W,t,pairs,P,exact,error,gh160_error',comments='')
def checks():
    rows=[]
    for t in [.25,1,2,4]:
        p=solve(0,t,128,True)[0]
        rows.extend([['free',t,r,p[j]-(1-np.sum(jv(np.arange(-r,r+1),2*t)**2)**2)] for j,r in enumerate([0,3,10])])
    rng=np.random.default_rng(21654)
    a=16;K=anderson.cheb_order(2*a);L=K//2+12
    v=anderson.sample_potential((2*L+1,)*2,4,rng,'gaussian')
    amp=evolve(v,[.25,1,2],a)
    for j,r in enumerate([0,3,10]):
        moments=anderson.cheb_box_moments(v,anderson.initial_state(r,'A'),r,K,a)
        p=1-anderson.pin_from_moments(moments,[.25,1,2],a)
        rows.extend([['shared',t,r,float(x)] for t,x in zip([.25,1,2],amp[:,j]-p)])
    with open('data/checks.csv','w') as f:
        writer=csv.writer(f);writer.writerow(['test','t','R','error']);writer.writerows(rows)
if __name__=='__main__':choi();dimer();checks()
