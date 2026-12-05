"""Direct matrix-vector iteration with discrete Gaussian quadrature in dyadic index blocks."""
import math
import numpy as np
from scipy.special import kv, gammaln, bernoulli
from scipy.linalg import eigh_tridiagonal
def nodes(order,blocks):
    ns=[]; ws=[]
    for j in range(blocks):
        n=float(32*2**j)
        k=np.arange(1,order)
        b=.5*k*np.sqrt((1-(k/n)**2)/(4*k*k-1))
        x,U=eigh_tridiagonal(np.zeros(order),b)
        ns.extend(n*(1.5+x)-.5)
        ws.extend(n*U[0]**2)
    return np.array(ns),np.sqrt(ws)
def B(n,x):
    return sum(math.comb(n,j)*a*x**(n-j) for j,a in enumerate(bernoulli(n)))
def block(h,u,k,w):
    z=h*h
    cols=[]
    for i in range(10):
        a=u-i
        ratio=(a-.75)*np.log(k)
        for j in range(1,13):
            val=B(j+1,a)-(B(j+1,.5)+B(j+1,1))/2
            ratio+=(-1)**(j+1)*val/(j*(j+1))*k**(-j)
        # For small k use ordinary loggamma directly.
        low=k<150
        ratio[low]=gammaln(k[low]+a)-(gammaln(k[low]+.5)+gammaln(k[low]+1))/2
        term=np.ones_like(k)
        corr=term.copy()
        for j in range(1,8):
            term=term*(z*z/4)/(j*(j-k-a))
            corr+=term
        col=np.exp(.25*np.log(np.pi)+(2*i-u)*np.log(z)+(u-i-1)*np.log(2)-.5*gammaln(2*i+1)+ratio)
        cols.append(w*col*corr)
    return np.array(cols)
def pressure(h,t,k,w):
    i,j=np.indices((32,32))
    z=h*h
    A=kv(i-j+t/2,z)*np.exp((i+j)*np.log(z)-.5*(gammaln(2*i+1)+gammaln(2*j+1)))
    down=block(h,t/2,k,w).T
    up=block(h,-t/2,k,w)
    a=np.ones(32); b=np.zeros_like(k)
    for it in range(140):
        c=A@a
        c[:10]+=up@b
        e=down@a[:10]
        norm=c[0]
        a=c/norm; b=e/norm
    return norm
for h in (1000/2309,1/16):
    for order,blocks,dt in ((6,90,.024),(9,110,.012)):
        k,w=nodes(order,blocks)
        p=np.array([pressure(h,dt*j,k,w) for j in range(5)])
        # Degree four in t^2, taking the linear coefficient.
        poly=np.polynomial.polynomial.polyfit(np.arange(5.)**2,np.log(p/p[0]),4)
        v=2*poly[1]/dt**2
        print(h,order,blocks,dt,2*h*p[0]/np.sqrt(2*np.pi),v,2*np.sqrt(v),flush=True)
