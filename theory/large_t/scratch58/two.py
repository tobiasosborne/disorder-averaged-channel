# exploratory design. Second shell using conditional Cauchy-Schwarz on two pairs of directions.
from loan import *
def twostep(lam,b=.58,k=.013,wgt=.00015,delt=0,coef=.1829,sl=.76,s0=2/3,maxsup=1,fac=4,tail=0):
 s=s0
 a=coef*(b/D)**2
 u=np.maximum(0,(b**2-(lam*cut)**2))
 pp=-np.diff([1]+list(probs)+[0])
 ph=probs[np.searchsorted(cut,b/lam+1e-14)-1]
 if tail: ph=tail
 z0=np.r_[u,0]
 def tr(a1): return a*a1/(a+a1)
 yc=[]
 for zz in itertools.product(range(2),repeat=5):
  hwt=ph**sum(zz)*(1-ph)**(5-sum(zz))
  vz=[zz[0]+zz[1]+zz[2],zz[1]+zz[3]+zz[4],zz[2]+zz[3]+zz[4]] # fix motif below
  vz=[zz[0]+zz[1]+zz[2],zz[1]+zz[3]+zz[5] if False else zz[1]+zz[3]+zz[4],zz[2]+zz[3]+zz[4]]
  # actual d3 coordinates: (3,0),(2,1),(2,-1),(1,2),(0,1),(1,-2),(0,-1). last two (0,+-1) are first shell!
  if not hwt: continue
  os=np.array([0.]);wts=np.array([1.]);cnt=np.array([1])
  for v in vz:
   os=np.add.outer(os,tr(z0/fac)*(v==0)).ravel()
   wts=np.outer(wts,pp).ravel()
   cnt=np.add.outer(cnt,np.r_[cut>b/lam+1e-12,True]).ravel()
  X=tr((os[:,None]+z0[None,:])/cnt[:,None])*(np.r_[cut<=b/lam+1e-12,False])
  r=np.exp(-X/(2*lam**2))@pp
  yc.append(hwt*((r*r)@wts))
 g=D-b-(1+sqrt(3))*expm1(k)-delt
 Kc=(2*D*sl/g)**s*(1/tanh(.5*(k-wgt/s)))**(2-s)
 B=b/lam
 bad=np.exp(-B**2/2)/(B*sqrt(2*pi))*(B**s*(2.55+(2/3)/B**2*(1.275+3.3))+ (1+(1+1/B**2)**(1/3))/B**s)
 return Kc*lam**s*bad*sum(yc)**2,Kc,sum(yc)
if __name__=='__main__':
 for b in [.54,.55,.56,.57,.58,.59,.60]:
  k=.24*(D-b)
  for fac in [4,2,1]:
   print(b,fac,twostep(.2,b,k,.00015,fac=fac))
