"""Log-domain interval checks. The review proves extension to all D and x."""
from fractions import Fraction
from mpmath import iv

iv.dps = 70
Q = iv.mpf
ln = iv.ln


def q(numerator, denominator=1):
    return Q(numerator) / denominator


def less(left, right):
    assert (Q(left) - Q(right)).b < 0, (left, right)


def small_exponential(base, power, rate, x, target=1):
    """Check base * x**power * exp(-rate*x) < target and monotonicity."""
    less(ln(base) + power * ln(x) - rate * x, ln(target))
    less(power / x, rate)


def small_window(dimension):
    degree = 2 * dimension
    x = Q(10_000 * (degree + 1)**2)
    less(dimension * ln(81), q(22, 10) * degree)
    less(q(22, 10) * degree, x / 1000)
    less(ln(200 * degree) + 1, x)
    less(ln(128) + ln(ln(16 * degree)), x)
    for base, power, rate in (
        (64, 0, q(18, 1000)), (64, 1, q(19, 1000)), (320, 1, q(2, 100)),
    ):
        small_exponential(base, power, rate, x, q(1, 3))
    small_exponential(24, 0, q(749, 1000), x)
    small_exponential(18, 1, q(999, 1000), x, q(1, 2))
    for base, power, rate in (
        (36, 1, q(499, 1000)), (200, 0, q(4975, 10000)),
        (1800, 1, q(34975, 10000)),
    ):
        small_exponential(base, power, rate, x, q(1, 3))
    small_exponential(50, 0, q(2465, 10000) - q(1, 6), x, q(1, 8))
    small_exponential(10, 0, q(5, 6), x, q(1, 16))
    small_exponential(4, 0, q(11, 6), x, q(1, 16))
    small_exponential(9, 0, q(2485, 10000) - q(1, 6), x, q(1, 4))
    for base, rate in (
        (5, q(7, 60)), (3, q(1, 12) - q(52, 1000)), (2, q(1948, 1000)),
    ):
        small_exponential(base, 0, rate, x, q(1, 4))
    small_exponential(450, 0, q(948, 1000), x, q(1, 4))  # ell > x
    less(12**2 * q(3, 2)**7, 50**2)


def proportional_window(dimension):
    degree = 2 * dimension
    height = 100 * (degree + 1)
    p = 100 * (dimension + 2)
    x = Q(10**320 * height**4)
    less(6000 * dimension * ln(x), x)
    less(ln(10**5 * (height + p)), ln(x))
    less(2 * ln(x), x / 8)
    less(10 * ln(x), x / (1000 * dimension))
    less(ln(1000 * height**2), q(999, 1000)*x)
    less(ln(height), x / 1000)
    less(ln(160) + 1 + ln(degree) - Q(height**2)/8, -ln(2))
    less(ln((4 * degree)**2 * 40 * (2 + 3 * height)), 100 * height**2)
    less(ln(1000) + (2 * dimension + 2 - 2 * p + 10) * x, 0)
    less(ln(2000)/2 + (dimension + 1 - p + 20) * x, 0)
    less(ln(150) + (dimension + 1 - p + 3) * x, 0)
    less(ln(2) + 111 * ln(10) - 5 * ln(x), ln(q(1, 2000)))
    less(ln(24) + ln(ln(x)), ln(x - 1))
    less(ln(3000) + ln(x), x)
    small_exponential(2 * 10**208, 34, Q(1), x, q(1, 1000))
    small_exponential(2 * 10**208, 38, Q(1), x, 1)
    small_exponential(10**36, 2, q(1, 32_000), x)
    small_exponential(10**208, 4, Q(1), x)
    # Stronger boundary normalization and nonaxial terms used in the audit.
    small_exponential(1000, 0, Q(97), x)
    less(ln(1000) + (2 * dimension + 3 - 2 * p) * x, 0)
    # Size of the repaired signed error budgets as fractions of the target.
    assert sum((Fraction(10**186), Fraction(2 * 10**81),
                Fraction(32 * 10**13), Fraction(1_000_000))) * 4 < 10**222
    print(f"D={dimension} small onset={10_000 * (degree + 1)**2}, "
          f"log(proportional onset)={ln(x)}")


for dimension in (3, 4, 10, 100, 10**6, 10**12):
    small_window(dimension)
    proportional_window(dimension)

print("All interval and exact comparisons passed.")
