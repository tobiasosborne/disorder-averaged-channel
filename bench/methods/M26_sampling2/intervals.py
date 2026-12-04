"""Fixed-time and time-uniform intervals for bounded means, with Arb endpoint tests."""

import math
from functools import lru_cache

import numpy as np
from flint import arb, ctx
from scipy.optimize import brentq
from scipy.special import logsumexp, smirnov
from scipy.stats import binom, norm

from propagation import down, up, upper_float

DELTA = 0.001
ALPHA = arb(1) / 2000
LOG_ALPHA = math.log(DELTA / 2)
SCALE = 2 ** 46
FRACTIONS = (1., 15/16, 3/4, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128,
             1/256, 1/512, 1/1024, 1/2048, 1/4096, 1/8192, 1/16384)
PRIORS = [4, 2, 1, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]
LOG_PRIORS = np.log(np.array(PRIORS) / sum(PRIORS))
METHODS = ("hoeffding", "emp_bernstein", "kl", "bentkus", "anderson", "betting_cs", "clt")


def quantize_lower(x):
    return np.floor(np.clip(x, 0., 1.) * SCALE).astype(np.int64)


def probability_envelopes(x, error, support):
    return np.maximum(0., down(x - error)), np.minimum(support, up(x + error))


def binom_logtail(n, k, p):
    if k <= 0:
        return 0.
    return float(binom.logsf(k - 1, n, p))


def arb_binom_tail(n, k, p):
    if k <= 0:
        return arb(1)
    return arb(p).beta_lower(k, n-k+1, regularized=True)


@lru_cache(maxsize=32)
def smirnov_radius(n):
    """Enclose the one-sided uniform Kolmogorov radius for Anderson's interval."""
    approximate = brentq(lambda d: smirnov(n, d)-DELTA/2, 0., 1.)
    dkw = upper_float((-ALPHA.log() / (2*n)).sqrt())
    for slack in (2e-12, 2e-9):
        x = approximate + slack
        numerator, denominator = x.as_integer_ratio()
        limit = n * (denominator-numerator) // denominator
        d = arb(x)
        p = arb(0)
        choose = 1
        for j in range(limit+1):
            arg = arb(j) / n + d
            p += choose * arg**(j-1) * (1-arg)**(n-j)
            choose = choose * (n-j) // (j+1)
        if d*p < ALPHA:
            return min(dkw, x)
    return dkw


def bracket_rejection(score, guess, verified):
    """Approximate root with binary64, return an outward-rounded certified witness."""
    if guess <= 0:
        return 0.
    try:
        approximate = brentq(score, np.nextafter(0., 1.), guess,
                             xtol=2e-15, rtol=1e-14)
    except ValueError:
        approximate = guess if score(guess) >= 0 else 0.
    if approximate <= 0.:
        return 0.
    for slack in (2e-14, 2e-12, 2e-10, 2e-8, 2e-6, 2e-4):
        m = approximate - slack
        if m > 0. and verified(m):
            return m
    # Incomplete beta can be wide. A fallback of zero is always a valid lower end.
    return 0.


