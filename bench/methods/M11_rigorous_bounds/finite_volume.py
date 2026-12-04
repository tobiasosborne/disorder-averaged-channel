"""A certified one-site criterion and a real-energy dimer quadrature toy."""
import csv
from time import perf_counter

from flint import arb

from bounds import decimal_endpoint

ZERO, ONE, HALF = arb(0), arb(1), arb("0.5")
STEP = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def neighbors(site):
    return {(site[0] + dx, site[1] + dy) for dx, dy in STEP}


def bonds(sites):
    return sum(len(neighbors(site) - sites) for site in sites)


def enlarged(sites):
    return sites.union(*(neighbors(site) for site in sites))


def primitive(x, s):
    def at(point):
        return abs(point) ** (1 - s) / (1 - s) * point.sgn()
    return at(x.lower()).union(at(x.upper()))


def dimer_moment(w, s, cells, diagonal=False):
    """Enclose the integral at E=0, using evenness in the second potential."""
    lam = arb(w) / 2
    half_step = lam / (2 * cells)
    moment = ZERO
    for j in range(cells):
        mid = (2 * j + 1) * half_step
        v = arb(mid, half_step.upper())
        if lam * v.upper() <= HALF:
            integrand = abs(arb(1, (lam * v.upper()).upper())) ** (-s)
        else:
            assert v > ZERO
            integrand = (primitive(lam * v - 1, s) - primitive(-lam * v - 1, s)) / (2 * lam * v)
            assert integrand > ZERO, (j, integrand)
        if diagonal:
            integrand *= v.abs_lower().union(v.abs_upper()) ** s if v > ZERO else (
                ZERO.union(v.abs_upper() ** s)
            )
        moment += integrand
    return moment / cells


def one_site_moment(energy, width, s):
    e, lam = arb(energy), arb(width) / 2
    return (primitive(lam - e, s) - primitive(-lam - e, s)) / (2 * lam)


def toy():
    s = HALF
    single = {(0, 0)}
    pair = {(0, 0), (1, 0)}
    with open("finite_volume.csv", "w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["case", "W", "E", "s", "cells", "lo", "hi", "wall_s"])
        def record(case, w, energy, cells, value, elapsed):
            writer.writerow([case, w, energy, 0.5, cells,
                             decimal_endpoint(value.lower(), -1), decimal_endpoint(value.upper(), 1),
                             f"{elapsed:.6g}"])

        for w in (8, 16, 64, 128, 256, 1024):
            start = perf_counter()
            # ASFH (B.5), integrating min(1, 4/(lambda*t)).
            two_site = (8 / arb(w)) ** s / (1 - s)
            for energy in (0, w / 2 + 4):
                moment = one_site_moment(energy, w, s)
                prefactor = bonds(enlarged(single)) * bonds(single) * two_site
                record("ASFH (1.9) singleton", w, energy, 0, prefactor * moment,
                       perf_counter() - start)
            if w not in (8, 16):
                continue
            for cells in ((64, 256, 1024, 4096) if w == 8 else (256, 1024, 4096)):
                start = perf_counter()
                off = dimer_moment(w, s, cells)
                diag = dimer_moment(w, s, cells, diagonal=True)
                record("dimer off-diagonal moment", w, 0, cells, off, perf_counter() - start)
                record("dimer diagonal moment", w, 0, cells, diag, perf_counter() - start)
                criterion = bonds(enlarged(pair)) * two_site * 3 * (
                    (off + diag).max(one_site_moment(0, w, s))
                )
                record("ASFH (1.9) dimer", w, 0, cells, criterion, perf_counter() - start)


if __name__ == "__main__":
    toy()
