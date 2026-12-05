"""Exact structural checks on archived Hermite checkpoints and printed endpoints."""
from collections import defaultdict
import csv
from fractions import Fraction as Q
from pathlib import Path
p=Path(__file__).parent
S=2**48
SC=10**9
masses=defaultdict(lambda: [0]*12)
upper=defaultdict(lambda: [0]*12)
count=0
for line in (p/'prefix.out').read_text().splitlines():
    tag,*data=line.split()
    if tag=='P':
        i,x,y,l,u=map(int,data)
        assert 0<=u-l<=1
        masses[i][min(11,x)]+=l
        upper[i][min(11,x)]+=u
    if tag=='U':
        i,*norm=map(int,data)
        assert sum(k*k for k in norm)<2*S*S
        for j,k in enumerate(norm):
            assert Q(masses[i][j],SC)<=Q(k*k,S*S)
            assert Q(upper[i][j],SC)>=Q(max(0,k-1)**2,S*S)
        count+=1
assert count==39
print('39 exact site-mass / shell-norm cross-checks and squared-norm range bounds')
with open(p/'finite.csv') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==216
for row in rows:
    a,b,w=[int(row[k]) for k in ('low_1e5','high_1e5','width_1e5')]
    assert a<=b and b-a==w
print('216 signed interval widths verified')
for path,N in [('rate1.csv',800),('rate03.csv',800),('rate01.csv',600),('rate003.csv',360)]:
    rows=list(csv.DictReader(open(p/path)))
    assert len(rows)==N and {int(r['index']) for r in rows}==set(range(N))
    assert all(abs(int(r['px']))<=11 and abs(int(r['py']))<=11 for r in rows)
print('2560 sample records, with paired square comparison')
