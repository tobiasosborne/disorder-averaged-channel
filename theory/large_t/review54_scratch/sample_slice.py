"""Run unmodified draw() on a disjoint range, preserving the original PRNG stream."""
import csv,math,sys
import numpy as np
from sample import draw
base=54004
start,stop=map(int,sys.argv[1:])
rng=np.random.default_rng(base)
writer=csv.writer(sys.stdout)
for i in range(stop):
    t=-math.log1p(-rng.random())/.03
    u,ua=rng.random(2)
    if i<start: continue
    seed=base*10000+2*i+1
    site,patch,L=draw(t,u,seed,2.309)
    sa,pa,La=draw(t,ua,seed+1,2.309)
    writer.writerow([i,t,u,ua,seed,seed+1,*site,*patch,L,*sa,*pa,La])
    sys.stdout.flush()
