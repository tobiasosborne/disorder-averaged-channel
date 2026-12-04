"""Deterministic bounds for the uniform law, with outward-rounded CSV endpoints."""
import csv
from decimal import Decimal
from math import factorial
from pathlib import Path
from time import perf_counter

from flint import arb, ctx

ctx.prec = 192
RADII = (0, 3, 10)
GRID = (1, 2, 4, 8, 16)
EXTRA = (32, 64, 128, 256, 1024)
TIMES = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256)
METHOD = "M11_rigorous_bounds"
ZERO, ONE = arb(0), arb(1)

with Path("saw_counts.csv").open() as stream:
    COUNTS = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(stream)]
assert [row["total"] for row in COUNTS[:9]] == [1, 4, 12, 36, 100, 284, 780, 2172, 5916]
for r in RADII:
    assert all(row[f"R{r}"] == 0 for row in COUNTS[:r + 1])
    assert COUNTS[r + 1][f"R{r}"] == 4


def decimal_endpoint(value, offset):
    """Signed decimal conversion via Arb's guaranteed enclosing decimal ball."""
    if value.is_zero():
        return "0"
    if value == ONE:
        return "1"
    midpoint, radius, exponent = value.mid_rad_10exp(18)
    return f"{midpoint + offset * radius}e{exponent}"


def probability_endpoint(value, offset):
    text = decimal_endpoint(value, offset)
    if Decimal(text) >= 1:
        return "1"
    if Decimal(text) <= 0:
        return "0"
    return text


def unit_interval(value):
    return value.max(ZERO).min(ONE)


def square_positive(value):
    return value.max(ZERO) ** 2


def local_loss(t, radius, w):
    """Bounds from hopping paths, slice Duhamel, and local spectral moments."""
    d = radius + 1
    lead = t**d / factorial(d)
    # Exact I_d I_0 remainder, using Arb to enclose the subtraction.
    remainder = (2 * t).bessel_i(d) * (2 * t).bessel_i(0) - lead
    mean_lead = lead * (1 - (w * t) ** 2 / (12 * (d + 2)))
    lo = 4 * square_positive(mean_lead - remainder)
    hi = 4 * lead**2

    if radius == 0:
        lo = lo.max(4 * t**2 - (7 + w**2 / 18) * t**4)
        if 2 * t <= arb.pi() / 2:
            hi = hi.min((2 * t).sin() ** 2)
    return unit_interval(lo), unit_interval(hi)


def free_loss(t, radius):
    return unit_interval(1 - sum(
        (1 if n == 0 else 2) * (2 * t).bessel_j(n)**2
        for n in range(radius + 1)
    )**2)


def free_comparison(t, w, p_free):
    delta = t * w / arb(12).sqrt()
    p_free = unit_interval(p_free)
    escaped = p_free.sqrt()
    retained = unit_interval(1 - p_free).sqrt()
    lo = square_positive(escaped - delta).max(1 - (retained + delta) ** 2)
    hi = ((escaped + delta) ** 2).min(1 - square_positive(retained - delta))
    return unit_interval(lo), unit_interval(hi)


def ids_jensen(t, w):
    # The law is symmetric under H -> -H up to a bipartite gauge.
    lam = w / 2
    m2 = 4 + lam**2 / 3
    m4 = 36 + 16 * lam**2 / 3 + lam**4 / 5
    quadratic = t**2 * m2 / 2
    lo = 1 - quadratic
    hi = lo + t**4 * m4 / 24
    diagonal = (lam * t).sin() / (lam * t)
    hopping_tail = (2 * t).bessel_i(0) ** 2 - 1
    minimum_modulus = lo.max(-hi).max(abs(diagonal) - hopping_tail).max(ZERO)
    return unit_interval(1 - minimum_modulus**2)


def rare_free_event(t, w, p_free):
    # On a near-zero-potential box, compare each projection to the free state
    # using Duhamel and the exponentially weighted one-sided propagation bound.
    def lower_projection(prob):
        if not prob > ZERO:
            return ZERO
        amplitude = prob.sqrt()
        epsilon = (w / 2).min(amplitude / (4 * t))
        length = max(0, int(3 * float(t)))
        while not w * t * (2 * t * arb(1).sinh() - length - 1).exp() <= amplitude / 4:
            length += 1
        return (2 * epsilon / w) ** ((2 * length + 1) ** 2) * prob / 4

    return lower_projection(p_free), lower_projection(1 - p_free)


