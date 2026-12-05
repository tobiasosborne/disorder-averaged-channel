"""Small exact Z^2 propagation test without orbit compression."""
from math import isqrt
from collections import defaultdict
from pathlib import Path
import subprocess,os
S,C,h,deg,steps=2**48,2**30,16,6,2
p=lambda x,y:(x+128)*256+y+128
def edges(key):
 a,m=key; x=a//256-128;y=a%256-128
 s=1 if (x+y+len(m))%2 else -1
 for d in (-256,256,-1,1):yield (a+d,m),-s*C
 k=m.count(a)
 yield (a,tuple(sorted((*m,a)))),s*(isqrt(2309**2*C**2*(k+1))//1000)
 if k:
  l=list(m);l.remove(a)
  yield (a,tuple(l)),s*(isqrt(2309**2*C**2*k)//1000)
def canon(key):
 a,m=key;x=a//256-128;y=a%256-128
 return min((abs(x),abs(y),*(sorted(p(i*(b//256-128),j*(b%256-128)) for b in m))) for i in (-1,1) for j in (-1,1) if i*x>=0 and j*y>=0)
root=(p(0,0),());P={root}
for i in range(3):P|={q for k in P for q,c in edges(k)}
keys=sorted({canon(k) for k in P});Path("tiny.txt").write_text("".join(" ".join(map(str,k))+"\n" for k in keys))
Q=[S//(j+1) for j in range(12)];Path("tiny.weights").write_text(" ".join(map(str,Q)))
log=subprocess.check_output([os.environ.get("RMS_EXEC","./rms"),"tiny.txt",str(h),str(deg),str(steps),"tiny.weights"],text=True).splitlines()
def div(v,q):return (1 if v>=0 else -1)*(abs(v)//q)
def ceilroot(v):return isqrt(v)+(isqrt(v)**2<v)
ext={q for k in P for q,c in edges(k)}-P
def sh(k):return min(11,abs(k[0]//256-128))
u={k:int(k==root)*S for k in P}
for t in range(2*steps):
 if t==steps:u={k:div(v*Q[sh(k)],S) for k,v in u.items()}
 shell=[ceilroot(sum(v*v for k,v in u.items() if sh(k)==j)) for j in range(12)];assert shell==list(map(int,log[1+t*3].split()[2:]))
 v=u.copy();bs=[0]*12;normsum=0
 for n in range(deg+1):
  norm=ceilroot(sum(a*a for a in v.values()));normsum+=norm
  a=defaultdict(int)
  for k,val in v.items():
   for q,c in edges(k):a[q]+=c*val
  if n<3:
   ints={k:div(a[k],C) for k in ext}
   if n==0:f=ints
   elif n==1:d=ints
   else:
    for j in range(12):
     kk=[k for k in ext if sh(k)==j]
     num=sum(5*(6*f[k]+3*d[k]+2*ints[k])**2+15*(d[k]+ints[k])**2+ints[k]**2 for k in kk)
     bs[j]=ceilroot((num+179)//180)+3*ceilroot(len(kk))
  else:
   for j in range(12):
    num=sum(((abs(a[k])+C-1)//C)**2 for k in ext if sh(k)==j);bs[j]+=ceilroot((num+2*n)//(2*n+1))
  v={k:div(a[k]*(1 if t<steps else -1),C*h*(n+1)) for k in P}
  if n<deg:u={k:z+v[k] for k,z in u.items()}
 assert bs==list(map(int,log[2+t*3].split()[2:])), (t,bs,log[2+t*3])
 assert [normsum,norm]==list(map(int,log[3+t*3].split()[2:]))
print("PASS",len(P),"active uncompressed states,",len(ext),"one-step exterior states,",2*steps,"forward/backward cells; all shell norms and residuals identical.")
