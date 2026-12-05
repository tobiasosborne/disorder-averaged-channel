"""Sample the continuous-time quantum dwell operator at the launch on a 31^2 square."""
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.special import jv
from scipy.stats import poisson

def clean_abel(eta):
    def integrand(t):
        jj = jv(np.arange(11),2*t)
        p = jj[0]**2 + 2*(jj[1:]@jj[1:])
        return eta*np.exp(-eta*t)*(1-p*p)
    stop = 40/eta
    bounds = np.linspace(0,stop,int(np.ceil(stop/2))+1)
    return sum(quad(integrand,a,b,epsabs=1e-14,epsrel=1e-12)[0] for a,b in zip(bounds,bounds[1:]))

def main():
    sigma = 2.309
    side = 31
    rng = np.random.default_rng(4512)
    times = (1,10,100)
    r = 0.9217720862874706
    print('clean infinite Abel', [clean_abel(eta) for eta in (1,.1,.01)])
    print('localized reference worst levels', [int(poisson.ppf(.999,(sigma*t*r)**2))+1 for t in times])
    rows = []
    idx = np.arange(side**2).reshape(side,side)
    for k in range(32):
        H = np.diag(sigma*rng.normal(size=side**2))
        H[idx[:,1:],idx[:,:-1]] = H[idx[:,:-1],idx[:,1:]] = -1.
        H[idx[1:,:],idx[:-1,:]] = H[idx[:-1,:],idx[1:,:]] = -1.
        E,U = eigh(H,driver='evd')
        launch = U[side**2//2,:]
        dE = E[:,None]-E
        row = []
        for t in times:
            a = dE*(t/2)
            K = np.exp(1j*a)*np.sinc(a/np.pi)
            amp = launch*(K@(launch**2))
            row.extend([np.vdot(launch,amp).real, np.vdot(amp,amp).real])
        rows.append(row)
    samples = np.array(rows)
    for i,t in enumerate(times):
        mu, nu = samples[:,2*i:2*i+2].T
        print('t, dwell fraction (SE), raw, localized, mean-matched levels of occupation')
        print(t,mu.mean(),mu.std(ddof=1)/np.sqrt(len(mu)),(sigma*t)**2*nu.mean(),
              (sigma*t)**2*(nu.mean()-2*r*mu.mean()+r*r),(sigma*t)**2*(nu.mean()-mu.mean()**2))
    np.savetxt(__file__.replace('frame.py','frame.csv'),samples,delimiter=',',header='mu1,nu1,mu10,nu10,mu100,nu100')
if __name__ == '__main__':
    main()
