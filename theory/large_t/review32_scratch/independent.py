"""Unweighted forward histogram for the chain. No project solver imports."""
import sys
import numpy as np
from scipy.special import ndtr, voigt_profile, roots_legendre
H=1000/2309
SCALE=1.308637871050
XI=(.8,1.22348801972478)
def gauss_cells(lower,upper):
    return np.where(lower>0,ndtr(-lower)-ndtr(-upper),ndtr(upper)-ndtr(lower))

def estimate(d,e,xi,step):
    # Cell centres of the signed residual are staggered relative to the y grid.
    # asinh state grid has a true origin, and uses the same states at both widths.
    r=(np.arange(-round(12/step),round(12/step))+.5)*step
    residual=np.r_[np.exp(r),-np.exp(r)]
    cell=np.stack((residual*np.exp(-step/2),residual*np.exp(step/2)))
    na=int(np.ceil(13/step))
    x=np.sinh(np.arange(-na,na+1)*step)
    dy=step/2
    y=np.arange(np.ceil((3.9*SCALE*np.sqrt(d)/2+12)/dy)+1)*dy
    lo=e+H*(x[:,None]+cell.min(axis=0))
    hi=e+H*(x[:,None]+cell.max(axis=0))
    transition=gauss_cells(lo,hi)
    u=np.exp(2*y[:,None])
    eta=H/2*np.exp(-xi*SCALE*np.sqrt(d)) if xi else 0
    den=residual**2+(eta/H*u)**2
    new_x=np.arcsinh(residual/den)/step+na
    new_y=.5*np.log1p(u/den)/dy
    ix=np.clip(new_x.astype(int),0,len(x)-2)
    iy=np.clip(new_y.astype(int),0,len(y)-2)
    ax=np.clip(new_x-ix,0,1)
    ay=np.clip(new_y-iy,0,1)
    destinations=[]
    for j in (0,1):
        for i in (0,1):
            targets=((iy+j)*len(x)+ix+i).ravel()
            weights=((ay if j else 1-ay)*(ax if i else 1-ax)*(new_y<=len(y)-1)).ravel()
            destinations.append((targets,weights))
    def push(p):
        q=(p@transition).ravel()
        return sum(np.bincount(k,weights=w*q,minlength=p.size) for k,w in destinations).reshape(p.shape)
    p=np.zeros((len(y),len(x)))
    p[0,na]=1.
    for _ in range(110):
        p=push(p)
    lead=p.copy()
    surv=-np.expm1(-2*y[:,None])
    for _ in range(d-1):
        p=push(surv*p)
    if step < .19 or 'grouped' in sys.argv:
        return terminal_group(e,eta,y,x,p,lead), lead.sum()
    ly,lx=np.where(lead>1e-15)
    lp=lead[ly,lx]
    finalmass=p.sum()
    result=0
    for j,yval in enumerate(y):
        live=p[j]>finalmass*1e-15
        if not live.any(): continue
        den=np.exp(2*yval)+np.expm1(2*y[ly])
        loc=e+H*(x[lx,None]+x[live][None,:])
        density=voigt_profile(loc,1.,eta*den[:,None]) if eta else np.exp(-.5*loc*loc)/np.sqrt(2*np.pi)
        result+=((lp*np.expm1(2*yval)/den)@density)@p[j,live]
    return result,lead.sum()

def terminal_group(e,eta,y,x,p,lead):
    # Contract by height pair first. Chebyshev roots on linear-width octaves.
    # The direct per-atom implementation above is retained for comparison.
    p=np.where(p>p.sum()*1e-15,p,0.)
    lead=np.where(lead>1e-15,lead,0.)
    left=np.any(lead,axis=1)
    right=np.any(p,axis=1)
    lead=lead[left]
    p=p[right]
    u=np.exp(2*y[right,None])
    den=u+np.expm1(2*y[None,left])
    ratio=(u-1)/den
    loc=e+H*(x[:,None]+x)
    if eta==0.:
        gaussian=np.exp(-.5*loc**2)/np.sqrt(2*np.pi)
        return np.sum((ratio@lead)*(p@gaussian))
    width=eta*den
    levels=np.maximum(-4,np.floor(np.log2(width)).astype(int))
    result=0.
    ts=np.cos(np.pi*(np.arange(12)+.5)/12)
    for level in np.unique(levels):
        iy,il=np.where(levels==level)
        used,rows=np.unique(iy,return_inverse=True)
        a=2.**level if level>-4 else 0.
        b=2.**(level+1)
        nodes=(a+b+(b-a)*ts)/2
        for j,gamma in enumerate(nodes):
            w=ratio[iy,il].copy()
            for k,other in enumerate(nodes):
                if k!=j: w*=(width[iy,il]-other)/(gamma-other)
            mix=np.zeros((len(used),len(lead)))
            mix[rows,il]=w
            result+=np.sum((mix@lead)*(p[used]@voigt_profile(loc,1.,gamma)))
    return result

def run(d,step,order):
    z,w=roots_legendre(order)
    cap=8/np.sqrt(.22611*(d-1))
    vals=[]
    for xi in (0,*XI):
        data=[estimate(d,e,xi,step) for e in cap*(1+z)/2]
        vals.append(cap*w@np.array(data)[:,0])
        print('d step order xi integral min_lead_mass',d,step,order,xi,vals[-1],min(a[1] for a in data),flush=True)
    print('fractions',d,step,order,np.array(vals[1:])/vals[0],flush=True)

if __name__=='__main__':
    run(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
