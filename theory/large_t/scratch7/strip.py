"""Marked finite-strip spectral experiment, energies in sigma units."""
import argparse
from pathlib import Path
import numpy as np
from scipy.special import expit

def rho(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)

def trial(rng,d,h,width,count):
    # One longitudinal buffer column on either end of the observation segment.
    m=(d+3)*width
    o=width+width//2
    x=o+d*width
    path=np.arange(o+width,x,width)
    keep=np.delete(np.arange(m),[o,x])
    A=(np.abs(np.subtract.outer(np.arange(m)//width,np.arange(m)//width))
       +np.abs(np.subtract.outer(np.arange(m)%width,np.arange(m)%width))==1)
    H=np.tile(-h*A.astype(float),(count,1,1))
    E=rng.normal(0,.8,count)
    v=rng.normal(size=(count,m))
    sel=rng.random((count,d-1))
    choose=rng.choice([-1,1],(count,d-1))
    u=np.where(sel<.20,rng.uniform(-h,h,sel.shape),
               choose*h**rng.random(sel.shape))
    v[:,path]=np.where(sel<.85,E[:,None]+u,v[:,path])
    dist=abs(v[:,path]-E[:,None])
    tilt=.15*rho(v[:,path])+.2*(dist<h)/(2*h)+.65*((dist>=h)&(dist<=1))/(2*np.maximum(dist,h)*np.log(1/h))
    likelihood=np.prod(rho(v[:,path])/tilt,axis=1)
    ix=np.arange(m)
    H[:,ix,ix]=v-E[:,None]
    rhs=h*A[keep][:,[o,x]].astype(float)
    W=np.linalg.solve(H[:,keep][:,:,keep],np.broadcast_to(rhs,(count,*rhs.shape)))
    eff=rhs.T@W
    g=eff[:,0,1]
    B=np.sum(W[:,:,0]*W[:,:,1],axis=1)
    C=1+np.sum(W[:,:,1]**2,axis=1)
    det=C*(1+(B/C)**2+np.sum((W[:,:,0]-(B/C)[:,None]*W[:,:,1])**2,axis=1))
    r=(-B+np.sqrt(det)*rng.standard_cauchy(count))/C
    H[:,o,o]=eff[:,0,0]+g*r
    H[:,x,x]=eff[:,1,1]+g/r
    weight=(np.pi*abs(g)/np.sqrt(det)*rho(E+H[:,o,o])*rho(E+H[:,x,x])
            *likelihood/(rho(E/.8)/.8))
    # Known marked state has eigenvalue zero. Remove it by a reflection.
    u=np.ones((count,m))
    u[:,x]=r
    u[:,keep]=W[:,:,0]+r[:,None]*W[:,:,1]
    u/=np.linalg.norm(u,axis=1)[:,None]
    b=u[:,o]*u[:,x]
    refl=u.copy()
    refl[:,o]+=1
    refl/=np.linalg.norm(refl,axis=1)[:,None]
    idx=np.delete(ix,o)
    basis=np.eye(m)[:,idx]-2*refl[:,:,None]*refl[:,None,idx]
    gaps,vec=np.linalg.eigh(basis.transpose(0,2,1)@H@basis)
    coeff=np.prod(basis[:,[o,x],:]@vec,axis=1)/b[:,None]
    loggap=np.log(h/np.maximum(abs(gaps),1.e-300))
    partner=coeff.argmin(axis=1)
    row=np.arange(count)
    return weight, loggap, coeff, partner, np.max(abs(np.sum(coeff,axis=1)+1)*abs(b))

def run(args):
    d,h,width=args.distance,1/args.sigma,args.width
    rng=np.random.default_rng(args.seed)
    grid=np.arange(-4,32.01,.1)
    blocks=[]
    vals=[]
    err=0
    for _ in range(args.blocks):
        w,y,c,k,e=trial(rng,d,h,width,args.batch)
        err=max(err,e)
        j=np.arange(len(w))
        gap=y[j,k]
        vals.append(np.array([gap,w]))
        response=np.stack([np.sum((-w[:,None]*c)*expit(2*(t-y))) for t in grid])
        blocks.append(np.r_[w.sum(),np.sum(w*w),np.sum(w*(abs(c[j,k]+1)+np.sum(abs(c),axis=1)-abs(c[j,k]))),response])
    outfile=Path(__file__).parent/f's{args.sigma}_d{d}_w{width}.npz'
    np.savez_compressed(outfile,grid=grid,blocks=blocks,pairs=vals,err=err)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name,val in [('sigma',21),('distance',4),('width',3),('batch',64),('blocks',64),('seed',9781)]:
        p.add_argument('--'+name,type=int,default=val)
    run(p.parse_args())
