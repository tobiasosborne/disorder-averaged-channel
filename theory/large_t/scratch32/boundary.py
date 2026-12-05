"""REPORT27 (13) and static range transfer, adapted from REVIEW27 plateau.py."""
import argparse
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ndtr


def rho(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)


def mass(lo, hi):
    return np.where(lo > 0, ndtr(-lo)-ndtr(-hi), ndtr(hi)-ndtr(lo))


def kill(y):
    return np.exp(-np.exp(2*y)/2)


def grid(step, radius, depth):
    r0 = np.arange(-round(radius/step), round(radius/step)+1)*step
    r = np.tile(r0, 2)
    x = np.repeat([-1., 1.], len(r0))*np.exp(r)
    inv = np.arange(len(r)).reshape(2, -1)[:, ::-1].ravel()
    y = np.arange(-round(depth/step), round(16/step)+1)*step
    ix = np.arange(len(r))
    shift = np.rint(r/step).astype(int)
    height = np.arange(len(y))
    common = ix[:, None]
    move = shift[:, None]+height
    back = height-shift[:, None]
    def shifted(array, delta, low=0.):
        index = move if delta == 1 else back
        return np.where(index < 0, low,
                        np.where(index >= len(y), 0.,
                                 array[common, np.clip(index, 0, len(y)-1)]))
    return r, x, inv, y, shifted


def perron(kernel):
    g = np.ones(len(kernel))
    for _ in range(300):
        v = kernel @ g
        norm = np.linalg.norm(v)
        v /= norm
        if np.max(abs(v-g)) < 3e-15:
            return norm, v
        g = v
    raise RuntimeError("Perron power iteration did not converge")


def run(cfg):
    h = cfg.h
    step = cfg.step
    r, x, inv, y, shift = grid(step, cfg.radius, cfg.depth)
    half = step/2
    xp, xm = np.maximum(x*np.exp(half), x*np.exp(-half)), np.minimum(x*np.exp(half), x*np.exp(-half))
    row_exp = np.exp(-r/2)
    radial = y[None, :]+np.logaddexp(0., 2*r[:, None])/2
    k = kill(radial)

    def transfer(E):
        center = E+h/x
        K = mass(center[:, None]+h*xm, center[:, None]+h*xp)
        K *= row_exp[:, None]*row_exp[None, :]
        return (K+K[np.ix_(inv, inv)].T)/2

    def tests(E):
        # For each shift bin, store the Laplace transform in the column norm.
        center = E+h*x
        lead = mass(center[:, None]+h/xp, center[:, None]+h/xm)
        active = np.ones((len(r), len(y)))/len(r)
        prob = np.full(len(r), 1/len(r))
        weight = np.exp(-2*np.exp(2*(y[None, :]+r[:, None])))
        lead_t = lead.T.copy()
        lead_updates = cfg.lead
        if cfg.dirichlet:
            prob = mass(E+h/xp, E+h/xm)
            active = prob[:, None]*weight
            lead_updates -= 1
        for _ in range(lead_updates):
            prob = lead_t @ prob
            active = weight*shift(lead_t @ active, 1, prob[:, None])
        left = (
            np.exp(r[:, None]/2+y[None, :])/np.sqrt(np.pi)
            * k*np.exp(-np.exp(2*y))
            * (rho(E+h*x[:, None]+h*x) @ active)
        )
        right = shift(left[inv], 1)
        return left, right, np.sum(prob)

    raw = transfer(0.)
    beta, g = perron(raw)
    dt = cfg.delta
    v = 2*np.log(perron(np.exp(dt*r[:, None])*raw)[0]/beta)/dt**2
    kappa = -2*np.log(perron(transfer(dt))[0]/beta)/dt**2
    P = (raw/beta)*g[None, :]/g[:, None]
    drift = r+P@np.logaddexp(0., 2*r)/2-np.logaddexp(0., 2*r)/2
    pi = g*g[inv]
    Z = pi.sum()*step
    corr = np.linalg.solve(np.eye(len(r))-P+pi[None, :]/pi.sum(), drift)

    def advance(K, A, number):
        for _ in range(number):
            A = k*shift(K@(k*A), 1)
        return A

    left, right, mass0 = tests(0.)
    H = g[:, None]*np.maximum(-radial-corr[:, None], 0.)
    print(f"beta={beta:.10f} v={v:.8f} kappa={kappa:.8f} lead mass={mass0:.9f}", flush=True)
    nprev = 0
    for count in (96, 256, 512, 1024, 2048, 4096, 8192):
        if count > cfg.hmax:
            break
        H = advance(raw/beta, H, count-nprev)
        nprev = count
        b = np.sum(left*H)*step**2
        constant = 8*np.pi*h*b*b/((1-beta)*v**1.5*np.sqrt(kappa)*Z)
        print(f"boundary iterates={count} pairing={b:.9g} c={constant:.9g}", flush=True)

    # Integrate the exact finite-distance site transfer in energy, then sum landings.
    # No large-distance heat kernel or H enters this part.
    distances = cfg.dist
    nodes, weights = leggauss(cfg.order)
    xmax = cfg.xmax
    es = xmax/2*(nodes+1)
    ws = xmax*weights
    for d in distances:
        m = d-1
        total = 0.
        for value, weight in zip(es, ws):
            E = value/np.sqrt(m)
            K = transfer(E)
            L, R, _ = tests(E)
            Q = advance(K/beta, R, m)
            s = 0.
            for j in range(cfg.land):
                s += beta**j*np.sum(L*Q)*step**2
                if j+1 < cfg.land:
                    Q = advance(K/beta, Q, 1)
            total += weight*s
        print(f"distance={d} d^2 Q_d/beta^(d-1)={4*np.pi*h*d*d/np.sqrt(m)*total:.9g}", flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--h', type=float, default=1000/2309)
    p.add_argument('--step', type=float, default=.125)
    p.add_argument('--radius', type=float, default=9.)
    p.add_argument('--depth', type=float, default=40.)
    p.add_argument('--xmax', type=float, default=9.)
    p.add_argument('--order', type=int, default=10)
    p.add_argument('--lead', type=int, default=64)
    p.add_argument('--dirichlet', action='store_true')
    p.add_argument('--land', type=int, default=48)
    p.add_argument('--delta', type=float, default=.002)
    p.add_argument('--hmax', type=int, default=480)
    p.add_argument('--dist', type=int, nargs='*', default=[32, 72, 144])
    run(p.parse_args())
