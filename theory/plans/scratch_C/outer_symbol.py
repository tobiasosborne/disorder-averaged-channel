"""Infinite-square symbols by periodic quadrature. J=1; directional covariance in units v²/kappa⁴."""
import numpy as np

def bond_integral(size, z):
    x = 2*np.pi*(np.arange(size)+0.5)/size
    lx = 4*np.sin(x/2)**2
    # Analytic ky integral of 1/(z+lambda_x+lambda_y).
    a = z + lx
    return np.mean((8+4*np.cos(x))*lx/np.sqrt(a*(4+a)))

def clean_check(kappa, z, q):
    size = 128
    k = 2*np.pi*np.arange(size)/size
    gap = sum(term for term in [
        4*np.sin(q[0]/2)*np.sin(k[:, None]),
        4*np.sin(q[1]/2)*np.sin(k[None, :])])
    w = 2/kappa
    a = kappa+w*z
    # Stable 1-T for T = E_k[a²/(a²+gap²)].
    h = np.mean(gap**2/(a*a+gap**2))
    exact_inverse = z + a*h/((1-h)*w)
    lx, ly = 4*np.sin(q/2)**2
    lam = lx+ly
    m4 = 6*(lx*lx+ly*ly+4*lx*ly)
    target = -2*z*lam+(4*lam**2-m4)/2
    return (exact_inverse-z-lam)*kappa**2, target

for size in [32768, 65536]:
    base = bond_integral(size, 0)
    print(f'N={size} I(0)={base:.8f}')
    for z in [0.01, 0.001, 0.0001]:
        slope = ((base-bond_integral(size,z))/z -
                 (base-bond_integral(size,4*z))/(4*z))/np.log(4)
        print(f'  z={z:g} log slope={slope:.7f} target={12/(8*np.pi):.7f}')
for kappa in [16, 32, 64]:
    coeff, target = clean_check(kappa, 0.7, np.array([0.85, 1.25]))
    print(f'kappa={kappa} clean inverse coefficient={coeff:.6f} target={target:.6f}')
