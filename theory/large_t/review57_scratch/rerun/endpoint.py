"""Replay the three endpoint contractions with outward intervals."""
from fractions import Fraction
from mpmath import iv
from gaussian import gamma_small

iv.dps = 35
for disorder, m, loss, walk, tilt, ceiling in [
    ("11.249903", 13, ".333664", "2.683139", "0", ".999999945852"),
    ("11.135", 12, ".355084", "2.662343", ".00005", ".999975"),
    ("11.110", 12, ".354854", "2.6586513", ".00005", ".999975"),
]:
    s = 1 - 1 / iv.mpf(m)
    cs = 2 ** (-s/2) * gamma_small(Fraction(1, 2*m)) / iv.sqrt(iv.pi)
    nu = iv.mpf(walk) * iv.exp(iv.mpf(tilt)) * cs * iv.mpf(loss) / iv.mpf(disorder) ** s
    assert nu < iv.mpf(ceiling)
    print(disorder, "multiplier including tilt", nu, "below", ceiling)
