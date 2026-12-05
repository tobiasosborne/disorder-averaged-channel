"""Optional conic selection for the integer witness checked by barrier14.py."""
from moment import gram
a0,b0,c0=map(float,gram())
from currentpoly import forms
lines=[(float(a),float(b)) for a,b in forms()]
def cap(m):return min(2*m-m*m*a0*a0/(m*b0+12*c0),*(x*m+y for x,y in lines))
import sys,json,time
from analyze import read
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix,csc_matrix
import clarabel
start=time.monotonic();T=F(sys.argv[1]);N=int(sys.argv[2]);degree=int(sys.argv[3]);d=11;n=12;scale=10**11
file=Path(__file__).with_name(f'dynamic_{T.numerator}_{T.denominator}_{N}_{degree}.json')
gsize=(N*degree+1)*n;dim=gsize+N*(degree+1)*(d-1)
def G(k,j):return [(k*n+j,1.)]
def times(e,t):return [(i,a*t) for i,a in e]
def slope(k,l,j):
 idx=degree*k+l
 a=times(G(idx+1,j)+times(G(idx,j),-1),degree-l) if l<degree else []
 b=times(G(idx,j)+times(G(idx-1,j),-1),l) if l else []
 return times(a+b,N/float(T))
def Y(k,l,j):
 if j==0:return slope(k,l,0)
 if j==d:return []
 return [(gsize+((degree+1)*k+l)*(d-1)+j-1,1.)]
rr=[];cc=[];aa=[];rhs=[];cones=[];lam=dim;dim+=N+1
def append(e,b):
 i=len(rhs);rhs.append(b)
 for j,a in e:rr.append(i);cc.append(j);aa.append(-a)
for j in range(n):append(G(0,j)+[(lam,j*j)],-(j==d))
cones.append(clarabel.ZeroConeT(n));[append([(i,1.)],0) for i in range(lam,dim)];cones.append(clarabel.NonnegativeConeT(dim-lam))
for k in range(N):
 for l in range(degree+1):
  for j in range(d):
   a=Y(k,l,j);b=slope(k,l,j+1)+[(lam+1+k,(j+1)**2)]+times(Y(k,l,j+1),-1)
   f=times(G(degree*k+l,j+1)+times(G(degree*k+l,j),-1),2*(2**.5 if j==0 else 1))
   append(a+b,0);append(f,0);append(a+times(b,-1),0)
   cones.append(clarabel.SecondOrderConeT(3))
fitdata=json.loads(Path(sys.argv[4]+".fit.json").read_text())
V=np.array(fitdata["V"])[::4];ash=np.array(fitdata["a"]);qdual=np.array(fitdata["q"]);s0=fitdata["s"]
nx=len(V);xbase=dim;dim+=nx;centre=dim;mu=dim+1;ys=dim+2;dim+=14
for k in list(range(xbase,xbase+nx))+[mu]:append([(k,1.)],0)
cones.append(clarabel.NonnegativeConeT(nx+1))
for j in range(n):
 zscale=max(.00001,qdual[j]);gamma=G(N*degree,j)+[(centre,-.01)]
 den=times([(xbase+k,.001*V[k,j]) for k in range(nx)]+times(gamma,-1),1/zscale);y=[(ys+j,.001*zscale)]
 zz=times(gamma+[(mu,-qdual[j])],2*ash[j])
 append(den+y,0);append(zz,0);append(den+times(y,-1),0)
 cones.append(clarabel.SecondOrderConeT(3))
A=coo_matrix((aa,(rr,cc)),shape=(len(rhs),dim)).tocsc()
q=np.zeros(dim);q[N*degree*n: gsize]=1.e-9;q[N*degree*n]=1
q[N*degree*n:gsize]=ash**2
q[xbase:xbase+nx]=.001;q[ys:ys+12]=.001;q[centre]=.01*(1-sum(ash**2));q[mu]=2*fitdata["C"]
q[lam]=cap((float(T)+s0)**2)
for k in range(N):
 lo=float(T)*(1-(k+1)/N);hi=float(T)*(1-k/N);lo+=s0;hi+=s0;mean=(lo*lo+lo*hi+hi*hi)/3
 q[lam+1+k]=float(T)/N*cap(mean)
opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=250;opts.max_threads=1
sol=clarabel.DefaultSolver(csc_matrix((dim,dim)),q,A,np.array(rhs,dtype=float),cones,opts).solve()
g=np.array(sol.x[:gsize]).reshape((-1,n));raw=np.rint(scale*g).astype('int64').tolist();mult=max(0,round(scale*sol.x[lam]));raw[0]=[(scale if j==d else 0)-mult*j*j for j in range(n)]
file.write_text(json.dumps([raw,[max(0,round(scale*v)) for v in sol.x[lam+1:lam+N+1]]],separators=(',',':'))+'\n')
print(T,N,sol.status,sol.obj_val,round(time.monotonic()-start,2))
