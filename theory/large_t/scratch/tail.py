"""Tilt the position basis to resolve exponentially small physical probabilities."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammaln, jv
from sys import argv

def halfspace(m,delta,sigma,samples,buffer=10,y_extra=12):
    rng=np.random.default_rng(7461+m)
    t=np.sqrt(m*delta)
    kappa=np.arcsinh(m/(2*t))
    Y=int(np.ceil(2*t))+y_extra
    nx,ny=m+2*buffer+1,2*Y+1
    def band(n,upper,lower):
        return sparse.diags([np.full(n-1,upper),np.full(n-1,lower)],[1,-1],format='csr')
    # Remove i^x, multiply by exp(kappa*x), and subtract the growth bound.
    H=sparse.kronsum(band(ny,1j*t,1j*t),band(nx,-t*np.exp(-kappa),t*np.exp(kappa)),format='csr')
    start=np.zeros(nx*ny,dtype=complex)
    start[buffer*ny+Y]=1
    scale=np.exp(2*(m-kappa*m-m*np.log(t)+gammaln(m+1)))
    out=[]
    for _ in range(samples):
        v=sigma*rng.normal(size=nx*ny)
        H.setdiag(-m-1j*t*v)
        psi=expm_multiply(H,start,traceA=-m*len(start)-1j*t*v.sum()).reshape(nx,ny)
        weights=np.sum(abs(psi[m+buffer:])**2,axis=1)
        out.append(scale*np.dot(weights,np.exp(-2*kappa*np.arange(len(weights)))))
    print('m delta sigma samples yhalf buffer ratio se:',m,delta,sigma,samples,Y,buffer,
          np.mean(out),np.std(out,ddof=1)/np.sqrt(samples) if samples>1 else 0,flush=True)

def limiting(delta,sigma,n=160000):
    rng=np.random.default_rng(471)
    lam=sigma**2*delta
    jumps=rng.poisson(lam,n)
    values=np.ones(n)
    for k in range(1,np.max(jumps)+1):
        mask=jumps==k
        widths=rng.dirichlet(np.ones(k+1),mask.sum())
        energies=-2*np.cos(2*np.pi*rng.random(widths.shape))
        variance=(widths*energies**2).sum(axis=1)-(widths*energies).sum(axis=1)**2
        values[mask]=np.exp(-delta*variance)
    pref=np.exp(-2*delta-lam)
    print('limit delta sigma ratio se:',delta,sigma,pref*values.mean(),
          pref*values.std()/np.sqrt(n),flush=True)

if __name__=='__main__':
    if len(argv)>1:
        m,d,s,n=argv[1:5]
        halfspace(int(m),float(d),float(s),int(n),*(int(a) for a in argv[5:]))
    else:
        for delta in [.04,.15,.4]:
            limiting(delta,2.309)
            for m,N in [(16,96),(32,64),(64,48),(128,32)]:
                halfspace(m,delta,2.309,N)
        for m in [16,64,128]:
            halfspace(m,.4,0,1)
            t=np.sqrt(m*.4)
            # scipy's Bessel evaluation at these orders is above underflow.
            a=np.arange(m,m+12)
            print('clean analytic ratio',np.sum((jv(a,2*t)*np.exp(gammaln(m+1)-m*np.log(t)))**2),flush=True)
