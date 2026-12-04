"""Matrix Boole control of the near part of the cavity response.
Select bins/configurations in float and re-evaluate the selected witnesses with intervals.
"""
from boole14 import moments,inverse,cv,rows,I,iv,F,comb
from functools import lru_cache
from pathlib import Path
import sys,json
import numpy as np
from math import sqrt,exp,pi
from time import monotonic
start=monotonic()
def run(w):
 wf=F(w);mu=moments(wf);local=moments(wf,True)
 mats=[inverse([mu[i:i+d+1] for i in range(d+1)]) for d in range(5)]
 @lru_cache(None)
 def mass(j):
  if j==0:return mu[0]/2
  x=F(j,20)**2;best=mu[0]
  for d,mat in enumerate(mats):
   c=[sum(row[k]*x**k for k in range(d+1)) for row in mat]
   if all(sum(comb(k,t)*c[k]*x**(k-t) for k in range(t,d+1))>=0 for t in range(d+1)):
    best=min(best,1/sum(v*x**k for k,v in enumerate(c)))
  return best/2
 @lru_cache(None)
 def localmass(j):
  b=F(j,20);return min(v/b**(2*k) for k,v in enumerate(local))/2
 ext=rows+([[70,8,'1.925'],[80,8,'2.25']] if wf==F('2.309') else [])
 if wf>=4:ext+=[[51,6,'1.263'],[60,6,'1.5']]
 if wf>=6:ext+=[[42,5,'.956'],[50,5,'1.26']]
 def meat(i,n,mode,cfg=None):
  rational=mode=='cert';f=cv if rational else float
  rt=iv.sqrt if rational else np.sqrt;ex=iv.exp if rational else np.exp
  e=f(F(i,20));delta=f(F(n,20));K=e+delta;h=f(1/wf)
  if cfg is None:
   cand=[(4*float(h)**(1-1/m)/float(k),m,k) for j,m,k in ext if j<=i]
   if not cand:return 0,None
   _,m,k=min(cand)
  else:
   m,k,ai,gi,bi,r0,ti,zi=cfg
   assert i>max(bi,gi)>0 and 0<ai and 0<r0 and 0<ti and 0<zi and n>0
   assert any(j<=i and sm==m and F(sk)==F(k) for j,sm,sk in ext)

  s=f(1-1/F(m));q=4*h**s/f(F(k))
  if q>=1:return 0,None
  v=rt(1-q);t=(1-v)/(1+v);diag=sum(comb(2*j,j)**2*(q/4)**(2*j) for j in range(31))
  pars=[(ai,gi)] if rational else [(a,g) for a in range(1,21) for g in range(2,21,2)]
  opts=[]
  for a,g in pars:
   a0=f(F(a,50));off=4*h*h/f(F(g,20))
   if 2*e+a0>off:
    good=delta-f(mass(i))/a0-f(mass(i-g))/(2*e+a0-off)
    if good>0:opts.append((good,ex(-(K+a0)**2/2),a,g))
  if not opts:return 0,None
  # Choice of the self energy cut, followed by rigorous evaluation if selected
  good,den,a,g=opts[0] if rational else max(opts,key=lambda x:float(x[0]*x[1]))
  normbound=mu[0]/F(i,20)**2
  tbl={}
  for j in range(i-1):
   normbound+=mass(j)*(F(20,i-j-1)**2-F(20,i-j)**2)
   tbl[j+1]=normbound
  ans=0;win=None
  R=r0 if rational else np.arange(2,13)[:,None,None]
  A=f(F(ti,4)) if rational else np.arange(2,49)[None,:,None]/4
  Z=f(F(zi,8)) if rational else np.arange(2,33)[None,None,:]/8
  outside=4*t**(R+1)/((1-t)*v*diag)
  for b in ([bi] if rational else range(i-24,i-1,2)):
   if b<=0:continue
   cost=4*rt(f(mass(b)*localmass(b))*((2*R+1)**2-1))/A
   g2=good-cost-delta*outside/Z**s
   if rational:
    if g2<=0:return I(0),None
   else:g2=np.maximum(1e-100,g2)
   val=2*den*g2/((1+(A+rt(delta*f(tbl[b])/g2))**2+Z*Z)*rt(2*(iv.pi if rational else np.pi)))
   if rational:return val,None
   ix=np.unravel_index(np.argmax(val),val.shape)
   if val[ix]>ans:ans=val[ix];win=(m,k,a,g,b,int(R[ix[0],0,0]),int(A[0,ix[1],0]*4),int(Z[0,0,ix[2]]*8))
  return ans,win
 # DP only selects witnesses; interval re-evaluation checks the complete disjoint list.
 if '--check' in sys.argv:
  chosen=json.loads(Path(__file__).with_name('matrix_witness.json').read_text())[w]
 else:
  opt=[(0,[]) for _ in range(141)]
  for i in range(35,140):
   if opt[i][0]>opt[i+1][0]:opt[i+1]=opt[i]
   for n in (5,10,15,20):
    if i+n>140:continue
    val,cfg=meat(i,n,'fit')
    if cfg and val+opt[i][0]>opt[i+n][0]:opt[i+n]=(val+opt[i][0],opt[i][1]+[(i,n,cfg)])
  chosen=opt[-1][1]
 total=I(0);end=0
 for i,n,cfg in chosen:
  assert i>=end;end=i+n
  val,_=meat(i,n,'cert',cfg);total+=val
 print(w,'lower return times 1e12',int((total*10**12).a)-1,'bins',chosen,flush=True)
for w in ('2.309','4','6','8','10'):run(w)
print('seconds',round(monotonic()-start,2))
