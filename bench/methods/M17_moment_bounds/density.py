"""Optional Wegner-constrained DOS moment dual."""
from math import cos, pi

from flint import arb
import numpy as np

from moments import cheb_y, integrate
from scalar import cheb_values, solve_lp


def positive_chord(a, b):
    """Integral of the positive part of a chord on a unit interval."""
    a, b = min(a, b), max(a, b)
    if a >= 0:
        return (a+b)/2
    if b <= 0:
        return arb(0)
    return b*b/(2*(b-a))


def density_bound(moments, z, cap, panels=1536):
    """Enclose the DOS cosine integral when the density of |E|/a is <= cap."""
    n = len(moments)-1
    cm = [integrate(p, moments) for p in cheb_y(n)]
    theta = np.linspace(0, pi/2, 769)
    limits = float(cap)*(np.cos(theta[:-1])-np.cos(theta[1:]))
    mid = (theta[1:]+theta[:-1])/2
    eq = cheb_values(mid, n)
    objective = np.cos(float(z)*np.cos(mid))
    ball_z = arb(z)
    step = arb.pi()/(2*panels)
    trig = []
    for i in range(panels+1):
        a = i*step
        sin_a, cos_a = a.sin_cos()
        trig.append((sin_a, (ball_z*cos_a).cos(), [(2*k*a).cos() for k in range(n+1)]))
    bounds = []
    for sign in (-1, 1):
        lp = solve_lp(-sign*objective, A_eq=eq, b_eq=[float(v) for v in cm],
                     bounds=np.c_[np.zeros(len(mid)), limits], method="highs-ds")
        # Constant duals remain useful if the numerical polynomial has large
        # curvature or the discretized capacity problem is infeasible.
        candidates = [[arb(0)]*(n+1), [arb(cos(pi/float(cap)))]+[arb(0)]*n]
        if lp.success:
            candidates.append([arb(float(v)) for v in -lp.eqlin.marginals])
        upper = arb(1)
        for p in candidates:
            second = ball_z+ball_z**2+sum((2*k)**2*abs(v) for k,v in enumerate(p))
            chord_error = second*step**2/8
            residual = [(sign*f-sum(v*c for v,c in zip(p,basis))+chord_error).upper()
                        for _,f,basis in trig]
            integral = sum(trig[i+1][0].upper()*positive_chord(residual[i], residual[i+1])
                           for i in range(panels))*step
            dual = (sum(c*arb(m) for c,m in zip(p,cm))+arb(cap)*integral).upper()
            upper = min(upper, dual)
        bounds.append(upper)
    return -bounds[0], bounds[1]
