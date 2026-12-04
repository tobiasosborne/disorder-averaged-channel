"""One-sided certificate by integrating an angular speed-limit envelope of M01 data."""
from fractions import Fraction
from time import perf_counter

from flint import arb, ctx

from experiment import BENCH, read_rows

STEP = Fraction(1, 256)
LAST_REFERENCE = 8
RATES = (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4))


def ball(rational):
    return arb(rational.numerator) / rational.denominator


def reference_floor(w):
    started = perf_counter()
    ctx.prec = 100
    selected = [row for row in read_rows(BENCH / "reference" / "reference.csv")
                if int(row["W"]) == w and int(row["R"]) == 0 and row["init"] == "A"
                and row["dist"] == "uniform" and row["t"] != "inf"
                and Fraction(row["t"]) <= LAST_REFERENCE]
    if not selected or any(row["bound_type"] != "rigorous-probabilistic"
                           or "delta=0.001 per number" not in row["notes"] for row in selected):
        raise ValueError("Unexpected M01 confidence metadata")
    points = [(Fraction(r["t"]), ball(Fraction(r["lo"])).sqrt().asin()) for r in selected]
    windows = []
    end = max(t for t, _ in points) + Fraction(1, 2)
    for k in range(int(end / STEP)):
        left, right = k*STEP, (k+1)*STEP
        lower = arb(0)
        for t, theta in points:
            angle = (theta-ball(2*max(abs(left-t), abs(right-t)))).lower()
            if angle > 0:
                candidate = (angle.sin()**2).lower()
                lower = max(lower, candidate)
        if lower:
            windows.append((left, right, lower))
    integer_scale = 10**12
    endpoints = []
    for mean_time in RATES:
        total = arb(0)
        for left, right, lower in windows:
            mass = (-ball(left/mean_time)).exp() - (-ball(right/mean_time)).exp()
            total += lower*mass
        q = (total*integer_scale).lower().floor().unique_fmpz()
        if q is None:
            raise ArithmeticError("Could not round the Abel floor downward")
        endpoints.append((int(q), mean_time))
    floor, mean_time = max(endpoints)
    return dict(lo=f"0.{floor:012d}", T=str(mean_time), rows=len(points),
                delta=f"{len(points)/1000:.3f}", wall=perf_counter()-started)
