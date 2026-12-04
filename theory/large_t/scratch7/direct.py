"""Independent IID Gaussian check of the width-three, d=2 Abel calculation."""
import numpy as np
rng=np.random.default_rng(90072)
d=2
h=1/21
width=3
m=(d+3)*width
coords=np.array(np.unravel_index(np.arange(m),(d+3,width))).T
hop=-h*(abs(coords[:,None]-coords).sum(axis=2)==1)
o,x=4,10
rows=[]
for j in range(250):
    H=np.tile(hop,(256,1,1))
    H[:,np.arange(m),np.arange(m)]=rng.normal(size=(256,m))
    E,U=np.linalg.eigh(H)
    b=U[:,o]*U[:,x]
    gap=E[:,:,None]-E[:,None,:]
    cov=b[:,:,None]*b[:,None,:]
    rows.append([np.mean(np.sum(b*b,axis=1)),np.mean(np.sum(cov/(1+(np.exp(.448)*gap/h)**2),axis=(1,2)))])
a=np.array(rows)
q=a[:,1].mean()/a[:,0].mean()
print('N',len(a)*256,'plateau',a[:,0].mean(),'SE',a[:,0].std(ddof=1)/np.sqrt(len(a)),
      'fraction at log a=.448',q,'SE',(a[:,1]-q*a[:,0]).std(ddof=1)/np.sqrt(len(a))/a[:,0].mean())
