# Check of Plan B's formula D4 (launch-site Gaussian integrated out exactly):
#   A_B = E_D int p_sigma(a(E)) w_B(E) dE,  h=(D-E)^{-1} b, a=E+b^T h, w_B=(1+|1_{B\0} h|^2)/(1+|h|^2)
# against the directly sampled diagonal ensemble  E sum_n |psi_n(0)|^2 sum_{x in B} |psi_n(x)|^2.
import numpy as np
from math import erfc, sqrt, pi, exp
rng=np.random.default_rng(7)
def p(x,s): return np.exp(-x*x/(2*s*s))/(s*np.sqrt(2*np.pi))
def formula(A0,origin,B,sigma,S,ngrid=20001,Emax=None):
    N=len(A0); rest=[i for i in range(N) if i!=origin]; b=-A0[rest,origin]; Bm=np.array([i in B for i in rest],float)
    Emax=Emax or 12*sigma+8; E=np.linspace(-Emax,Emax,ngrid); dE=E[1]-E[0]; acc=[]
    for s in range(S):
        D=-A0[np.ix_(rest,rest)]+np.diag(sigma*rng.standard_normal(N-1))
        lam,V=np.linalg.eigh(D); c=V.T@b                       # h = V (lam-E)^{-1} V^T b
        den=lam[None,:]-E[:,None]; hc=c[None,:]/den            # coefficients of h in eigenbasis
        a=E+(c[None,:]*hc).sum(1); n2=(hc**2).sum(1)
        hB=(hc@V.T)*Bm[None,:]; nB=(hB**2).sum(1)
        acc.append(np.sum(p(a,sigma)*(1+nB)/(1+n2))*dE)
    acc=np.array(acc); return acc.mean(), acc.std()/np.sqrt(S)
def direct(A0,origin,B,sigma,S):
    N=len(A0); acc=[]
    for s in range(S):
        E,V=np.linalg.eigh(-A0+np.diag(sigma*rng.standard_normal(N))); acc.append(np.sum(V[origin]**2*(V[list(B)]**2).sum(0)))
    acc=np.array(acc); return acc.mean(), acc.std()/np.sqrt(S)
def chain(n):
    A=np.zeros((n,n)); 
    for i in range(n-1): A[i,i+1]=A[i+1,i]=1
    return A
def square(n):
    A=np.zeros((n*n,n*n))
    for i in range(n):
        for j in range(n):
            k=i*n+j
            if i+1<n: A[k,k+n]=A[k+n,k]=1
            if j+1<n: A[k,k+1]=A[k+1,k]=1
    return A
for sigma in (2.0,2.309):
    eps=1/sigma; exact=1-sqrt(pi)/2*eps*exp(eps*eps)*erfc(eps)
    f=formula(chain(2),0,{0},sigma,1500); print(f"dimer sigma={sigma}: formula {f[0]:.5f} +- {f[1]:.5f}   closed form {exact:.5f}")
for name,A0,o,B,sigma in (("trimer end, B={0,1}",chain(3),0,{0,1},2.309),("5-chain centre, B={1,2,3}",chain(5),2,{1,2,3},2.309),
                          ("5x5 square centre, R=1",square(5),12,{6,7,8,11,12,13,16,17,18},2.309),("5x5 square centre, R=0",square(5),12,{12},2.309)):
    f=formula(A0,o,B,sigma,400); d=direct(A0,o,B,sigma,40000)
    print(f"{name}, sigma={sigma}: formula {f[0]:.5f} +- {f[1]:.5f}   direct {d[0]:.5f} +- {d[1]:.5f}   sd per sample: formula {f[1]*np.sqrt(400):.3f} direct {d[1]*np.sqrt(40000):.3f}")
