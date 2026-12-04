"""Finite-volume reference. Independent fields per volume and boundary condition."""
import numpy as np
from scipy.linalg import eigh
from scipy.fft import rfft2, irfft2

def run(L, n, periodic, sigma):
    grid = np.arange(L*L).reshape(L,L)
    H = np.zeros((L*L,L*L), order='F')
    for axis in (0,1):
        a,b = grid, np.roll(grid,1,axis)
        if not periodic:
            a,b = (np.swapaxes(h,0,axis)[1:] for h in (a,b))
        H[a,b]=H[b,a]=-1
    rng = np.random.default_rng([4729,L,int(periodic),round(sigma*1000)])
    dist=np.maximum.outer(np.abs(np.arange(L)-L//2),np.abs(np.arange(L)-L//2))
    ans=[]
    for i in range(n):
        np.fill_diagonal(H,rng.normal(scale=sigma,size=L*L))
        _,u=eigh(H,driver='evd',check_finite=False)
        u **= 2
        if periodic:
            # Translational average on a torus, summed one group of states at a time.
            ac=np.zeros((L,L//2+1))
            for j in range(0,L*L,64):
                f=rfft2(u[:,j:j+64].T.reshape(-1,L,L),axes=(-2,-1))
                ac+=(abs(f)**2).sum(axis=0)
            p=np.fft.fftshift(irfft2(ac,s=(L,L)))/(L*L)
        else:
            p=(u @ u[L*L//2,:]).reshape(L,L)
        ans.append([p[L//2,L//2], np.mean([p[L//2+1,L//2],p[L//2-1,L//2],p[L//2,L//2+1],p[L//2,L//2-1]]), p[dist>3].sum(),p[dist>10].sum()])
    a=np.array(ans)
    print(L,n,int(periodic),sigma,*a.mean(axis=0),*(a.std(axis=0,ddof=1)/np.sqrt(n)),flush=True)

if __name__=='__main__':
    import sys
    for sigma in (list(map(float,sys.argv[4:])) or [21,12,6,4,2.309]):
        run(int(sys.argv[1]),int(sys.argv[2]),bool(int(sys.argv[3])),sigma)
