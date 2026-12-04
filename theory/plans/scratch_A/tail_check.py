# Sanity check for PLAN_A: strong-disorder return loss of the 2D Gaussian Anderson model at long times.
# Compares sampling with (i) the resonant-pair integral of register AM-4 and (ii) its large-t asymptote
#   E L(t) ~ d eps [ sqrt(pi)/2 - cos(2Jt + pi/4) / (2 sqrt(Jt)) ],  eps = J/sigma, d = 4.
import numpy as np, sys, time
rng=np.random.default_rng(20261204)
n=9; N=n*n; c=(n//2)*n+n//2
A=np.zeros((N,N))
for i in range(n):
    for j in range(n):
        k=i*n+j
        if i+1<n: A[k,k+n]=A[k+n,k]=1
        if j+1<n: A[k,k+1]=A[k+1,k]=1
ts=np.array([1,2,3,4,5,6,8,10,12,16,20,30,50,100,200,400.])
z=np.linspace(-400,400,1600001); dz=z[1]-z[0]
for sigma,S in ((20.,30000),(40.,30000)):
    eps=1/sigma; acc=np.zeros(len(ts)); acc2=np.zeros(len(ts)); inf=0; inf2=0
    t0=time.time()
    for s in range(S):
        H=-A+np.diag(sigma*rng.standard_normal(N))
        E,V=np.linalg.eigh(H); w=V[c]**2
        amp=(w[None,:]*np.exp(-1j*np.outer(ts,E))).sum(1); L=1-np.abs(amp)**2
        acc+=L; acc2+=L*L; li=1-(w**2).sum(); inf+=li; inf2+=li*li
    m=acc/S; se=np.sqrt((acc2/S-m*m)/S); mi=inf/S; sei=np.sqrt((inf2/S-mi*mi)/S)
    print(f"sigma={sigma} eps={eps} samples={S} ({time.time()-t0:.0f}s)")
    print("   t   sampled      se     pair-integral  asymptote   (sampled-pair)/eps^2")
    for t,a,b in zip(ts,m,se):
        r=np.sqrt(1+z*z); pair=4*eps/np.sqrt(np.pi)*np.sum(np.sin(t*r)**2/r**2*np.exp(-eps**2*z*z))*dz
        asy=4*eps*(np.sqrt(np.pi)/2-np.cos(2*t+np.pi/4)/(2*np.sqrt(t)))
        print(f"{t:6.0f} {a:8.5f} {b:8.5f} {pair:10.5f} {asy:10.5f} {(a-pair)/eps**2:10.2f}")
    print(f"   inf {mi:8.5f} {sei:8.5f}   leading 2 sqrt(pi) eps = {2*np.sqrt(np.pi)*eps:.5f}   (inf-leading)/eps^2 = {(mi-2*np.sqrt(np.pi)*eps)/eps**2:.2f}")
