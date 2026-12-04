"""Regularized Born dispersion and damping, with weighted Duhamel stopping."""
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, nextafter, inf
from time import perf_counter

from flint import arb, ctx, fmpq

from shared import RADII, W_GRID, result, save, taylor_data

ETA = 8
BORN_MOMENT_ORDER = 8
SLOPE = sum(Fraction((-1)**m * (2*m+1) * comb(2*m, m)**2, ETA**(2*m+2))
            for m in range(1+BORN_MOMENT_ORDER//2))
DAMPING = sum(Fraction((-1)**m * comb(2*m, m)**2, ETA**(2*m+1))
              for m in range(1+BORN_MOMENT_ORDER//2))
TIMES = ('0.03125', '0.0625', '0.125', '0.25', '0.5', '1', '2')
ctx.prec = 192
ctx.threads = 1


def to_arb(x):
    return arb(fmpq(x.numerator, x.denominator))


@lru_cache(maxsize=None)
def retained_data():
    raw = taylor_data()
    data = {}
    for radius in RADII:
        for d in (2, 4):
            terms = {h: fmpq(coefs[d//2]) for (r, h), coefs in raw.items()
                     if r == radius and len(coefs) > d//2}
            assert tuple(sorted(terms)) == tuple(range(2*radius+2, max(terms)+1, 2))
            data[radius, d] = tuple(sorted(terms.items()))
    return data


@lru_cache(maxsize=None)
def stopping_words(order):
    """Count V/CT words ending the first time weighted grade reaches order+2."""
    counts = {}

    def visit(d, c):
        if d+2*c >= order+2:
            counts[d, c] = counts.get((d, c), 0) + 1
        else:
            visit(d+1, c)
            visit(d, c+1)

    visit(0, 0)
    return counts


def stop_bound(order, w, t, shift, damping):
    vertex = 8*shift + 2*damping
    return sum(count*(w*t)**d*(vertex*t)**c / (2*factorial(d+c))
               for (d, c), count in stopping_words(order).items())


@lru_cache(maxsize=None)
def path_mass(h, return_only):
    if return_only:
        numerator = sum(comb(h, a)*comb(a, a//2)**2*comb(h-a, (h-a)//2)**2
                        for a in range(0, h+1, 2))
    else:
        numerator = 2**h*comb(h, h//2)**2
    return Fraction(numerator, factorial(h))


def phase_tail(order, w, radius, t, shift):
    """Taylor in real kinetic scaling, with disorder and CT derivatives."""
    scale = 1 + shift
    total = 0
    for d in range(2, order+1, 2):
        missing = retained_data()[radius, d][-1][0] + 2
        for c in range((order-d)//2 + 1):
            norm_tail = ((w*t)**d/factorial(d) * (8*t*shift)**c/factorial(c)
                         * (8*t*scale)**(missing-c)/factorial(missing-c) / 2)
            if norm_tail == 0:
                continue
            cap = missing+12
            next_h = cap+2
            argument = 8*t*scale
            ratio = argument**2 / ((next_h-c+1)*(next_h-c+2))
            if ratio >= 1:
                total += norm_tail
                continue
            path_tail = sum(path_mass(h, radius == 0) * comb(h,c) * t**h *
                            scale**(h-c)*shift**c for h in range(missing, cap+1, 2))
            geometric = ((8*t*shift)**c/factorial(c) * argument**(next_h-c) /
                         (factorial(next_h-c)*(1-ratio)))
            path_tail = (w*t)**d * (path_tail+geometric)/(factorial(d)*(d+1))
            total += min(norm_tail, path_tail)
    return total


def centered_probability(order, w, radius, t, shift):
    scale = 1 + shift
    z = 2*to_arb(t)*to_arb(scale)
    ta = to_arb(t)
    sh = to_arb(shift)
    bessel = {j: z.bessel_j(abs(j)) * (-1 if j < 0 and j % 2 else 1)
              for j in range(-radius-2, radius+3)}
    u = v = second = arb(0)
    for j in range(-radius, radius+1):
        a = bessel[j]
        b = ta*(bessel[j-1] - bessel[j+1])
        c = ta**2*(bessel[j-2]-2*a+bessel[j+2])
        u += a*a
        v += 2*a*b
        second += 2*(a*c+b*b)
    clean = 1 - u*u
    if order >= 2:
        clean += 2*sh*u*v
    if order == 4:
        clean -= sh**2*(u*second+v*v)
    value = clean
    for d in range(2, order+1, 2):
        for h, coef in retained_data()[radius, d]:
            budget = sum(fmpq(comb(h, c)) * fmpq((-shift).numerator, shift.denominator)**c
                         * fmpq(scale.numerator, scale.denominator)**(h-c)
                         for c in range((order-d)//2 + 1) if c <= h)
            value += arb(coef*budget)*ta**h*(w*ta/2)**d
    return value


def approximation(order, w, radius, t, shift, damping):
    if not damping:
        return centered_probability(order, w, radius, t, shift)
    z = to_arb(2*damping*t)
    series = sum(z**m/factorial(m)*(centered_probability(order-2*m, w, radius, t, shift)-arb('0.5'))
                 for m in range(order//2+1))
    return arb('0.5') + (-z).exp()*series


def kinetic_error(order, w, radius, t, shift, damping):
    if not damping:
        return phase_tail(order, w, radius, t, shift)
    # Drop the common contraction factor to keep a monotone rational bound.
    return sum((2*damping*t)**m/factorial(m)*phase_tail(order-2*m, w, radius, t, shift)
               for m in range(order//2+1))


def endpoints(center, error):
    return (max(0., nextafter(float((center-error).lower()), -inf)),
            min(1., nextafter(float((center+error).upper()), inf)))


def main():
    rows, windows = [], []
    for order in (2, 4):
        for w in W_GRID:
            for r in RADII:
                for variant in ('B_bare', 'B_dressed', 'B_damped'):
                    shift = SLOPE * w*w/12 if variant != 'B_bare' else Fraction(0)
                    damping = DAMPING * w*w/12 if variant == 'B_damped' else Fraction(0)
                    for raw_t in TIMES:
                        start = perf_counter()
                        t = Fraction(raw_t)
                        center = approximation(order, w, r, t, shift, damping)
                        stop = stop_bound(order, w, t, shift, damping)
                        tail = kinetic_error(order, w, r, t, shift, damping)
                        err = to_arb(stop+tail)
                        lo, hi = endpoints(center, err)
                        assert lo <= hi
                        rows.append(result(f'{variant}{order}', w, r, float(t), float(center),
                                           perf_counter()-start, f'stop={float(stop):.8g}, '
                                           f'kinetic_tail={float(tail):.8g}, shift={float(shift):.8g}, '
                                           f'damping={float(damping):.8g}',
                                           'rigorous', lo, hi))
                    for target in map(Fraction, ('0.000001', '0.001', '0.01')):
                        left, right = 0, 2_000_000
                        while right-left > 1:
                            middle = (left+right)//2
                            t = Fraction(middle, 1_000_000)
                            if (stop_bound(order, w, t, shift, damping) +
                                    kinetic_error(order, w, r, t, shift, damping)) < target:
                                left = middle
                            else:
                                right = middle
                        windows.append(dict(order=order, variant=variant, W=w, R=r, target=float(target),
                                            t=left/1e6, Wt=w*left/1e6))
    save('B_results.csv', rows)
    save('B_windows.csv', windows)


if __name__ == '__main__':
    main()
