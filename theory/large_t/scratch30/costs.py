from fractions import Fraction as F
from math import factorial
def atan(z):
 a=sum((-1)**k*z**(2*k+1)/(2*k+1) for k in range(16))
 return a,a+z**33/33
a,b=atan(F(1,5));c,d=atan(F(1,239));lo,hi=16*a-4*d,16*b-4*c
for T in (6,16):
 w=F(2309,1000);v=(w*T)**2;L=4*T
 for eps in (F(1,100),F(1,200)):
  n=4*v*(L+2*L**2)/eps
  assert (n/hi**2).__ceil__()==(n/lo**2).__ceil__()
  print("bridge",T,eps,(n/lo**2).__ceil__())
 n=0
 while F((8*T)**(n+1),factorial(n+1))>F(1,200):n+=1
 print("Dyson",T,n)
 # Cut error in probability <= 4 sqrt(2) T^(L+1)/(L+1)! < 6 times the ratio.
 L=11
 while 6*F(T**(L+1),factorial(L+1))>F(1,1000):L+=1
 N=(2*L+1)**2;K=9
 # 2 N exp(-81/2) < 2N / 2^40 since e>2.
 bins=(2*K*w*T*1000).__ceil__()
 print("box",T,L,N,K,bins,"cut",float(6*F(T**(L+1),factorial(L+1))),"coarseGaussian",F(2*N,2**40))
