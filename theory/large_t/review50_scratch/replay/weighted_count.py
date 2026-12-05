"""Counts an anisotropic *model* list using independent geometric mode laws."""
import argparse
import csv
from math import log10
from pathlib import Path
import numpy as np
from scipy.signal import lfilter

HERE = Path(__file__).resolve().parent
STEP = .05
EPS = (1.e-4, 1.e-6)

def models(means):
    means = means[means > 0]
    costs = np.log1p(1/means)
    weights = np.ceil(costs/STEP).astype(int)
    q = means/(1+means)
    expected = weights @ means
    cap = max(512, int(2*expected))
    while True:
        rows = np.zeros(cap+1)
        rows[0] = 1.
        for w, decay in zip(weights,q):
            if w > cap:
                rows *= 1-decay
                continue
            base = np.pad(rows,(0, (-(cap+1)) % w)).reshape(-1,w)
            filtered = lfilter([1-decay], [1,-decay], base, axis=0)
            rows = filtered.ravel()[:cap+1]
        cumulative = np.cumsum(rows)
        if cumulative[-1] >= 1-min(EPS):
            break
        cap *= 2
    limits = [int(np.searchsorted(cumulative,1-e)) for e in EPS]
    keys = [0]*(1+max(limits))
    keys[0] = 1
    for w in weights:
        for index in range(w,len(keys)):
            keys[index] += keys[index-w]
    return [(e, num, cumulative[num], log10(sum(keys[:num+1])),
             (np.sum(np.log1p(means))+np.log1p(-e))/np.log(10))
            for e,num in zip(EPS,limits)]

def main(prefix):
    with (HERE/f'{prefix}spectrum.csv').open() as f:
        rows = list(csv.DictReader(f))
    out = []
    for t in (4.7,6,8):
        for frame in ('raw','centered','squeezed','squeezed_raw'):
            means = np.array([float(i['eigenvalue']) for i in rows
                              if float(i['time'])==t and i['frame']==frame])
            out.extend((t,frame,*item) for item in models(means))
    with (HERE/f'{prefix}weighted_counts.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('time','frame','eps','score_cutoff','model_mass','log10_count','log10_model_lower'))
        writer.writerows(out)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prefix',default='')
    main(parser.parse_args().prefix)
