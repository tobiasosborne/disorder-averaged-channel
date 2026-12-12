"""Referee's independent exact check of REPORT59 10A (finite benchmark theorem).

Independent of the author's packet.py in three respects:
  * numbers are stored as p + q*sqrt(-3) with integer p, q (author: a + b*omega),
    after multiplying the packet by 2;
  * the hopping matrix is applied in the Landau gauge from its definition
    <x+e1|A|x> = 1, <x+e2|A|x> = exp(2 pi i x1/3), adjoint entries conjugate;
  * positivity of the lower-bound polynomial is checked by monotone splitting on a
    rational grid (p = p_plus - p_minus, both nondecreasing on u >= 0), not by
    Bernstein coefficients.
Everything is exact integer / rational arithmetic.  Usage:
    python3 ref10_exact.py            (patch radius 26 and a half-plane box)
"""
from fractions import Fraction as Q
from math import factorial, isqrt
import sys

# ---- numbers p + q*s, s = sqrt(-3); omega = (-1 + s)/2 -----------------------
def mul(a, b):
    return (a[0]*b[0] - 3*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def cj(a):
    return (a[0], -a[1])
# 2*omega^k as p + q s :  2, -1+s, -1-s   (keep a factor 2, removed at the end)
OM2 = [(2, 0), (-1, 1), (-1, -1)]

row0 = [43, 21, -17, -37, -19, 9, 19, 11, -1]
row1 = [(19, 13), (-1, 10), (5, -11), (-17, -11), (-3, -6), (-6, 9), (11, 7), (6, 2), (3, -5)]
# amplitude a + b*omega = ((2a - b) + b s)/2 ; store twice the amplitude
psi = {}
for x in range(-8, 9):
    psi[(x, 0)] = (2*row0[abs(x)], 0)
    a, b = row1[abs(x)]
    psi[(x, 1)] = (2*a - b, b)
norm2_times4 = sum(mul(z, cj(z))[0] for z in psi.values())
assert norm2_times4 == 4*9986, norm2_times4

def apply_A(vec, xmin, xmax, ymax):
    """one application of A_phi restricted to [xmin,xmax] x [0,ymax]; result carries an
    extra factor 2 (because OM2 = 2*omega^k), tracked by the caller."""
    out = {}
    for (x, y), z in vec.items():
        if x + 1 <= xmax:
            k = (x+1, y); w = out.get(k, (0, 0)); out[k] = (w[0] + 2*z[0], w[1] + 2*z[1])
        if x - 1 >= xmin:
            k = (x-1, y); w = out.get(k, (0, 0)); out[k] = (w[0] + 2*z[0], w[1] + 2*z[1])
        if y + 1 <= ymax:      # <x+e2|A|x> = omega^{x1}
            t = mul(z, OM2[x % 3]); k = (x, y+1); w = out.get(k, (0, 0)); out[k] = (w[0]+t[0], w[1]+t[1])
        if y - 1 >= 0:         # <x-e2|A|x> = conj(omega^{x1})
            t = mul(z, OM2[(-x) % 3]); k = (x, y-1); w = out.get(k, (0, 0)); out[k] = (w[0]+t[0], w[1]+t[1])
    return out

def clean_coefficients(N, xmin, xmax, ymax):
    """d0(u) = sum_k (R_k + S_k sqrt3) u^k for the clean operator K0 = -A:
       exp(-iuK0) psi = sum_n (iu)^n A^n psi / n!."""
    a = [psi]
    for _ in range(N):
        a.append(apply_A(a[-1], xmin, xmax, ymax))
    # a[n] = 2^n * 2 * A^n psi_unnormalised
    R = [Q(0)]*(N+1); S = [Q(0)]*(N+1)
    for m in range(N+1):
        for n in range(m, N+1-m):      # (n,m) term is the complex conjugate of the (m,n) term
            # <a_m, X a_n>
            p = q = 0
            am, an = a[m], a[n]
            small, big = (am, an) if len(am) <= len(an) else (an, am)
            for key in small:
                if key[0] and key in big:
                    t = mul(cj(am[key]), an[key])
                    p += key[0]*t[0]; q += key[0]*t[1]
            den = Q(1 if m == n else 2, factorial(m)*factorial(n)*norm2_times4 * 2**(m+n))
            # i^(n-m) (p + q s) with s = i sqrt3: real part
            e = (n - m) % 4
            # (p + i q sqrt3) * i^e
            if e == 0:   R[m+n] += p*den
            elif e == 1: S[m+n] += -q*den        # i*(p + i q r3) = -q r3 + i p
            elif e == 2: R[m+n] += -p*den
            else:        S[m+n] += q*den         # -i*(p + i q r3) = q r3 - i p
    return R, S

def lower_poly(R, S, N, lam2_coeff, tmax):
    """rational lower bound for d(u)/u^2 as a polynomial in u on [0,tmax]:
       coefficients b_k (k = 2..N) with sqrt3 rounded adversely, minus the Taylor
       remainder (constant term) and minus lam2_coeff*u (disorder comparison)."""
    d = 10**60
    lo = Q(isqrt(3*d*d), d); hi = Q(isqrt(3*d*d) + 1, d)
    assert lo*lo < 3 < hi*hi
    b = []
    for k in range(N+1):
        b.append(R[k] + (S[k]*lo if S[k] >= 0 else S[k]*hi))
    assert b[0] == 0 and b[1] == 0 and S[0] == 0 and S[1] == 0
    # Lagrange remainder of d0 after degree N: |d0^{(N+1)}| <= 2*8^N, so
    # |R_N(u)|/u^2 <= 2*8^N u^(N-1)/(N+1)!
    tail = Q(2*8**N, factorial(N+1))*tmax**(N-1)
    c = b[2:]
    c[0] -= tail
    c[1] -= lam2_coeff
    return c, tail

def certify_floor(c, floor, tmax, steps):
    """prove sum_k c_k u^k >= floor on [0,tmax]: exact Taylor shift to the left end l of a
    cell [l,r] (integer arithmetic on a common denominator), then
        p(l+h) >= a_0 + sum_{j>=1} min(0, a_j (r-l)^j)   for 0 <= h <= r-l,
    with bisection of the cell when that bound is below the floor.  `steps` = initial cells."""
    from math import lcm
    D = lcm(*(x.denominator for x in c), floor.denominator)
    ci = [int(x*D) for x in c]
    fl = int(floor*D)
    n = len(ci) - 1
    def shift(l):
        # coefficients of p(l + h) in h, times D * den^n, where l = num/den
        num, den = l.numerator, l.denominator
        a = [x*den**(n-k) for k, x in enumerate(ci)]      # p(l+h) with h = g/den, g-coefficients
        # now a_k multiplies (num + g)^k ; Horner shift by num
        for i in range(n):
            for j in range(n-1, i-1, -1):
                a[j] += num*a[j+1]
        return a, den        # p = sum_j a_j g^j / (D den^n), g = den*h
    leaves = 0; worst = None
    stack = [(tmax*Q(i, steps), tmax*Q(i+1, steps)) for i in range(steps)]
    while stack:
        l, r = stack.pop()
        a, den = shift(l)
        g = (r - l)*den
        low = Q(a[0]) + sum(min(Q(0), a[j]*g**j) for j in range(1, n+1)) - fl*den**n
        low = low/(D*den**n)
        if low >= 0:
            leaves += 1
            if worst is None or low < worst[0]: worst = (low, float(l))
        else:
            assert r - l > Q(1, 2**40), 'bisection too deep: the floor is probably violated'
            m = (l + r)/2
            stack.append((l, m)); stack.append((m, r))
    return True, (worst[0], leaves)

def run(label, xmin, xmax, ymax, N=96):
    R, S = clean_coefficients(N, xmin, xmax, ymax)
    print(label, 'c2 =', R[2], ' c3/sqrt3 =', S[3])
    assert R[2] == Q(10329, 19972) and S[3] == Q(1629, 4993) and R[3] == 0 and S[2] == 0
    lam2 = Q(4, 75)                       # (4/3) lambda^2 with lambda = 1/5
    for tmax, floor, steps in [(Q(2), Q(1, 3), 64), (Q(16, 5), Q(1, 25), 64)]:
        c, tail = lower_poly(R, S, N, lam2, tmax)
        ok, worst = certify_floor(c, floor, tmax, steps)
        print(label, 'd(u)/u^2 >=', floor, 'on [0,%s]:' % tmax, ok,
              ' smallest certified cell margin %.6f, %d cells' % (float(worst[0]), worst[1]),
              ' remainder/u^2 <= %.3e' % float(tail))
        assert ok
    c, tail = lower_poly(R, S, N, lam2, Q(2))
    val = sum(x*Q(2)**(k+2) for k, x in enumerate(c))
    print(label, 'lower bound for d(2) at lambda <= 1/5:', float(val), ' floor(1e6*.) =', int(val*10**6))
    assert val > Q(27, 20)
    c0, _ = lower_poly(R, S, N, Q(0), Q(2))
    val0 = sum(x*Q(2)**(k+2) for k, x in enumerate(c0))
    print(label, 'clean d0(2) lower bound:', float(val0))
    return R, S

if __name__ == '__main__':
    Rp, Sp = run('patch [-26,26]x[0,52]', -26, 26, 52)
    # half-plane: a box so large that no pair of walks of total length <= 96 can see its walls
    Rh, Sh = run('half-plane (box [-60,60]x[0,100])', -60, 60, 100)
    Rh2, Sh2 = run('half-plane (box [-57,57]x[0,114], the author\'s)', -57, 57, 114)
    assert Rh == Rh2 and Sh == Sh2
    first = next((k for k in range(97) if Rp[k] != Rh[k] or Sp[k] != Sh[k]), None)
    print('first degree at which patch and half-plane coefficients differ:', first)
