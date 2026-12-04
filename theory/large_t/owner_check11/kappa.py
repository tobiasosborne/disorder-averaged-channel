"""Owner check (closed-form evaluation, no disorder): top eigenvalue rho(tau) of the kernel
(1/2) 1{|y-y'|<=1} 1{y+y'<=tau} on y,y'>=0, and kappa = -log rho, against 2 pi^2/(3 tau^2)."""
import numpy as np
def rho(tau, n=3000):
    ymax = tau                      # y+y'<=tau with y'>=0 forces y<=tau
    y = (np.arange(n)+.5)*ymax/n; dy = ymax/n
    K = .5*((abs(y[:,None]-y[None,:])<=1)&(y[:,None]+y[None,:]<=tau))*dy
    return np.linalg.eigvalsh(K)[-1]
for tau in [1,1.5,2,3,4,6,8,12,16,24,32]:
    r = rho(tau); k = -np.log(r)
    print(f"tau={tau:5.1f}  rho={r:.5f}  kappa={k:.5f}  2pi^2/(3tau^2)={2*np.pi**2/(3*tau**2):.5f}  ratio={k/(2*np.pi**2/(3*tau**2)):.3f}")
