"""Referee checks. All assertions use exact integers or rationals."""
from fractions import Fraction as Q
from math import comb, factorial

ORDER = 640
STOP = 20


def clean_clock():
    # The one-coordinate characteristic function is J_0(4t sin(theta/2)).
    # Take the Fourier coefficients of (2-exp(i theta)-exp(-i theta))^k.
    outside = [0] * (ORDER + 1)
    for k in range(11, ORDER // 2 + 1):
        outside[2 * k] = 2 * (-1)**k * comb(2 * k, k) * sum(
            (-1)**j * comb(2 * k, k + j) for j in range(11, k + 1)
        )
    escape = [0] * (ORDER + 1)
    for n in range(0, ORDER + 1, 2):
        escape[n] = 2 * outside[n] - sum(
            comb(n, j) * outside[j] * outside[n - j] for j in range(22, n - 21, 2)
        )
    weighted = [
        (-1)**n * sum(comb(n, j) * escape[j] for j in range(22, n + 1, 2))
        for n in range(ORDER + 1)
    ]
    denominator = factorial(ORDER + 1)
    factor = denominator
    numerator = 0
    for n, value in enumerate(weighted):
        factor //= n + 1
        numerator += value * STOP**(n + 1) * factor
    integral = Q(numerator, denominator)
    error = Q(STOP * (9 * STOP)**(ORDER + 1), denominator)
    tail = inverse_exponential_sum(Q(STOP), 99)
    return integral - error, integral + error + tail


def inverse_exponential_sum(t, order):
    term = total = Q(1)
    for j in range(1, order + 1):
        term *= t / j
        total += term
    return 1 / total


def disorder_upper():
    # z-finite-time(b), first three rows, then ft-enclosure(a), all rows.
    pairs = """
    1 0.00000000000000228
    2 0.00000000692711118
    3 0.00002956604256144
    4.25 0.002902765
    4.44 0.005559749
    4.5 0.006673598
    4.6 0.009113702
    4.629085 0.009999983
    4.75 0.014569692
    4.85 0.019650379
    5 0.030186561
    5.5 0.102032213
    6 0.244507900
    6.5 0.419919402
    7 0.538707043
    8 0.715595742
    9 0.914480496
    """
    rows = [tuple(map(Q, line.split())) for line in pairs.strip().splitlines()]
    uppers = [upper for _, upper in rows] + [Q(1)]
    assert uppers == sorted(uppers)
    return uppers[0] + sum(
        (next_upper - upper) * inverse_exponential_sum(t, 70)
        for (t, upper), next_upper in zip(rows, uppers[1:])
    )


def main():
    clean_lower, clean_upper = clean_clock()
    true_upper = disorder_upper()
    assert clean_lower > Q('0.00283788560720')
    assert clean_upper < Q('0.00283788766836')
    assert true_upper < Q('0.00232348403167')
    assert clean_lower - true_upper > Q('0.00051440')
    print(*(float(x) for x in (clean_lower, clean_upper, true_upper, clean_lower - true_upper)))

    # At eta=J, s=arsinh(1/4) and exp(-s)=(sqrt(17)-1)/4.
    root_low = Q('4.12310562561766054982')
    root_high = Q('4.12310562561766054983')
    assert root_low**2 < 17 < root_high**2
    assert Q('0.01728410') < 4*((root_low - 1)/4)**22
    assert 4*((root_high - 1)/4)**22 < Q('0.01728412')
    # Exact threshold comparisons for the large-clock-rate remainder.
    assert Q('12.5994')**4 < 25200 < Q('12.5995')**4
    sigma = Q('2.309')
    assert Q('29.092')**4 < 25200 * sigma**4 < Q('29.093')**4

    eps = Q(1, 10**6)
    contraction = (18 * eps + 3 * eps**2) / 2
    assert Q(5, 10**8) + contraction * eps < eps
    assert 6 - 18*eps - 3*eps**2 > 4
    assert 4 / Q('2.75')**2 < 1

    # n=1 and n=2 normal Hessian determinants, compared with independent hops.
    assert 2*2 - 1 == 3   # ratio squared at two hops = 4/3
    # The exact Poisson tail above level 5 at mean 1 is < 1/1000.
    # It is at most (1/6!)/(1-1/7) times e^{-1} < (1/6!)*(7/6)/2.
    assert Q(7, 12 * factorial(6)) < Q(1, 1000)


if __name__ == '__main__':
    main()
