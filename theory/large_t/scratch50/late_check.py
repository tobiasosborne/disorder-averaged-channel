"""Small third-volume comparison at Jt=64 on exactly matched field values."""
import numpy as np
from analyze import read, write, spectrum, fraction, ranks
from sample import SIGMA

batches = range(2)
count = 20
ts = 64.
out = []
volumes = {}
late_ranks = []
for side in (25,33,41):
    grams, means, obs = read(side,8,batches)
    subset = obs[:,:count,:].reshape(-1,obs.shape[-1])
    volumes[side] = subset
    if side == 41:
        best = ranks(fraction(spectrum(grams.mean(axis=0),means.mean(axis=0),(SIGMA*ts)**2)))
        print('40-field 41-square trace ranks, raw, centered, centered-squeezed, and raw-squeezed:',best.tolist())
        late_ranks.extend((ts,side,len(subset),label,*row) for label,row in
                          zip(('raw','centered','squeezed','squeezed_raw'),best))
for smaller, larger in ((25,33),(33,41)):
    for stat, k in [('normalized_raw_trace',0),('boundary_dwell',2),
                    ('boundary_gram_trace',3),('boundary_wave_probability',4)]:
        a,b = volumes[smaller][:,k],volumes[larger][:,k]
        d = b-a
        out.append((ts,smaller,larger,stat,len(d),a.mean(),b.mean(),d.mean(),d.std(ddof=1)/np.sqrt(len(d))))
        print(out[-1])
write('late_volume.csv',('time','small','large','statistic','fields','small_mean','large_mean',
                        'difference','se'),out)
write('late_ranks.csv',('time','side','fields','frame','r90','r99','r999'),late_ranks)
