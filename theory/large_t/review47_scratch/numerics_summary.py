"""Compute all observed comparisons from reproduction artifacts."""
from pathlib import Path
import numpy as np

replay = Path(__file__).parent / 'replay'
ref = np.load(replay/'ref.npy')[:, 1, :]
volume = np.load(replay/'volume.npy')[:, 1, :]
print('reference', ref.mean(axis=0), ref.std(axis=0, ddof=1)/np.sqrt(len(ref)))
print('paired', volume.mean(axis=0), volume.std(axis=0, ddof=1)/np.sqrt(len(volume)))
m = np.ceil(64/np.array([.3,.1,.03])).astype(int)
count = 0
for n in (4,8,16):
    for mode in ('bulk', 'surface'):
        run = np.load(replay/f'patch_{mode}_{n}.npz')
        errors = run['tree']-ref.mean(axis=0), run['plain'].mean(axis=0)-ref.mean(axis=0)
        print(mode, n, 'queries', int(run['root'])*m, *errors)
        count += int(np.sum(np.abs(errors[0]) > np.abs(errors[1])))
for n, b, r, pilot, complete, remainder, val, iid, *_ in np.loadtxt(replay/'pilot.log'):
    m = int(np.ceil(64/b))
    j = [.3,.1,.03].index(b)
    assert (r * m + pilot) == (complete * m + remainder)
    ed = ref[:, j]
    scale = ed.std(ddof=1)/np.sqrt(complete)
    print('response', n, b, 'queries', int(r*m+pilot),
          val-ed.mean(), iid-ed.mean(), 'ratio to iid RMS', abs(val-ed.mean())/scale)
    count += int(abs(val-ed.mean()) > abs(iid-ed.mean()))
assert count == 27
print(f'Lower plain discrepancy in {count}/27 comparisons')
