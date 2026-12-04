"""Outward endpoints and explicit rank-one resolvent insertion."""
import csv
from math import comb

from flint import arb, fmpq as Q

from moments import BENCH


def decimal_rational(value, upward, digits=24):
    point = value.upper() if upward else value.lower()
    rational = point.fmpq()
    numerator = int(rational.numerator)*10**digits
    denominator = int(rational.denominator)
    integer = -((-numerator)//denominator) if upward else numerator//denominator
    return Q(integer, 10**digits)


def probability_text(value, upward, digits=24):
    rational = decimal_rational(value, upward, digits)
    integer = int(rational*10**digits)
    integer = max(0, min(10**digits, integer))
    return f"{integer//10**digits}.{integer%10**digits:0{digits}d}".rstrip("0").rstrip(".")


def high_disorder(w):
    with (BENCH/"methods/M11_rigorous_bounds/saw_counts.csv").open() as stream:
        counts = [{key: int(value) for key, value in row.items()} for row in csv.DictReader(stream)]
    if w <= 2:
        return None
    floors = []
    ceilings = []
    for si in range(45, 93):
        s = Q(si, 100)
        q = ((-arb(s)*(arb(w)/2).log()).exp())/(1-arb(s))
        length = len(counts)-1
        tail_block = counts[-1]["total"]*q**length
        if not tail_block < 1:
            continue
        path_total = sum(row["total"]*q**row["n"] for row in counts[1:])
        tail = tail_block*path_total/(1-tail_block)
        cap = ((1+arb(8)/w)*(path_total+tail)).upper()
        p = 2/arb(s)
        cap_power = (p*cap.log()).exp()
        # The tangent at cap is a global affine minorant on x >= 0:
        # it meets the convex branch and has intercept at most f(0)=1.
        if cap_power > p-1:
            value = 1/(1+cap_power)
            floors.append((value, s, cap, q))
        alpha = arb(s)/2
        constant = (alpha*alpha.log()+(1-alpha)*(1-alpha).log()).exp()
        outside = sum(row["R3"]*q**row["n"] for row in counts[1:])+tail
        ceilings.append(((1+arb(8)/w)*constant*outside, s, constant))
    if not floors:
        return None
    return (max(floors, key=lambda x: x[0].lower()),
            min(ceilings, key=lambda x: x[0].upper()))


def weak_bound(w, s):
    """ASFH (B.5), integrated as a fractional moment at real energy."""
    return ((arb(8)/w).log()*s).exp()/(1-s)


def edge(w):
    """Finite-volume criterion (1.9), uniformly over all depleted subsets."""
    side = 131072
    tile = 32
    s = arb(Q(1, 4))
    alpha = arb(Q(1, 8*tile))
    gap = arb(Q(4, 9*tile**2)).min(arb(w)/16)
    interval_width = gap/2
    perturbed_gap = gap/2 - 2*(alpha.cosh()-1)
    assert perturbed_gap > gap/4
    good_entry = (-(side//2-1)*alpha).exp() * 4/gap
    # Binomial tail counts fewer than 1/4 of the tile sites as high.
    num_sites = tile**2
    bad = arb(Q((side//tile)**2 * sum(comb(num_sites, k) for k in range(num_sites//4)),
                2**num_sites))
    moment_bound = (good_entry.log()*s).exp() + weak_bound(w, 2*s).sqrt()*bad.sqrt()
    # |Gamma(Lambda)| = 4*side; adding one layer increases this by at most 16.
    contraction = (4*side+16)*(4*side)*weak_bound(w, s)*moment_bound
    assert contraction < arb(Q(1, 2))
    hop = side+2
    ratios_cap = 4 * weak_bound(w, s) * 12 * (2*hop+1)**2 * interval_width/w

    trial_side = 1024
    assert 2*arb.pi()**2/(trial_side+1)**2 < interval_width/4
    log_mass = (trial_side**2*(interval_width/(4*w)).log()
                - arb(2*trial_side**2).log())
    # Markov at threshold 2*cap/m. For threshold >=1, 1+threshold^(2/s)
    # is bounded by 2*threshold^(2/s). Keeping logs avoids million-digit subtraction.
    log_threshold = (2*ratios_cap).log() - log_mass
    assert log_threshold > 0
    log_deficit = log_mass - arb(4).log() - (2/s)*log_threshold
    power = int((-log_deficit/arb(10).log()).upper().ceil().unique_fmpz())
    return dict(contraction=float(contraction.upper()), width=float(interval_width),
                power=power, log10_mass=float(log_mass/arb(10).log()),
                edge_side=side, tile_side=tile, trial_side=trial_side)
