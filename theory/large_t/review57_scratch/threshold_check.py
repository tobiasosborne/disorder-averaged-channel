"""Referee recomputation of the confinement threshold of REPORT57 (3.1) from its inputs.
Independent of scratch57/gaussian.py: Gamma is evaluated by mpmath at 60 digits (not an interval proof;
the interval proof is endpoint.py, rerun separately). Deterministic."""
from mpmath import mp, mpf, gamma, sqrt, pi, log
mp.dps = 60
def cs(s): return 2**(-s/2)*gamma((1-s)/2)/sqrt(pi)
rows = [("11.249903", 13, ".333664", "2.683139"), ("11.249902", 13, ".333664", "2.683139"),
        ("11.25", 13, ".333664", "2.683139"),
        ("12", 7, ".5522", "2.693851"), ("11.90", 7, ".5483", "2.693851"), ("11.85", 7, ".5464", "2.693851"),
        ("11.135", 12, ".355084", "2.662343"), ("11.110", 12, ".354854", "2.6586513")]
for sig, m, lam, mu in rows:
    s = 1 - mpf(1)/m
    nu = mpf(mu)*cs(s)*mpf(lam)/mpf(sig)**s
    print(f"sigma/J={sig:>10} m={m:2d} Lambda={lam} mu={mu}  c_s={mp.nstr(cs(s),15)}  nu={mp.nstr(nu,18)}  1-nu={mp.nstr(1-nu,6)}")
# threshold: solve mu*c*Lambda*h^s = 1 for the 13 row
s = 1 - mpf(1)/13
x = (mpf("2.683139")*cs(s)*mpf(".333664"))**(1/s)
print("exact root of nu=1 for the m=13 row: sigma/J =", mp.nstr(x, 15))
# L_h monotonicity condition 1-Lambda < s/(2-s)
for m, lam in [(13, ".333664"), (7, ".5464"), (12, ".355084")]:
    s = 1 - mpf(1)/m
    print(m, "1-Lambda =", 1-mpf(lam), " s/(2-s) =", mp.nstr(s/(2-s), 8))
# prefactor U_h at the endpoint: 4 M L^-1 S (4h+1) + 4
s = 1 - mpf(1)/13  # reset: the loop above changed s
h = 1/mpf("11.249903"); M = 1/sqrt(2*pi); lam = mpf(".333664")
nu = mpf("2.683139")*cs(s)*lam*h**s
S = 4*mpf(3)**54/(1-nu)
print("U_h at endpoint =", mp.nstr(4*M/lam*S*(4*h+1)+4, 8), " rate per unit d = ", mp.nstr(-log(nu)/2, 8))
