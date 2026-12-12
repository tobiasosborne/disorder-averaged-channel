"""Referee check of REPORT59 Section 13 (small flux). FLOATING POINT; decides nothing.
Fibre of 4+K0 at momentum k' = theta - kappa sqrt(theta) in the horizontal gauge:
   (h u)(y) = 2u(y)-u(y+1)-u(y-1) + (2-2cos(k'+theta y)) u(y),   y>=0 (wall) or y in Z (plane, kappa=0).
Reported: wall eigenvalue/theta in [2.40,2.56], dE/dk'/sqrt(theta) in [.8,3.2], mass at z<=10 > .9,
mass at z<=.1 < .34 (z = sqrt(theta)(y+1)); plane fibre has spectrum at theta and 3 theta and none in
[1.01,2.95] theta.  Also the exact closed-form residual of the trial z exp(-.9 z^2/2) at kappa=1/4.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from fractions import Fraction as Q
import math
print("FLOATING POINT; decides nothing")
for theta in (1e-3, 1e-4, 1e-5, 1e-6):
    l = math.sqrt(theta)
    out = []
    for kappa in (0.249, 0.25, 0.251):
        N = int(14 / l)
        y = np.arange(N)
        kp = theta - kappa * l
        d = 2 + (2 - 2 * np.cos(kp + theta * y))
        w, v = eigh_tridiagonal(d, -np.ones(N - 1), select='i', select_range=(0, 1))
        u = v[:, 0]
        vel = np.sum(u * u * 2 * np.sin(kp + theta * y))
        z = l * (y + 1)
        out.append((kappa, w[0] / theta, w[1] / theta, vel / l, np.sum(u[z <= 10] ** 2), np.sum(u[z <= .1] ** 2)))
    # plane fibre at kappa=0 : symmetric window of sites around the potential minimum
    N = int(28 / l); y = np.arange(-N // 2, N // 2)
    d = 2 + (2 - 2 * np.cos(theta + theta * y))
    wp = eigh_tridiagonal(d, -np.ones(len(y) - 1), select='i', select_range=(0, 2), eigvals_only=True)
    print(" theta=%g: plane fibre levels/theta = %s" % (theta, np.round(wp / theta, 5)))
    for o in out:
        print("   kappa=%.3f: wall E/theta=%.5f (next %.4f)  v/sqrt(theta)=%.5f  mass(z<=10)=%.6f  mass(z<=.1)=%.6f" % o)
# continuum residual of the trial at kappa=1/4, target 2.48 (closed form, pi bracketed)
a = .9; c1 = 3 * a + 1 / 16 - 2.48; A1 = 1 - a * a
for pi in (3.14159, 3.14160):
    m1 = 2 / math.sqrt(pi * a); m2 = 3 / (2 * a); m3 = 2 * m1 / a; m4 = 15 / (4 * a * a)
    res2 = c1 ** 2 + (.25 + 2 * c1 * A1) * m2 + A1 ** 2 * m4 - c1 * m1 - A1 * m3
    print(" trial residual^2 with pi=%.5f: %.7f  (claimed < .067^2 = %.7f); 2(m1-.251) = %.5f" % (pi, res2, .067 ** 2, 2 * (m1 - .251)))
print(" .071/.47 = %.5f ; sqrt(2-2sqrt(1-(.071/.47)^2)) = %.5f ; 1.86-.153*6.4 = %.4f ; sqrt(1.68)/10+.153 = %.4f"
      % (.071 / .47, math.sqrt(2 - 2 * math.sqrt(1 - (.071 / .47) ** 2)), 1.86 - .153 * 6.4, math.sqrt(1.68) / 10 + .153))
