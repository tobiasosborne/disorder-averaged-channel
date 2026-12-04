"""Two-energy spectral averaging with the Gaussian mean integrated exactly."""
import numpy as np
from scipy.special import roots_legendre,erfcx
for n in (192,384,768,1536,3072):
    x,w=roots_legendre(n)
    t=x*np.pi/2
    r=np.tan(t)
    wt=w*np.pi/2
    for sigma in (21,12,6,4,2.309):
        h=1/sigma
        b=c=0
        for sl in np.array_split(np.arange(n),max(1,n//64)):
            u=r[sl,None]
            k=h/u
            g=h*k
            W=wt[sl,None]*(1+u*u)*wt[None,:]/(2*np.pi*np.sqrt(3))
            q0,q1=h*r,h/r+g
            var=((q0-q1)**2+(u-q0)**2+(u-q1)**2)/3
            b+=np.sum(W*np.exp(-var/2)*h*(1+r*r)/(1+r*r*(1+k*k)))
            q0,q1=g*(1+r),g*(1+1/r)
            var=((q0-q1)**2+(u-q0)**2+(u-q1)**2)/3
            c+=np.sum(W*np.exp(-var/2)*abs(g)*(1+r*r)/(1+r*r+k*k*(1+r)**2))
        f=h*np.sqrt(np.pi)/2*erfcx(h)
        print(n,sigma,f,b,c,1-4*f+24*(f-b)-12*c,f+6*(b-f),flush=True)
