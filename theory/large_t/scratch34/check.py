"""Arithmetic checks only. The source Riccati logarithms are uncertified."""
from math import exp, log, sqrt
from pathlib import Path
src = Path(__file__).resolve().parents[1] / "scratch32" / "benchmark-fine.txt"
vals = {}
for line in src.read_text().splitlines():
    if line and not line.startswith("#"):
        h, mesh, radius, order, d, x, fine, *other = map(float, line.split())
        if int(d) == 1000:
            vals[x] = fine
scale = 1.308637871050
for x, val in sorted(vals.items()):
    if x > 0 and x < 1.5:
        cdf = sum((1-4*(j*x)**2)*exp(-2*(j*x)**2) for j in range(-50, 51))
        print(f"xi={x:.12g}, Riccati={exp(val-vals[0]):.8g}, F={cdf:.8g}")
print("shear half-band in xi", 300*log(1002)/(scale*sqrt(999)))
