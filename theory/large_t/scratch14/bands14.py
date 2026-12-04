"""Vectorized integer lower sums for many energy slices. Produces certified k strings."""
from time import monotonic
from pathlib import Path
import json,numpy as np
from mpmath import iv
start=monotonic();iv.dps=35;I=iv.mpf;N=40;scale=10**8
def down(x):return int((x*scale).a)-1
def up(x):return int((x*scale).b)+1
def compute(m):
 s=1-1/I(m);cs=2**(-s/2)*iv.gamma((1-s)/2)/iv.sqrt(iv.pi)
 ix=np.arange(-24*N,24*N);dx=I(1)/N
 def prim(j):return (I(abs(j))/N)**(1-s)/(1-s)*(1 if j>=0 else -1)
 # positive lower primitive differences and upper ones for denominator
 L=np.array([max(0,down(prim(int(j+1))-prim(int(j)))) for j in ix])
 U=np.array([up(prim(int(j+1))-prim(int(j))) for j in ix])
 M=1/iv.sqrt(2*iv.pi)
 def rho(j):return M*iv.exp(-(I(j)/N)**2/2)
 cells=np.arange(-40*N,40*N)
 def signcell(j):return max(abs(int(j)),abs(int(j+2))),max(0,int(j),-int(j+2))
 rl=np.array([max(0,down(rho(signcell(j)[0]))) for j in cells])
 ru=np.array([up(rho(signcell(j)[1])) for j in cells])
 # numpy int64 convolution split into Python integer-safe blocks below
 # (products near singular cells may exceed int64 at scale^2 for exponent).
 shifts=np.arange(32*N)
 tail=2**((1-s)/2)*cs*iv.exp(-16)
 den=np.correlate(ru,U,'valid')[:len(shifts)]
 assert int(ru.max())*sum(map(int,U))<2**63
 powers=[I(j)/N for j in range(48*N+1)]
 powers=[x**s for x in powers]
 ans=[]
 for ei in range(30,140,4):
  e=I(ei)/20
  numcell=np.array([max(0,down(I(int(rl[t]))/scale*powers[max(0,ei*2-int(j)-2)])) for t,j in enumerate(cells)])
  assert int(numcell.max())*sum(map(int,L))<2**63
  num=np.correlate(numcell,L,'valid')[:len(shifts)]
  # tail in numerator discarded. Integral D from |a|<=16.
  extra=up(tail)*scale
  rat=min(1000*int(a)//(int(b)+extra) for a,b in zip(num,den))
  # for |a|>16 sharpen by separate |v| shells, with v capped to 8.
  # Use (1 +/- |v|/16)^(-s) for scaled numerator and denominator.
  il=I(0);iu=I(0)
  for j in range(-8*N,8*N):
   t=j+40*N;b=I(max(abs(j),abs(j+1)))/N
   il+=I(int(numcell[t]))/scale/(1+b/16)**s/N
   iu+=I(int(ru[t]))/scale/(1-b/16)**s/N
  iu+=iv.sqrt(2)*iv.exp(-16)*(1+4*2**(-s)*cs)
  rat=min(rat,int((1000*il/iu).a)-1)
  ans.append((ei,m,f'{rat//1000}.{rat%1000:03d}'))
 return ans
rows=sum((compute(m) for m in (5,8,12)),[])
Path(__file__).with_name('bands14.json').write_text(json.dumps(rows,indent=1)+'\n')
print('rows',len(rows),'seconds',round(monotonic()-start,2))
