"""Exact second- and fourth-moment comparisons for the two cone trials."""
from fractions import Fraction as F


def clean_impulse_check():
    """Rebuild the clean slices in Z[omega], omega=exp(2*pi*i/3)."""
    zero = (0, 0)

    def rotate(pair, power):
        x, y = pair
        # omega * (x + y omega) = -y + (x-y) omega.
        for _ in range(power % 3):
            x, y = -y, x - y
        return x, y

    for direction in (-1, 1):
        for start in range(3):
            previous, current = {}, {0: (1, 0)}
            for step in range(124):
                mass = sum(x*x - x*y + y*y for x, y in current.values())
                assert mass == (step + 1) * (1 + (step % 3 == 2))
                j = start + step * direction
                following = {}
                for k in range(-step - 1, step + 2):
                    a = rotate(current.get(k + 1, zero), -j)
                    b = rotate(current.get(k - 1, zero), j)
                    c = previous.get(k, zero)
                    following[k] = tuple(-x - y - z for x, y, z in zip(a, b, c))
                previous, current = current, following


def costs(variance, length):
    """Return all prefix sums, with entry k costing slices 0 through k-1."""
    clean = [(j + 1) * (1 + (j % 3 == 2)) for j in range(length)]
    moments = []
    prefix = [F(0)]
    for j in range(length):
        response = sum(clean[j - k - 1] * moments[k] for k in range(j))
        moments.append(clean[j] + variance * response)
        prefix.append(prefix[-1] + moments[-1])
    return prefix


def check():
    mean = costs(F(1, 25), 124)
    upper = costs(F(3, 25), 30)
    for n in range(4, 31):
        margin = mean[n] - mean[4 * n] / (1024 * n) ** 2
        assert margin > 0
        lower = 2 * margin**2 / (upper[n] ** 2 + mean[n] ** 2)
        assert lower <= 1
        assert lower > (F(27, 100000) if n < 30 else F(257, 10**9))
        assert lower * (2 - lower) > (F(5, 10000) if n < 30 else F(5, 10**7))
    # This first-moment margin already changes sign at the next size.
    assert mean[31] < mean[124] / (1024 * 31) ** 2
    # Strictly rational upper bounds on exp(400/49) and exp(25/16).
    assert F(11, 4) ** 8 / (1 - F(8, 49)) < 5000
    assert F(11, 4) ** 2 / (1 + F(7, 16) + F(7, 16) ** 2 / 2) < 5


if __name__ == "__main__":
    clean_impulse_check()
    check()
    print("Two-cone rational comparisons passed for 4 <= n <= 30.")
