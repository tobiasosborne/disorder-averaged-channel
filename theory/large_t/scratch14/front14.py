"""Directed round-up for the coordinate shell speed limit. Times in 1/J."""
from math import isqrt
from time import monotonic
start=monotonic()
scale=10**30;steps=20000
u=[scale]+[0]*11
cuts={steps*i for i in range(1,9)}|{steps*43//10,steps*45//10,steps*47//10,steps*49//10}
last=[0,0]
for k in range(1,8*steps+1):
 for j in range(1,12):
  b=u[j-1];a=u[j]
  assert b>=a
  root=isqrt((1+(j==1))*(b*b-a*a))+1
  u[j]=min(b,a+(root+steps-1)//steps)
 n=min(scale**2,2*u[-1]**2)
 for i,den in enumerate([100,50]):
  if n*den<=scale**2:last[i]=k
 if k in cuts:print(k,steps,(n*10**17+scale**2-1)//scale**2,flush=True)
print('last numerator for .01 and .02',last,'denominator',steps,'seconds',round(monotonic()-start,2))
