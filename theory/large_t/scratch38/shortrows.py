from remainder import *
from pathlib import Path
C=dict((int(k),Q(v)) for k,v in (s.split() for s in (Path(__file__).parent/'taylor34.out').read_text().splitlines()))
a=C[22]
assert C[24]==a*(-Q(23,144)-Q(11,156)*w*w)
co=assemble()
for p,q in [('.50','.51'),('.80','.81'),('1','1.001')]:
    p,q=Q(p),Q(q)
    r=sum(v*q**k for k,v in co.items())+(8*q)**61/factorial(61)/(1-8*q/62)
    l=sum(v*(p if v>0 else q)**k for k,v in C.items())-r
    u=sum(v*(q if v>0 else p)**k for k,v in C.items())+r
    print(p,q,(l*10**26).__floor__(),(u*10**26).__ceil__(),'units 1e-26')
