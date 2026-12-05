from common import *
import json
ref=np.load(D/'ref32.npy')
correction=ref-np.load(D/'cv9.npy')
grid=np.concatenate([np.load(D/f'cv{i}.npy') for i in range(4)])
mu=grid.mean(0)+correction.mean(0)
se=np.sqrt(grid.var(0,ddof=1)/len(grid)+correction.var(0,ddof=1)/len(correction))
print('Combined mean',mu,'SE',se,'correction',correction.mean(0),'correction SE',correction.std(0,ddof=1)/16)
directwins=0
rows=[]
print('| Seed space | Cap | Tree minus ED | Plain minus ED | Charged queries |')
print('|---|---:|---|---|---|')
for mode in ('bulk','surface','response'):
    for n in (4,8,16):
        data=[json.loads((D/f'safe_32_{n}_{b}_{mode}.json').read_text()) for b in tree_b]
        e=np.array([v['est'] for v in data])-mu;p=np.array([v['plain'] for v in data])-mu
        q=[v['q'] for v in data]
        fmt=lambda arr:', '.join(f'{v:+.5f}' for v in arr)
        print('|',mode,'|',n,'|',fmt(e),'|',fmt(p),'|',', '.join(map(str,q)),'|')
        rows.extend(abs(e)<abs(p));directwins+=int(np.sum(abs(e+mu-ref.mean(0))<abs(p+mu-ref.mean(0))))
print('wins',sum(rows),'direct-only wins',directwins)