def fmm(width, radius):
    w = arb(width)
    lam = w / 2
    if lam <= arb(1).exp():
        return ONE, ZERO, ONE, ONE
    s = 1 - 1 / lam.log()
    q = arb(1).exp() * lam.log() / lam
    block = q ** COUNTS[-1]["n"] * COUNTS[-1]["total"]
    if not block < ONE:
        return ONE, s, q, block
    q_powers = [q ** row["n"] for row in COUNTS]
    prefix = sum(row[f"R{radius}"] * factor for row, factor in zip(COUNTS, q_powers))
    tail = block / (1 - block) * sum(
        row["total"] * factor for row, factor in zip(COUNTS[1:], q_powers[1:])
    )
    # Clipping the ratio before spectral averaging tracks the exact product
    # tail of the independent Pareto variables dominating each path's factors.
    log_lam = lam.log()
    clipped_prefix = ZERO
    for row in COUNTS[1:]:
        n = row["n"]
        if row[f"R{radius}"] == 0:
            continue
        argument = n * log_lam
        term, partial_sum = ONE, ONE
        for k in range(1, n + 1):
            term = term * argument / k
            partial_sum += term
        clipped_prefix += row[f"R{radius}"] * partial_sum / lam**n
    tail_ratio = 1 / ((2 * arb.pi() * len(COUNTS)).sqrt() * (1 - 1 / log_lam))
    ordinary = (1 + 8 / w) * (prefix + tail)
    clipped = 2 * (1 + 8 / w) * (clipped_prefix + tail * tail_ratio)
    return unit_interval(ordinary.min(clipped)), s, q, block


def dephased_lower(w, radius):
    if radius == 0:
        return 64 / (168 + 4 * w**2 / 3)
    inverse = 1 + sum((w + 7) ** (2 * (radius + 1 - abs(k))) for k in range(-radius, radius + 1))
    return 1 / inverse


def finite_bounds(width, radius, time, rare=True):
    w, t = arb(width), arb(time)
    if t.is_zero():
        return ZERO, ZERO, "initial state is in the box"
    p_free = free_loss(t, radius)
    if w.is_zero():
        return p_free, p_free, "free Bessel identity"
    local_lo, local_hi = local_loss(t, radius, w)
    duhamel_lo, duhamel_hi = free_comparison(t, w, p_free)
    low = local_lo.max(duhamel_lo)
    high = local_hi.min(duhamel_hi).min(ids_jensen(t, w)).min(fmm(width, radius)[0])
    notes = ""
    if rare and (not low > ZERO or not high < ONE):
        rare_lo, rare_pin = rare_free_event(t, w, p_free)
        low = low.max(rare_lo)
        high = high.min(1 - rare_pin)
        parts = []
        if rare_lo > ZERO and not local_lo.max(duhamel_lo) > ZERO:
            parts.append(f"log10 rare lower={float(rare_lo.log() / arb(10).log()):.1f}")
        if rare_pin > ZERO and not high < ONE:
            parts.append(f"log10 rare retained floor={float(rare_pin.log() / arb(10).log()):.1f}")
        notes = "; ".join(parts)
    return low, high, notes


def save_bounds():
    header = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes"
    with Path("results.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header.split(","))
        for w in GRID + EXTRA:
            for r in RADII:
                for t in TIMES + ("inf",):
                    start = perf_counter()
                    if t == "inf":
                        lo, hi = dephased_lower(arb(w), r), fmm(w, r)[0]
                        variant, notes = "cesaro-envelope", "Cesaro infinite-time escape"
                    else:
                        lo, hi, notes = finite_bounds(w, r, t)
                        variant = "finite-time-envelope"
                    assert not lo > hi, (w, r, t, lo, hi)
                    writer.writerow([
                        METHOD, variant, "uniform", w, r, "A", t, "",
                        probability_endpoint(lo.lower().max(ZERO), -1),
                        probability_endpoint(hi.upper().min(ONE), +1),
                        "rigorous", f"{perf_counter() - start:.6g}", notes,
                    ])


def save_thresholds():
    with Path("fmm.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["W", "R", "s", "q", "block", "all_time_upper"])
        for w in GRID + EXTRA:
            for r in RADII:
                hi, s, q, block = fmm(w, r)
                writer.writerow([w, r, float(s), float(q), float(block),
                                 probability_endpoint(hi.upper().min(ONE), +1)])
    with Path("thresholds.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["criterion", "W_bracket_lo", "W_bracket_hi"])
        for label, func in [
            ("Schenker with mu upper 2.6586513", lambda w: arb("2.6586513") * arb(1).exp() * (w / 2).log() / (w / 2) / 2),
            ("Schenker with Couronne upper 2.662342426", lambda w: arb("2.662342426") * arb(1).exp() * (w / 2).log() / (w / 2) / 2),
            ("18-step geometric convergence", lambda w: fmm(w, 0)[3] / 2),
            *((f"R={r} escape <= 0.5", lambda w, r=r: fmm(w, r)[0]) for r in RADII),
        ]:
            left, right = 32000, 1024000
            assert func(arb(left) / 1000) > arb(0.5)
            assert func(arb(right) / 1000) < arb(0.5)
            while right - left > 1:
                middle = (left + right) // 2
                value = func(arb(middle) / 1000)
                if value < arb(0.5):
                    right = middle
                elif value > arb(0.5):
                    left = middle
                else:
                    raise RuntimeError("Threshold bracket needs more precision")
            writer.writerow([label, f"{left/1000:.3f}", f"{right/1000:.3f}"])


if __name__ == "__main__":
    save_bounds()
    save_thresholds()
