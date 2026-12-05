"""Restrict a shifted uniform grid to the first successful certificate and resolve its rank."""
import csv, sys, time
from pathlib import Path
import numpy as np
from shells import evaluate,layer
source=Path(sys.argv[1])
rows={}
for row in csv.DictReader(source.open()):
    if float(row['high'])-float(row['low'])<=.001:
        rows[int(row['seed'])]=row
out=csv.writer(sys.stdout)
out.writerow(['seed','rate','initial_L','final_L','low','high','bins','uniform','sample','extra_seconds'])
for seed,row in rows.items():
    if len(sys.argv)>2 and seed!=int(sys.argv[2]):continue
    rate=float(row['rate']); L=int(row['L']); low=float(row['low']); high=float(row['high'])
    bins=256 if rate==1 else 4 if rate==.3 else 1
    field={};points=[]; gen=np.random.default_rng(seed)
    u=np.random.default_rng(10_000_000+seed).random()
    grid=low+(high-low)*(np.arange(bins)+u)/bins
    start=time.perf_counter()
    for r in range(281):
        fresh=layer(r); points.extend(fresh)
        field.update(zip(fresh,2.309*gen.standard_normal(len(fresh))))
        if r<=L or (r-L)%(4 if rate>=.3 else 12):continue
        p,l,h,k=evaluate(points,field,rate/2,fine=(rate>.03 or r>L+12))
        ilo=np.sum(grid<l-2e-15); ihi=np.sum(grid<=h+2e-15)
        if ilo==ihi:
            out.writerow([seed,rate,L,r,low,high,bins,u,low+(high-low)*ilo/bins,time.perf_counter()-start])
            sys.stdout.flush()
            break
    else: raise RuntimeError("unresolved")
