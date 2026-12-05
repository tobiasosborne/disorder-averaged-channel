"""Independent exact short-interval identities and deterministic scalar checks."""
from fractions import Fraction as Q
from itertools import product

import mpmath as mp
import sympy as sp

mp.mp.dps = 40


def cut_checks():
    count = 0
    for steps in product([Q(1, 3), Q(1), Q(2)], repeat=5):
        h = [Q(1)]
        for step in steps:
            h.append(h[-1] * step)
        old_range = max(h) / min(h)
        total = sum(v*v for v in h[:-1])
        qfactor = h[-1]
        cut_sum = 0
        for cut in range(5):
            moved = [v / h[cut] for v in h[cut:-1]]
            moved += [qfactor * v / h[cut] for v in h[:cut+1]]
            direct = qfactor / sum(v*v for v in moved)
            p = h[cut]**2 / total
            a = sum(v*v for v in h[:cut]) / total
            assert direct == qfactor*p/(1-a+qfactor**2*(a+p))
            new_range = max(moved) / min(moved)
            factor = max(qfactor, 1/qfactor)
            assert old_range/factor <= new_range <= old_range*factor
            cut_sum += direct
            count += 1
        if qfactor == 1:
            assert Q(1, 2) <= cut_sum <= 1
    assert sum(t/(1+t) for t in (Q(1, 2), Q(1, 2))) == Q(2, 3)
    assert sum(t/(1+t) for t in (Q(4, 5), Q(1, 5))) == Q(11, 18)
    print(f"{count} exact cyclic-cut and range checks")


def determinant_checks():
    h = sp.Rational(3, 11)
    E = sp.Rational(2, 13)
    eta = sp.Rational(2, 17)
    pot = [sp.Rational(x, 19) for x in [-5, 3, 8, 2, -11, 4, -7, 9]]
    chain = sp.diag(*pot)
    for i in range(len(pot)-1):
        chain[i, i+1] = chain[i+1, i] = -h

    def resolvent(mat, z):
        return (mat - z * sp.eye(mat.rows)).inv()

    def cofactors(z):
        left = resolvent(chain[:1, :1], z)
        right = resolvent(chain[6:, 6:], z)
        a_l = h*h*left[0, 0]
        a_r = h*h*right[0, 0]
        beta_l = h*h*(left[:, 0].H * left[:, 0])[0]
        beta_r = h*h*(right[:, 0].H * right[:, 0])[0]
        adjusted = chain[1:5, 1:5] - z*sp.eye(4)
        adjusted[0, 0] -= a_l
        d = [sp.Integer(1)]
        for k in range(1, 5):
            d.append(sp.cancel(adjusted[:k, :k].det() / h**k))
        c = sp.cancel(z + a_r + h*d[-2]/d[-1])
        norm = sum(v*sp.conjugate(v) for v in d) + beta_l + beta_r*d[-1]*sp.conjugate(d[-1])
        return adjusted, d, c, sp.simplify(norm)

    x = sp.symbols("x", real=True)
    _, dreal, center, normreal = cofactors(x)
    assert sp.cancel(sp.diff(center, x) * dreal[-1]**2 - normreal) == 0
    z = E + sp.I*eta
    adjusted, d, center, normcomplex = cofactors(z)
    assert sp.simplify(abs(d[-1])**2*sp.im(center)/eta-normcomplex) == 0
    assert sp.simplify(resolvent(chain, z)[1, 5]*d[-1]*(pot[5]-center)-1) == 0
    count = 0
    for end in range(1, adjusted.rows + 1):
        block = adjusted[:end, :end]
        inv = block.inv()
        for start in range(1, end + 1):
            suffix = block[start:, start:]
            expect = suffix.det()/h**(end-start)
            assert sp.cancel(expect-h*d[end]*inv[0, start-1]) == 0
            count += 1
    print(f"Exact derivative, two-lead Ward/cofactor and {count} suffix minors")


def scalar_checks():
    def cdf(x):
        return mp.fsum((1-4*k**2*x**2)*mp.exp(-2*k**2*x**2) for k in range(-20, 21))

    median = mp.findroot(lambda x: cdf(x)-mp.mpf(".5"), [1, mp.mpf("1.5")])
    print("bridge median and joint scaling:", float(median), float(2*median/mp.sqrt(3)))
    for w, scale in (("2.309", "1.309"), ("6", "2.292"), ("12", "3.056")):
        h = 1/mp.mpf(w)
        s = mp.mpf(".1")
        a_s = h**s * 2**(-s/2) * mp.gamma((1-s)/2)/mp.sqrt(mp.pi)
        eta = h/2 * mp.exp(-3*mp.mpf(scale)/4)
        tail = 400 * (9*mp.sqrt(2)/200)**18 / (mp.pi*eta)
        print(f"disorder {w}: a_.1={float(a_s):.12f}, tail={float(tail):.12g}")
        assert a_s < 1 and tail < mp.mpf("9e-18")
    for ell in (4, 8, 16, 32):
        h = mp.exp(-ell)
        z = h*h
        L_e = ell + (mp.log(2)-mp.euler)/2
        Z = mp.besselk(0, z)
        theta = mp.diff(lambda t: mp.besselk(t/2, z), 0, 2) / Z
        assert abs(Z-2*L_e) <= z/2
        print(f"ell={ell}: reference variance minus L_e^2/3={float(theta-L_e**2/3):.12f}")


if __name__ == "__main__":
    cut_checks()
    determinant_checks()
    scalar_checks()
