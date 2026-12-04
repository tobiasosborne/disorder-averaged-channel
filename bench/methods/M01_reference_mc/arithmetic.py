"""Binary64 audit for the exact-locality runs, using Arb for scalar enclosures."""
import math

from flint import acb, arb, ctx
import numpy as np


ctx.prec = 100
ctx.threads = 1
UNIT_ROUNDOFF = arb(2) ** -53


def gamma(operations):
    product = operations * UNIT_ROUNDOFF
    return product / (1 - product)


def upper_float(x):
    return math.nextafter(float(x.upper()), math.inf)


def tail_ball(z, degree):
    m = degree + 1
    # Cauchy's bound is valid for any u>0. Freeze the chosen binary64 u as an exact dyadic.
    u = arb(math.acosh(float(m / z)))
    return 2 * (z * u.sinh() - m * u).exp() / (1 - (-u).exp())


def polynomial_arithmetic(z, coeff, state_norm=1):
    """Enclose amplitude error of a binary64 Chebyshev polynomial evaluation."""
    degree = len(coeff) - 1
    order = 2 ** math.ceil(math.log2(2 * (degree + 1)))
    i = acb(0, 1)
    # The DFT of exp(-iz cos(theta)) folds Chebyshev orders at the DFT length.
    phase = 2 * arb.pi() / order
    values = [(-i * z * (phase * j).cos()).exp() for j in range(order // 2 + 1)]
    transform = acb.dft(values + values[-2:0:-1])
    alias = tail_ball(z, order - degree - 1)
    coefficient_error = alias
    stencil_error = arb(0)
    dot_mass = arb(0)
    step_error = 6 * state_norm * gamma(8 if state_norm == 1 else 16) + arb(2) ** -900
    if not step_error * degree * (degree + 1) / 2 < 1:
        raise ValueError("Stencil error bound cannot close the induction")
    for k, stored in enumerate(coeff):
        exact_rounded = acb(float(stored.real), float(stored.imag))
        actual_dft = transform[k] * (1 if k == 0 else 2) / order
        coefficient_error += abs(exact_rounded - actual_dft)
        recurrence = step_error * k * (k + 1) / 2
        magnitude = abs(exact_rounded)
        stencil_error += magnitude * recurrence
        dot_mass += magnitude * (state_norm + recurrence)
    dot_ops = 16 * degree + 64
    amplitude = (state_norm * coefficient_error + stencil_error + gamma(dot_ops) * dot_mass
                 + arb(2) ** -900)
    return amplitude, dot_mass, alias


def local_allowance(a, W, t, coeff):
    """Return rigorous upper bounds on truncation and the binary64 probability error."""
    degree = len(coeff) - 1
    z = arb(a) * arb(t)
    amplitude, _, alias = polynomial_arithmetic(z, coeff)
    tail = tail_ball(z, degree)
    p_tail = 2 * tail + tail ** 2
    # Bound |\hat{p}-p_K| on a projected box. The numerical reduction covers complex
    # squares/moduli, a sum of <=441 entries, and the final subtraction.
    p_float = (2 * (1 + tail) * amplitude + amplitude ** 2
               + gamma(1024) * ((1 + tail + amplitude) ** 2 + 1)
               + arb(2) ** -880)
    # Couple the 53-bit grid and its rounded affine transform to the continuous law.
    p_float += arb(t) * W * arb(2) ** -49
    return upper_float(p_tail), upper_float(p_float), upper_float(alias)


class CompactAudit:
    """One audited step plan and scalar Duhamel bounds for normalized input evolutions."""

    def __init__(self, a, step, approximated_nodes, weights, coefficients, L):
        self.step = arb(step)
        q = len(weights)
        z = arb(a) * self.step
        degree = coefficients.shape[1] - 1
        self.tail = tail_ball(z, degree)
        self.arithmetic, _, _ = polynomial_arithmetic(z, coefficients[-1], state_norm=2)
        self.drift = 2 * self.tail + self.arithmetic
        self.weight_ratio = 1.0
        local_error = 0.0
        root_two = arb(2).sqrt()
        for j, (time, weight, coeff) in enumerate(
            zip(approximated_nodes, weights, coefficients[:-1], strict=True)
        ):
            if not (0 < time <= step and weight > 0):
                raise ValueError("Invalid binary64 quadrature nodes or weights")
            root, exact_weight = arb.legendre_p_root(q, q - 1 - j, weight=True)
            node = (root + 1) * self.step / 2
            time_error = abs(node - arb(float(time)))
            self.weight_ratio = max(
                self.weight_ratio, upper_float(exact_weight * self.step / (2 * arb(float(weight))))
            )
            point_error, mass, _ = polynomial_arithmetic(
                arb(a) * arb(float(time)), coeff, state_norm=2
            )
            # The compressed boundary vector multiplies the four corners by sqrt(2).
            corner = gamma(16) * mass
            local = (root_two * (2 * self.tail + point_error + 2 * a * time_error + corner))
            local_error = max(local_error, upper_float(local))
        self.local_error = arb(local_error)
        self.quadrature_round = gamma(8 * L + q + 1024)
        self.remainder = (2 * (2 * arb(a)) ** (2 * q) * self.step ** (2 * q + 1)
                          * math.factorial(q) ** 4
                          / ((2 * q + 1) * math.factorial(2 * q) ** 3))

    def slab_bound(self, q_approx, step_index):
        # All final power, weight and sum terms are nonnegative.
        q = ((arb(q_approx) + arb(2) ** -880) * self.weight_ratio
             / (1 - self.quadrature_round))
        edge_error = self.local_error + arb(2).sqrt() * (step_index - 1) * self.drift
        flux = q.sqrt() + self.step.sqrt() * edge_error
        return (self.step * (flux ** 2 + self.remainder)).sqrt()

    def endpoint_probability_errors(self, steps, W):
        if not steps * self.drift < 1:
            raise ValueError("Compact arithmetic bound cannot close the norm induction")
        tail_amp = 2 * steps * self.tail
        float_amp = steps * self.arithmetic
        total_amp = tail_amp + float_amp
        truncation = 2 * tail_amp + tail_amp ** 2
        rounding = (2 * (1 + tail_amp) * float_amp + float_amp ** 2
                    + gamma(1024) * ((1 + total_amp) ** 2 + 1) + arb(2) ** -880)
        rounding += steps * self.step * W * arb(2) ** -49
        return upper_float(truncation), upper_float(rounding)


def support_upper(t, R):
    first = R + 1
    ratio = 4 * arb(t) / (first + 1)
    if ratio >= 1:
        return 1.0
    tail = (4 * arb(t)) ** first / math.factorial(first) / (1 - ratio)
    return min(1.0, upper_float(tail ** 2))


def confidence(samples, allowance, delta, lower, upper):
    """Certified scalar reductions and endpoints with an upper bound on input error."""
    n = len(samples)
    scale = 2 ** 52
    fixed = np.rint(samples * scale).astype(np.int64).tolist()
    total = sum(fixed)
    total_squares = sum(value * value for value in fixed)
    mean = arb(total) / (n * scale)
    variance = arb(n * total_squares - total * total) / (n * (n - 1) * scale ** 2)
    std = variance.sqrt()
    quantization = arb(1) / scale
    if np.ndim(allowance) == 0:
        mean_error = arb(float(allowance)) + quantization
        rms_error = mean_error * (arb(n) / (n - 1)).sqrt()
    else:
        errors = [arb(float(item)) + quantization for item in allowance]
        mean_error = sum(errors) / n
        rms_error = (sum(item ** 2 for item in errors) / (n - 1)).sqrt()
    span = arb(upper) - arb(lower)
    delta = arb(str(delta))
    log = (8 / delta).log()
    h = span * ((4 / delta).log() / (2 * n)).sqrt()
    e = (2 * log / n).sqrt() * (std + rms_error)
    e += 7 * span * log / (3 * (n - 1))
    radius = min(upper_float(h), upper_float(e)) + mean_error
    return dict(mean=float(mean), stderr=float(std / arb(n).sqrt()), mean_error=upper_float(mean_error),
                lo=max(lower, -upper_float(radius - mean)), hi=min(upper, upper_float(mean + radius)),
                hoeffding=upper_float(h), bernstein=upper_float(e), radius=upper_float(radius))
