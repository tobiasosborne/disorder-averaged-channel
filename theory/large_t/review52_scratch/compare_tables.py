"""Reaggregate the archived text tables using the referee's diagnostic replays."""
import csv
import re
from collections import defaultdict
from pathlib import Path
import numpy as np

here = Path(__file__).resolve().parent
def diagnostics(path):
    with path.open() as f:
        rows = csv.reader(f)
        next(rows)
        return [r for r in rows if r[5] != 'seconds']

def main():
    grouped = defaultdict(list)
    for name in ('cylinder', 'diamond', 'deep'):
        replay = diagnostics(here/(name+'.csv'))
        assert replay == diagnostics(here.parent/'scratch52'/(name+'.csv'))
        print(f'{name}: all {len(replay)} non-timing rows matched')
        for _, seed, size, depth, b, label, *vals in replay:
            grouped[name,int(size),int(depth),float(b),label].append(list(map(float,vals)))
    report = (here.parent/'REPORT52.md').read_text()
    cyl, dia = [x.split('\n\n')[0].splitlines()[2:] for x in
                (report[report.index('| '+r'\(b/J\)'+' | Diagonal quantiles'):],
                 report[report.index('| '+r'\(b/J\)'+' | '+r'\(r\)'):])]
    for row in cyl:
        height, quantiles, length, one, two = row.strip('| ').split(' | ')
        b = float(height)
        observed = lambda L, tag: np.array(grouped['cylinder',L,768,b,tag])
        assert tuple(round(v,3) for v in np.median(observed(128,'diag_quantiles'),axis=0)) == tuple(map(float,re.findall(r'[\d.]+',quantiles)))
        for tag, cell in [('one_cut',one), ('two_seams',two)]:
            data = [int(x) for L in (64,128) for x in observed(L,tag).max(axis=0)]
            assert data == list(map(int,re.findall(r'\d+',cell)))
        d = (4,8,12,16,24,32)
        y = [np.mean(observed(128,f'log_abs_d{k}')[:,0]) for k in d]
        assert round(-1/np.polyfit(d,y,1)[0],2)==float(length)
    for row in dia:
        height, radius, *cells = row.strip('| ').split(' | ')
        b,r = float(height),int(radius)
        for tag, cell in zip(['j8','j16',f'j{r//2}','full','two_seams'],cells):
            labels = [tag] if tag=='two_seams' else [f'edge{i}_{tag}' for i in range(4)]
            max_rank = max(x[1] for l in labels for x in grouped['diamond',r,48,b,l])
            assert max_rank==int(cell)
    print(f'Printed table entries checked on {len(cyl)} cylinder and {len(dia)} diamond rows.')
    for f in ('baseline01','baseline003'):
        with (here/(f+'.csv')).open() as source:
            rows = list(csv.DictReader(source))
        elapsed = sum(float(r['seconds']) for r in rows)
        print(f, 'seed', rows[-1]['seed'],'stop',rows[-1]['L'],'s',elapsed)
if __name__=='__main__':
    main()
