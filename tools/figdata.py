#!/usr/bin/env python3
"""Data for the paper's figures. Closed-form objects only (no disorder, no sampling):
  paper/data/bridge_F.dat      xi, F(sqrt3 xi/2)                      F = bridge-range law (dictionary)
  paper/data/spline_d<d>.dat   tau/sqrt(d), V_d(tau)/V_d(inf)         excursion volumes, by quadrature of the height kernel
  paper/data/kappa.dat         tau, kappa(tau), 2pi^2/(3tau^2), pi^2/(6(tau/2+a0+a1)^2)
The quadrature is a midpoint rule on a grid of spacing 1/N; its error is O(1/N) and is visible only
below the line width of the figures. These files are illustrations, not certificates."""
import numpy as np
from pathlib import Path
out = Path(__file__).resolve().parent.parent / "paper" / "data"
out.mkdir(parents=True, exist_ok=True)

def F(z):
    j = np.arange(-400, 401)[:, None]
    v = np.sum((1 - 4*j*j*z*z) * np.exp(-2*j*j*z*z), axis=0)
    return np.where(z < 0.2, 0.0, v)   # F(0.2) < 1e-20; the series cancels badly below

xi = np.linspace(0.02, 3.2, 400)
np.savetxt(out/"bridge_F.dat", np.c_[xi, np.clip(F(np.sqrt(3)*xi/2), 0, 1)], fmt="%.5f", header="xi F(sqrt3 xi/2)")

def V(d, tau, m=2000):
    """V_d(tau): volume of y_0=y_d=0, y_i>=0, |y_i-y_{i-1}|<=1, y_i+y_{i-1}<=tau.
    Midpoint grid of spacing 1/m; the kernel is applied through prefix sums."""
    ymax = min(tau, d/2 + 1.0)
    if ymax <= 0: return 0.0
    n = max(8, int(np.ceil(ymax*m))); dy = ymax/n
    y = (np.arange(n)+.5)*dy
    lo = np.clip(np.ceil((y-1)/dy-.5-1e-9).astype(int), 0, n)
    hi = np.clip(np.floor(np.minimum(y+1, tau-y)/dy-.5+1e-9).astype(int)+1, 0, n)
    hi = np.maximum(hi, lo)
    e = ((y <= 1) & (y <= tau)).astype(float)          # kernel from height 0
    v = e.copy()
    for _ in range(d-2):
        c = np.concatenate(([0.0], np.cumsum(v)))
        v = dy*(c[hi]-c[lo])
    return float(e @ v)*dy

assert abs(V(2, 0.5) - 0.5) < 2e-2 and abs(V(2, 3.0) - 1.0) < 2e-2
for d in (4, 8, 16, 32):
    vinf = V(d, 10.0*d)
    taus = np.linspace(0.0, 3.2*np.sqrt(d), 260)
    rows = [(t/np.sqrt(d), V(d, t)/vinf) for t in taus]
    np.savetxt(out/f"spline_d{d}.dat", np.array(rows), fmt="%.5f", header=f"tau/sqrt(d) V_d(tau)/V_d(inf), d={d}")
    # V_d(inf) = 2^d f_d(0)/d ; d=4: f_4(0)=1/3 -> 4/3
    print(d, "V_d(inf) =", round(vinf, 4))

def lam(tau, m=4000):
    """Top eigenvalue of the height kernel by power iteration on a midpoint grid of spacing 1/m,
    with the banded matrix applied through prefix sums."""
    n = int(np.ceil(tau*m)); dy = tau/n
    y = (np.arange(n)+.5)*dy
    lo = np.clip(np.ceil((y-1)/dy-.5-1e-9).astype(int), 0, n)
    hi = np.clip(np.floor(np.minimum(y+1, tau-y)/dy-.5+1e-9).astype(int)+1, 0, n)
    hi = np.maximum(hi, lo)
    f = np.ones(n); val = 0.0
    for it in range(200000):
        c = np.concatenate(([0.0], np.cumsum(f)))
        g = .5*dy*(c[hi]-c[lo])
        new = np.linalg.norm(g)/np.linalg.norm(f)
        f = g/np.linalg.norm(g)
        if abs(new-val) < 1e-13: break
        val = new
    return val

a0, a1 = 0.297952, 0.5
rows = []
for tau in np.r_[np.linspace(0.25, 1, 7), np.linspace(1.25, 12, 44), [16.0, 24.0]]:
    k = -np.log(lam(tau))
    rows.append((tau, k, 2*np.pi**2/(3*tau**2), np.pi**2/(6*(tau/2+a0+a1)**2)))
np.savetxt(out/"kappa.dat", np.array(rows), fmt="%.5f", header="tau kappa 2pi^2/(3tau^2) pi^2/(6(tau/2+a0+a1)^2)")
print("lambda(1) =", round(lam(1.0), 5), " 1/pi =", round(1/np.pi, 5))
for r in rows[::6]: print("tau=%.2f kappa=%.4f lead=%.4f refined=%.4f" % r)
