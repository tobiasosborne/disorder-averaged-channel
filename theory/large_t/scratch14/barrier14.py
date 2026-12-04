"""Positive-principal-minor certificate for Bernstein polynomial shell barriers."""
import sys,json,time
from pathlib import Path
from fractions import Fraction as F
start=time.monotonic();T=F(sys.argv[1]);N=int(sys.argv[2]);degree=int(sys.argv[3]);d=11;n=d+1;scale=10**11
file=Path(__file__).with_name(f'barrier_{T.numerator}_{T.denominator}_{N}_{degree}.json')
def check(raw):
 # Common slope increment on each slice makes all Bernstein control matrices positive definite.
 assert len(raw)==N*degree+1 and all(len(row)==n for row in raw)
 cost=F(0);assert raw[0]==[0]*d+[scale]
 for k in range(N):
  table=[]
  for l in range(degree+1):
   idx=k*degree+l;r=raw[idx]
   f=raw[min(idx+1,len(raw)-1)];b=raw[max(0,idx-1)]
   dg=[((degree-l)*(x-y)+l*(y-z))*N*T.denominator for x,y,z in zip(f,r,b)]
   table.append((r,dg))
  def good(eps):
   for r,dg in table:
    last=1;minor=dg[0]+eps
    if minor<=0:return False
    for j in range(1,n):
     m=(dg[j]+eps)*minor-(1+(j==1))*((r[j]-r[j-1])*T.numerator)**2*last
     if m<=0:return False
     last,minor=minor,m
   return True
  high=1
  while not good(high):high*=2
  low=0
  while high-low>1:
   mid=(high+low)//2
   if good(mid):high=mid
   else:low=mid
  cost+=F(high,N*T.denominator*scale)
 bound=2*(F(raw[-1][0],scale)+cost)
 return (bound*10**9).__ceil__()
if 'check' in sys.argv:
 print('time',T,'width times 1e9',check(json.loads(file.read_text())),'seconds',round(time.monotonic()-start,2));sys.exit()
