"""Referee check (FLOATING, clean infinite-lattice Bloch calculation, no finite-system extrapolation in the
sense of rule 5: the lattice sum is periodised on a 1536 x 512 torus of cells and read only at M << n):
tail of the orthonormal basis of REPORT58 section 9A (lowest band at alpha=1/3, section P e_0/|P e_0|)
against the lower bound of (5.1)/(5B):  E_W(m) >= 2/(pi^2 (83 m)^2)  with E_W = (1/3) * tail beyond sup-distance m."""
import numpy as np
n=512
ks=np.arange(n)*2*np.pi/n
k1,k2=np.meshgrid(ks,ks,indexing='ij')
phi=2*np.pi/3
Kf=np.zeros((n,n,3,3),dtype=complex)
Kf[:,:,1,0]=-1;Kf[:,:,0,1]=-1;Kf[:,:,2,1]=-1;Kf[:,:,1,2]=-1
Kf[:,:,0,2]=-np.exp(-1j*k1);Kf[:,:,2,0]=-np.exp(1j*k1)
for r in range(3): Kf[:,:,r,r]=-2*np.cos(k2-phi*r)
w,v=np.linalg.eigh(Kf)
for band in range(3):
    u=v[:,:,:,band]                         # eigenvector, arbitrary phase
    f=u*np.conj(u[:,:,0:1])                 # = P e_0 (unnormalised)
    nrm=np.linalg.norm(f,axis=2,keepdims=True)
    f=f/np.maximum(nrm,1e-300)
    wr=np.fft.ifft2(f,axes=(0,1))           # w(cell m, x2, r): sum_k f e^{+i(k1 m + k2 x2)}/n^2
    mass=np.abs(wr)**2
    print("band",band,"norm of w:",mass.sum())
    idx=np.fft.fftfreq(n,1/n).astype(int)
    M1=idx[:,None,None]*3+np.arange(3)[None,None,:]      # x1 = 3m + r
    X2=idx[None,:,None]+0*M1
    sup=np.maximum(np.abs(M1),np.abs(X2))
    for M in [8,16,32,64,100]:
        tail=mass[sup>M].sum()
        print("   m=%4d  tail=%.3e   m^2*E_W=%.4e   lower bound of (5B) 2/(pi^2 83^2)=%.3e"%(M,tail,M*M*tail/3,2/(np.pi**2*83**2)))
