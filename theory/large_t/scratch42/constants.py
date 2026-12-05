"""Directed scalar checks for REPORT42. Decimal inputs are exact rationals."""
from fractions import Fraction
from functools import lru_cache
from mpmath import iv
from gaussian import gamma_small

iv.dps = 40
I = iv.mpf
M = 1 / iv.sqrt(2 * iv.pi)

@lru_cache(maxsize=None)
def moment(s):
    t = I(s.numerator) / s.denominator
    return 2 ** (-t/2) * iv.gamma((1-t)/2) / iv.sqrt(iv.pi)

def old_walk_block_size(w, radius):
    s = I(12)/13
    c = 2**(-s/2) * gamma_small(Fraction(1, 26)) / iv.sqrt(iv.pi)
    h = 1/I(w)
    r = h * I('11.25')
    assert r.b <= 1
    L = 1 - (1-I('.333664'))*r**(2*(1-s))
    nu = I('2.683139')*c*h**s*L
    assert nu.b < 1
    log_score = iv.ln(2 * (8*radius+12) * 2**(1-s/2) * c**2 * h**(2*s))
    log_score += iv.ln(I(4)*3**54/(1-nu)) + radius*iv.ln(nu)
    assert log_score.b < -iv.ln(2)
    print('z-walk', w, 'radius', radius, 'log collar upper', upper(log_score, 1), flush=True)


def lower(a, scale=10**6):
    return int((a * scale).a) - 1

def upper(a, scale=10**6):
    return int((a * scale).b) + 1

def root_susceptibility(w, m, lam, mu_text, delta_text, nu_ceil, radius):
    s = Fraction(m-1, m)
    t = I(s.numerator) / s.denominator
    c = 2 ** (-t/2) * gamma_small((1-s)/2) / iv.sqrt(iv.pi)
    h = 1/I(w)
    mu = I(mu_text)
    delta = I(delta_text)
    lam = I(lam)
    nu = mu * iv.exp(delta) * c * h ** t * lam
    assert (t - (2-t)*(1-lam)).a > 0
    assert nu.b < I(nu_ceil)
    q = I(nu_ceil)
    log_count = 2*iv.ln(mu) + delta + 4/delta - iv.ln(1-iv.exp(-delta/2))
    log_susceptibility = log_count - iv.ln(1-q)
    # A boundary vertex carries at most two exits when the square radius is positive.
    log_collar = iv.ln(2 * (8*radius+12) * 2**(1-t/2) * c**2 * h**(2*t))
    log_collar += log_susceptibility + radius * iv.ln(q)
    log_escape_prefactor = iv.ln(4*M*(4*h+1)/lam) + log_susceptibility
    assert log_collar.b < -iv.ln(2)
    print('signed', w, m, lam, 'nu upper billionths', upper(nu, 10**9),
          'radius', radius, 'log collar upper', upper(log_collar, 1),
          'log escape main prefactor upper', upper(log_escape_prefactor, 1), flush=True)

if __name__ == '__main__':
    root_susceptibility('11.110', 12, '0.354854', '2.6586513', '.00005', '.999975', 10**10)
    root_susceptibility('11.135', 12, '0.355084', '2.662343', '.00005', '.999975', 10**10)
    for w, radius in (('11.26', 200000), ('12', 3000), ('16', 600), ('21', 300)):
        old_walk_block_size(w, radius)
    grid = 500
    cgrid = [moment(Fraction(j, grid)) for j in range(grid)]
    # Truncate the first row and column of the centered compression at N=256.
    coefficient, term = Fraction(0), Fraction(1,2)
    for j in range(1, 257):
        coefficient += term
        term *= Fraction(4*j*j, (2*j+2)*(2*j+1))
    coef = I(coefficient.numerator) / coefficient.denominator
    inc = iv.exp(I(1)/2000)
    for w in ('2.309', '4', '6', '8', '10.1', '10.50', '10.60', '11.13', '11.249903'):
        h = 1/I(w)
        hs_cs = min(lower(h**(I(j+1)/grid) * cgrid[j]) for j in range(grid))
        t = I(hs_cs)/10**6
        e = I(1)
        z = I(0)
        for j in range(1, 20001):
            e *= inc
            z += iv.exp(-h*h*(e+1/e)/2)/2000
        centre = 2 * M * h * z
        k1 = iv.exp(-h*h)*(1-iv.exp(-h))+iv.exp(-h-h**3/2)
        beta2 = (2*M*h*k1)**2 * coef
        eigenvalue = (centre + iv.sqrt(centre**2 + 4*beta2))/2
        a = [I(1), centre]
        while len(a) < 40:
            a.append(centre*a[-1] + beta2*a[-2])
        bounds = [lower((8*r+12) * t*t * v) for r, v in enumerate(a)]
        # For a singleton square all four inner bonds are incident to the root.
        bounds[0] *= 4
        certified = []
        for r, b in enumerate(bounds):
            if b <= 10**6:
                break
            certified.append(b)
        if w in ('10.1', '11.13', '11.249903'):
            cutoff = I(2)/5
            assert h.b * 2 < cutoff
            shift_cap = 2*h*h / (cutoff - 2*h)
            full = 32*t*t * (1-2*M*cutoff)**3 * iv.exp(-shift_cap**2/2)
            assert full.a > 1
            print('w', w, 'full 2x2 score lower millionths', lower(full), flush=True)
        print('w', w, 'a_s lower millionths', hs_cs, 'radii 0 through',
              len(certified)-1, 'least q lower millionths', min(certified),
              'next lower millionths', bounds[len(certified)],
              'k=2 q lower millionths', lower(32*t*t),
              'Jensen times centered radius lower millionths',
              lower(I('2.625622')*eigenvalue), flush=True)
