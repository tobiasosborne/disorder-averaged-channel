"""Exact scalar comparisons and paired-delete-one collision uncertainties."""
from collections import Counter
import csv,math,statistics
from fractions import Fraction as Q
from pathlib import Path
import sys
src=Path(__file__).resolve().parent.parent/'scratch54'
sys.path.insert(0,str(src))
import finite
here=Path(__file__).resolve().parent
arch=(src/'prefix.out').read_text().splitlines(); mine=(here/'through_one.out').read_text().splitlines()
assert arch[1:len(mine)]==mine[1:] and mine[-1].startswith('U 8 ')
print('Independently rebuilt mesh, all',len(mine)-1,'data rows identical through U 8')
k,trial=finite.read(here/'through_one.out')
p,E=trial[1]
# Axis checkerboard, independently pool even and odd x: 1 - 2 p(odd).
even=[v for (x,y),v in p.items() if not x%2]; odd=[v for (x,y),v in p.items() if x%2]
a,b = [sum(v[i] for v in even) for i in (0,1)]
c,d = [sum(v[i] for v in odd) for i in (0,1)]
l=(a-d)/(a+d)-2*E;u=(b-c)/(b+c)+2*E
print('z=1, E, parity lower and upper',float(E),float(l),float(u))
assert l>Q('-.00987') and u<Q('-.00199')
z=Q(47,10)
m,line=min((s*z*z+i,(s,i)) for s,i in finite.lines())
print('z=4.7 minimizer slope,intercept, budget',*map(str,(*line,m)))
for mult in (1,2):
    l=1-mult*m*(1-finite.cos(1)[0])
    print('late lower',float(l),math.floor(l*10**5))
print('upper bound checkerboard K',float(1-16/(36+2*Q('2.309')**2)))
s=Q(2,5)
tail=sum((1+i)**2*s**i/math.factorial(i) for i in range(4,21))+22**2*s**21/math.factorial(21)/(1-Q(1,20))
print('strong-disorder rational upper',float(8*(1+Q(1,400))*Q(1,10**6)+2*Q(22,7)*Q(1,50)**2*tail))
# Building the leave-one estimates for the paired U-statistic.
for file in ('rate1','rate03','rate01','rate003'):
    rows=list(csv.DictReader(open(src/(file+'.csv'))));n=len(rows)
    def f(prefix):
        x=[(r[prefix+'x'],r[prefix+'y']) for r in rows];cnt=Counter(x);s=sum(i*(i-1) for i in cnt.values())
        return Q(s,n*(n-1)),[Q(s-2*(cnt[t]-1),(n-1)*(n-2)) for t in x]
    x,a=f('');y,b=f('p'); diff=[u-v for u,v in zip(a,b)]
    print(file,'paired C(Abel) difference, SE',float(x-y),math.sqrt((n-1)*statistics.pvariance(diff)))