class Observations:
    def __init__(self, x):
        values, counts = np.unique(x, return_counts=True)
        self.n = int(sum(counts))
        self.mass = [(int(v), int(c)) for v, c in zip(values, counts)]
        self.counts = counts
        self.x = values / SCALE
        total = sum(v * c for v, c in self.mass)
        self.total = total
        self.mean = arb(total) / (self.n * SCALE)
        self.mean_float = float(self.mean)
        self.variance = arb(self.n * sum(v*v*c for v, c in self.mass) - total**2)
        self.variance /= self.n * (self.n - 1) * SCALE**2

    def hoeffding(self):
        return max(0., -upper_float((-ALPHA.log() / (2 * self.n)).sqrt() - self.mean))

    def emp_bernstein(self):
        q = (2 / ALPHA).log()
        width = (2 * q / self.n * self.variance).sqrt() + 7 * q / (3 * (self.n - 1))
        return max(0., -upper_float(width - self.mean))

    def anderson(self):
        # Integrate the upper CDF envelope min(1,F_n+epsilon), for a lower mean.
        eps = smirnov_radius(self.n)
        end_count = 0
        # The lower mean is the sum of order-statistic increments times survival.
        ans = arb(0)
        left = 0
        for value, freq in self.mass:
            survival = arb(self.n - end_count) / self.n - arb(eps)
            if not survival > 0:
                break
            ans += (value - left) * survival / SCALE
            left = value
            end_count += freq
        return max(0., -upper_float(-ans))

    def kl(self):
        s = self.mean
        approx_s = min(self.mean_float, 1.)
        def exact(m):
            p = arb(m)
            if self.total == self.n * SCALE:
                divergence = -p.log()
            else:
                divergence = s * (s / p).log() + (1-s) * ((1-s)/(1-p)).log()
            return self.n * divergence + ALPHA.log() > 0
        def score(m):
            if m < 1e-300:
                return math.inf
            d = approx_s * (math.log(approx_s) - math.log(m))
            if approx_s < 1:
                d += (1-approx_s) * (math.log1p(-approx_s) - math.log1p(-m))
            return self.n * d + LOG_ALPHA
        return bracket_rejection(score, approx_s, exact)

    def bentkus(self):
        j, remainder = divmod(self.total, SCALE)
        fraction = remainder / SCALE
        def score(m):
            low = binom_logtail(self.n, j, m)
            high = binom_logtail(self.n, j+1, m) if fraction else 0.
            return LOG_ALPHA - 1. - ((1-fraction)*low + fraction*high)
        def exact(m):
            for precision in (100, 256):
                with ctx.workprec(precision):
                    low = arb_binom_tail(self.n, j, m)
                    log_tail = (1-arb(fraction)) * low.log()
                    if fraction:
                        log_tail += arb(fraction) * arb_binom_tail(self.n, j+1, m).log()
                    if log_tail + 1 < ALPHA.log():
                        return True
            return False
        return bracket_rejection(score, self.mean_float, exact)

    def betting_cs(self, alpha=ALPHA):
        log_alpha = math.log(float(alpha))
        fractions = np.asarray(FRACTIONS)
        positive = self.x > 0
        log_x = np.full(len(self.x), -np.inf)
        log_x[positive] = np.log(self.x[positive])
        log_c = np.log(fractions)
        log_one_minus = np.full(len(fractions), -np.inf)
        log_one_minus[1:] = np.log1p(-fractions[1:])
        def score(m):
            logs = np.logaddexp(log_one_minus[:, None],
                                log_c[:, None] - math.log(m) + log_x)
            return float(logsumexp(LOG_PRIORS + (logs @ self.counts))) + log_alpha
        def exact(m):
            aggregate = arb(0)
            for fraction, prior in zip(FRACTIONS, PRIORS):
                c = arb(fraction)
                if fraction == 1 and self.mass[0][0] == 0:
                    continue
                total = arb(0)
                for value, count in self.mass:
                    total += count * (1-c + c * value / (arb(m) * SCALE)).log()
                aggregate += prior * total.exp()
                if aggregate * alpha > sum(PRIORS):
                    return True
            return False
        return bracket_rejection(score, self.mean_float, exact)

    def betting_pilot_cs(self, slope):
        """One fixed slope selected on a separate pilot, clipped to be nonnegative."""
        def score(m):
            with np.errstate(divide="ignore"):
                logs = (np.log1p(slope*(self.x-m)) if slope*m < 1.
                        else np.log(self.x)-math.log(m))
                return float(logs @ self.counts) + LOG_ALPHA

        def exact(m):
            mu = arb(m)
            c = arb(slope)*mu
            if c > 1:
                c = arb(1)
            elif not c <= 1:
                return False
            if c == 1 and self.mass[0][0] == 0:
                return False
            total = arb(0)
            for value, count in self.mass:
                total += count * (1-c+c*value/(mu*SCALE)).log()
            return total + ALPHA.log() > 0

        return bracket_rejection(score, self.mean_float, exact)


def intervals(x, lo, hi, support=1., methods=METHODS, pilot_slope=None, betting_alpha=ALPHA):
    """Apply one test to each endpoint process. Each method gets its own delta."""
    y = quantize_lower(down(lo / support))
    z = quantize_lower(down(1. - up(hi / support)))
    left = Observations(y)
    right = Observations(z)
    output = {}
    for method in methods:
        if method == "clt":
            width = norm.isf(DELTA / 2) * np.std(x, ddof=1) / math.sqrt(len(x))
            output[method] = (max(0., x.mean()-width), min(support, x.mean()+width))
        else:
            if method == "betting_pilot_cs":
                args = (pilot_slope,)
            elif method == "betting_cs":
                args = (betting_alpha,)
            else:
                args = ()
            l = getattr(left, method)(*args)
            r = getattr(right, method)(*args)
            output[method] = (max(0., down(support*l)), min(support, up(support*up(1-r))))
    return output
