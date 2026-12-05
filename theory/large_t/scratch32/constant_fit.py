"""Uncertified extrapolations for the boundary pairing; no error theorem."""
from pathlib import Path
import re
import sys
import numpy as np

for name in sys.argv[1:]:
    path=Path(name)
    pairs=re.findall(r'iterates=(\d+) pairing=[\d.eE+-]+ c=([\d.eE+-]+)',path.read_text())
    N,c=np.array(pairs,dtype=float).T
    print(path.name)
    for lower,upper,degree in [(256,2048,1),(512,2048,1),(256,2048,2),
                               (512,4096,1),(1024,4096,1),(512,4096,2)]:
        take=(N>=lower)&(N<=upper)
        if sum(take)<=degree:
            continue
        p=np.polynomial.polynomial.polyfit(N[take]**-.5,c[take],degree)
        print(f'{lower}..{upper}, degree {degree}, c={p[0]:.10g}')
