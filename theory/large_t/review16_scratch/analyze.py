from pathlib import Path
import numpy as np
rng=np.random.default_rng(16778)
def crossings(block, logs):
    res=[]
    for row in block:
        vals=row[1:]/row[0]
        ids=np.flatnonzero(vals>=.5)
        if not len(ids) or ids[0]==0:
            res.append(np.nan)
            continue
        j=ids[0]
        res.append(logs[j-1]+(.5-vals[j-1])*(logs[j]-logs[j-1])/(vals[j]-vals[j-1]))
    return np.array(res)
for path in sorted(Path(__file__).parent.glob('run*.npz')):
    dat=np.load(path)
    blocks,logs=dat['blocks'],dat['logs']
    S=blocks[:,:,0]
    z=crossings(blocks.mean(0),logs)
    bs=np.array([crossings(blocks[rng.integers(len(blocks),size=len(blocks))].mean(0),logs) for _ in range(500)])
    print(path.stem)
    for i,d in enumerate(dat['ds']):
        print('%2d %.4g %.2f (%.2f,%.2f) %.2f'%(d,S[:,i].mean(),z[i],*np.nanpercentile(bs[:,i],[10,90]),S[:,i].max()/S[:,i].sum()))
