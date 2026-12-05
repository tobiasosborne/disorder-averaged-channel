"""Match archived rows to replay and recompute all paired summaries."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

here = Path(__file__).resolve().parent
archive = here.parent/'scratch51'
replay = here/'replay'

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))

def compared(name, skip, tol=5e-14):
    source, rerun = read(archive/name), read(replay/name)
    assert len(source)==len(rerun)
    for r,s in zip(source,rerun):
        for k in r:
            if k in skip:
                continue
            if r[k] != s[k]:
                assert abs(float(r[k])-float(s[k])) < tol, (name,k,r[k],s[k])
    return len(source)

for tag, rate, count in [('1','1',32),('03','.3',12),('01','.1',4),('003','.03',2)]:
    sample_path = 'rate'+tag+'.csv'
    tests = compared(sample_path, {'seconds'})
    compared('patch11-'+rate+'.csv', {'seconds'})
    grouped = defaultdict(list)
    for row in read(replay/sample_path):
        grouped[row['seed']].append(row)
    assert len(grouped) == count
    def width(row):
        return F(row['high'])-F(row['low'])
    final = {seed: rows[-1] for seed,rows in grouped.items()}
    for rows in grouped.values():
        assert all(width(r)>F('.001') for r in rows[:-1])
        assert width(rows[-1])<=F('.001')
    counts = sorted(Counter(int(r['L']) for r in final.values()).items())
    name = 'rounded'+tag+'.csv'
    if (replay/name).is_file():
        compared(name, {'extra_seconds'})
    samples = [float(r['sample']) for r in read(archive/name)]
    patch = {r['seed']:r for r in read(archive/('patch11-'+rate+'.csv'))}
    lo, hi = [], []
    for seed, r in final.items():
        lo.append(F(r['low'])-F(patch[seed]['high']))
        hi.append(F(r['high'])-F(patch[seed]['low']))
    print(rate, count, tests, counts, f'max width {float(max(map(width,final.values()))):.12g}',
          f'mean endpoints {[float(mean(F(r[k]) for r in final.values())) for k in ("low","high")]}',
          f'Y {mean(samples):.12g} SE {stdev(samples)/sqrt(count):.12g}',
          f'paired {float(mean(lo)):.12g} {float(mean(hi)):.12g} strictly positive {sum(x>0 for x in lo)}')
for name in ['matrix.csv','reset.csv','tilt.csv']:
    print('matched replay', name, compared(name, {'seconds'}))

diamond, square = {}, {}
for row in read(here/'directed.csv'):
    if F(row['rate']) == F('.1'):
        dest = diamond if row['shape']=='diamond' else square
        dest[row['seed']] = [F(row['low']),F(row['high'])]
lo = [p[0]-square[k][1] for k,p in diamond.items()]
hi = [p[1]-square[k][0] for k,p in diamond.items()]
assert all(x>0 for x in lo)
assert min(lo)>F('.006')
assert F('.01020') < mean(lo) <= mean(hi) < F('.01090')
scale = 10**10
from math import floor,ceil
print('directed paired mean', f'{floor(mean(lo)*scale)/scale:.10f}', f'{ceil(mean(hi)*scale)/scale:.10f}')
for k, l, u in zip(diamond,lo,hi):
    print(k, f'{floor(l*scale)/scale:.10f}', f'{ceil(u*scale)/scale:.10f}')

original = {}
for tag in ['1','03','01','003']:
    for row in read(archive/f'rate{tag}.csv'):
        original[(F(row['rate']),row['seed'])] = row
certificates = read(here/'directed_all.csv')
assert len(certificates)==50
for row in certificates:
    old = original[(F(row['rate']),row['seed'])]
    assert row['radius'] == old['L']
    assert F(row['high'])-F(row['low']) <= F('.001')
    assert F(old['low']) <= F(row['low']) <= F(row['high']) <= F(old['high']), (row, old)
for rate in map(F,['1','.3','.1','.03']):
    rows = [r for r in certificates if F(r['rate'])==rate]
    widest = max(F(r['width']) for r in rows)
    print('directed all', rate, len(rows), f'{float(widest):.13f}')
for name in ['rounded003a.csv','rounded003b.csv','fixed1.csv','fixed03.csv','fixed01.csv']:
    skip = {'extra_seconds','seconds'}
    print('matched replay', name, compared(name, skip))
