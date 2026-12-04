"""Independent exact checks on scalar constants and the open 3-by-3 edge algebra."""

from fractions import Fraction as Q
from math import comb, factorial


def atan_bounds(x, terms):
    partial = sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(terms))
    next_partial = partial + (-1)**terms * x**(2*terms+1) / (2*terms+1)
    return min(partial, next_partial), max(partial, next_partial)


def root_bounds(x, degree, bits=110):
    scale = 2**bits
    lower, upper = 0, scale * (1 + max(1, x.numerator // x.denominator))
    while upper - lower > 1:
        middle = (upper + lower) // 2
        if middle**degree * x.denominator <= x.numerator * scale**degree:
            lower = middle
        else:
            upper = middle
    return Q(lower, scale), Q(upper, scale)


def check_contractions():
    a_lo, a_hi = atan_bounds(Q(1, 5), 84)
    b_lo, b_hi = atan_bounds(Q(1, 239), 32)
    pi_lo, pi_hi = 16*a_lo-4*b_hi, 16*a_hi-4*b_lo
    # Gamma(1/14) = 14 integral exp(-x**14) dx. Alternate Taylor
    # polynomials bound the integral on [0,4/3]. The upper incomplete
    # gamma tail beyond L=(4/3)**14>56 is at most exp(-56).
    cutoff = Q(4, 3)
    terms = [14*(-1)**j * cutoff**(14*j+1) / ((14*j+1)*factorial(j))
             for j in range(257)]
    assert cutoff**14 > 56
    gamma_lo = sum(terms[:-1])
    gamma_hi = sum(terms) + Q(3, 8)**56
    c_lo = root_bounds(Q(1, 8), 7)[0] * gamma_lo / root_bounds(pi_hi, 2)[1]
    c_hi = root_bounds(Q(1, 8), 7)[1] * gamma_hi / root_bounds(pi_lo, 2)[0]
    assert Q("5.343") < c_lo < c_hi < 7
    mu = Q("2.693851")
    for inv_h, loss, upper in (("12", ".5522", ".999664"),
                               ("11.90", ".5483", ".999749"),
                               ("11.85", ".5464", ".999887")):
        h = 1 / Q(inv_h)
        p_lo, p_hi = root_bounds(h**6, 7)
        nu_lo = mu*Q(loss)*c_lo*p_lo
        nu_hi = mu*Q(loss)*c_hi*p_hi
        assert Q(upper)-Q("0.000002") < nu_lo < nu_hi < Q(upper) < 1
        print(f"1/h0={inv_h}: nu approximately {float(nu_lo):.12f}, "
              f"certified below {upper}")
    assert (mu * 7)**14 < 2**(64*5)
    assert 20**4 < 2**64
    assert 200 * 3**51 < 2**90
    assert Q(1, 100) > Q(2)**(67-112) + Q(2)**(133-1536) + 8*2**45*81**6*Q(2)**(-2048)


def check_fourier_series():
    # Coefficient in (1/2) integral_{-v}^v cos(zy) J0(sqrt(v²-y²)) dy,
    # after extracting (-1)^(j+m) v^(2(j+m)+1) z^(2m).
    for j in range(18):
        for m in range(18):
            beta_half = sum(Q((-1)**k * comb(j, k), 2*(m+k)+1)
                            for k in range(j+1))
            left = beta_half / (4**j * factorial(j)**2 * factorial(2*m))
            right = Q(comb(j+m, j), factorial(2*(j+m)+1))
            assert left == right
    print("324 exact Fourier/Bessel coefficient checks")


def check_edges():
    sites = [(i, j) for i in range(3) for j in range(3)]
    edges = [(i, j) for i in sites for j in sites
             if i < j and sum(abs(a-b) for a, b in zip(i, j)) == 1]

    def add(target, key, value):
        target[key] = target.get(key, 0) + value
        if target[key] == 0:
            del target[key]

    def run(i, j):
        delta_s_difference = {}
        y_minus_i = {}
        matchings_minus_delta = {}
        for a, b in edges:
            if i not in (a, b) or j not in (a, b):
                continue
            swap = {a: b, b: a}
            sign = {a: 1, b: -1}
            pair = (swap[i], swap[j])
            # S = X . X - Z . Z
            for key, coefficient in [(pair, 1), ((i, j), -sign[i]*sign[j])]:
                factor = int(key[0] == key[1]) + int(i == j) - 1
                add(delta_s_difference, key, factor * coefficient)
            # Y maps |i> to i*sign[i]*|swap(i)>.
            add(y_minus_i, pair, sign[i]*sign[j])
            add(y_minus_i, (i, j), -1)
            # Twice the difference of the X-basis and Z-basis pinchings.
            for eps in [-1, 1]:
                for k, l in [(a, a), (a, b), (b, a), (b, b)]:
                    flips = int(k != i) + int(l != j)
                    add(matchings_minus_delta, (k, l), Q(eps**flips, 2))
            if i == j:
                add(matchings_minus_delta, (i, j), -2)
        assert delta_s_difference == y_minus_i
        assert y_minus_i == (matchings_minus_delta if i == j else
                             {key: -value for key, value in matchings_minus_delta.items()})

    for i in sites:
        for j in sites:
            run(i, j)
    print("81 open 3-by-3 matrix units: matching and idempotence identities exact")


if __name__ == "__main__":
    check_contractions()
    check_fourier_series()
    check_edges()
