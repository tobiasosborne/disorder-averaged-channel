"""Sampled Gaussian open-square check; J=1, sigma=1000, Jt=.05."""
from pathlib import Path
import numpy as np
from scipy.special import j0
from scipy.integrate import quad
import csv
w=1000.
a=.05
seed=54900
N=16000
L=3
n=2*L+1
idx=np.arange(n*n).reshape(n,n)
A=np.zeros((n*n,n*n))
for i,j in [(idx[:-1,:],idx[1:,:]),(idx[:,:-1],idx[:,1:])]:
    A[i,j]=A[j,i]=-1
o=n*n//2
x,y=np.indices((n,n)).reshape((2,-1))-L
C=np.array([(x==0)&(y==0),np.cos(np.pi*x),np.cos(np.pi*(x+y)), np.cos(np.pi*(x+y)/4)])
rng=np.random.default_rng(seed)
fields=np.array([rng.normal(0,w,n*n) for _ in range(N)])
out=[]
for d in fields:
    H=A+np.diag(d)
    e,v=np.linalg.eigh(H)
    p=abs(v@(v[o]*np.exp(-1j*a*e)))**2
    P=(v*v)@(v[o]*v[o])
    out.append(np.r_[C@p,C@P])
np.savetxt('strong_raw.csv',out,fmt='%.13g',delimiter=',')
est=np.array(out)
for label,vals in [('mean',est.mean(axis=0)),('SE',est.std(axis=0,ddof=1)/np.sqrt(N))]:
    print(label,*('%.9f'%x for x in vals))
h=1/w
hop=h*np.sqrt(np.pi)*quad(lambda z:j0(2*z),0,a)[0]
plat=h*np.sqrt(np.pi)/2
print('leading fixed and plateau',*np.r_[1-hop*np.array([4,4,8,4-2*np.sqrt(2)]),
                                           1-plat*np.array([4,4,8,4-2*np.sqrt(2)])])
from math import factorial
R=8*(1+a*a)*h*h+2*np.pi*(h/a)**2*sum((1+k)**2*(8*a)**k/factorial(k) for k in range(4,100))
print('instantaneous l1 remainder',R)
