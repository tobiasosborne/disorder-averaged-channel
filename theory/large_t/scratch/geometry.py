"""Path, Fourier, and energy saddle checks on square patches."""
import numpy as np
from scipy.linalg import eigh
from scipy.special import gammaln
from scipy.stats import qmc,norm

def modes_and_match():
    L=13
    # Open paths through nine sites, both from centre to the same endpoint.
    xy=[(6,6),(7,6),(8,6),(8,7),(7,7),(6,7),(6,8),(7,8),(8,8)]
    order=[0,5,6,7,4,1,2,3,8]
    ket=[x*L+y for x,y in xy]
    bra=[ket[i] for i in order]
    rng=np.random.default_rng(9523)
    steps=[np.r_[0,np.cumsum(rng.dirichlet(np.ones(9)))[:-1],1] for _ in range(2)]
    # Coefficients by endpoint jumps, independent check by overlap integrals.
    u=np.zeros((16,L*L))
    cuts=np.sort(np.r_[steps[0][1:-1],steps[1][1:-1]])
    edges=np.r_[0,cuts,1]
    d=np.zeros((17,L*L))
    for j,s in enumerate((edges[1:]+edges[:-1])/2):
        for sign,path,ts in zip([1,-1],[ket,bra],steps):
            d[j,path[np.searchsorted(ts[1:],s)]]+=sign
    u[:]=np.diff(d,axis=0)
    mean=np.diff(edges)@d
    total=np.diff(edges)@np.sum(d*d,axis=1)-mean@mean
    modesum=0
    # jump columns are sparse
    used=np.any(u!=0,axis=0)
    for start in range(1,131073,1024):
        n=np.arange(start,start+1024)[:,None]
        coeff=-np.sqrt(2)/(np.pi*n)*(np.sin(np.pi*n*cuts)@u[:,used])
        modesum+=np.sum(coeff**2)
        N=start+1023
        if N in [1024,8192,131072]:
            print('tail N, N*pi^2 tail, predicted',N,N*np.pi**2*(total-modesum),np.sum(u*u))
    # Match integral and first correction for two uniform occupation vectors.
    # Approach A: Gaussian tangent variable. B: direct Dirichlet pairs at moderate b.
    k=len(ket)
    z=norm.ppf(qmc.Sobol(k,scramble=True,seed=994).random_base2(18))
    S=np.maximum(z-z.mean(axis=1)[:,None],0).sum(axis=1)
    pairs=qmc.Sobol(2*k,scramble=True,seed=900).random_base2(18)
    a,c=np.split(-np.log(pairs),2,axis=1)
    d2=np.sum((a/a.sum(axis=1)[:,None]-c/c.sum(axis=1)[:,None])**2,axis=1)
    for b in [3,20,1e3,1e5,1e8]:
        ratio=np.maximum(1-S/np.sqrt(b),0)**(k-1)
        leading=np.exp(gammaln(k))*(2*np.pi/b)**((k-1)/2)/np.sqrt(k)
        print('match b ratio scaled slope predicted',b,ratio.mean(),(1-ratio.mean())*np.sqrt(b),
              (k-1)*np.sqrt(k*(k-1)/(2*np.pi)))
        if b<=20:
            # At small b importance sample the tangent integral on the simplex:
            # use the direct Dirichlet integral (plain tangent sampling is rare-event limited).
            print('direct paired Dirichlet / leading',np.exp(-b*d2/2).mean()/leading)

def energy():
    L=10; N=L**2
    sites=np.arange(N).reshape(L,L)
    A=np.zeros((N,N))
    for a,b in [(sites[1:],sites[:-1]),(sites[:,1:],sites[:,:-1])]:
        A[a,b]=A[b,a]=1
    rng=np.random.default_rng(415)
    u=np.repeat(np.exp(.55*rng.normal(size=(L,L//2))),2,axis=1).ravel()
    sign=np.tile((-1.)**((np.arange(L)+1)//2),L)
    V=(A@u)/u
    H=np.diag(V)-A
    e,U=eigh(H)
    i,j=0,np.argmin(abs(e-2))
    def hess(k):
        keep=np.arange(N)!=k
        B=U[:,k,None]*U[:,keep]
        return 2*(B/(e[k]-e[keep]))@B.T
    hessian=hess(j)-hess(i)
    w,W=eigh(hessian)
    print('saddle L energy gap eigenvalue separation density-gradient maximum',L,e[j]-e[i],
          np.min(abs(np.delete(e,j)-e[j])),np.max(abs(U[:,j]**2-U[:,i]**2)))
    print('Hessian null neg pos, min nonzero abs',np.sum(abs(w)<1e-8),np.sum(w< -1e-8),
          np.sum(w>1e-8),np.min(abs(w[abs(w)>1e-8])))
    k=np.argmax(abs(w))
    d=W[:,k]
    def gap(z):
        f=eigh(H+np.diag(z*d),eigvals_only=True)
        return f[j]-f[i]
    for step in [1e-2,1e-3,1e-4]:
        print('normal curvature step measured predicted',step,(gap(step)+gap(-step)-2*gap(0))/step**2,w[k])
    rand=2.309*rng.normal(size=N)
    E,Q=eigh(H+np.diag(rand))
    direction=rng.normal(size=N);direction/=np.linalg.norm(direction)
    def f(z):
        v=eigh(H+np.diag(rand+z*direction),eigvals_only=True)
        return v[60]-v[20]
    print('random HF directional derivative numeric analytic',(f(1e-5)-f(-1e-5))/2e-5,
          direction@(Q[:,60]**2-Q[:,20]**2))

if __name__=='__main__':
    modes_and_match()
    energy()
