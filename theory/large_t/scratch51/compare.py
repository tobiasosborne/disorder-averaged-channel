"""Independent finite-square spectral calculation on the same first benchmark field."""
import csv
import numpy as np
from scipy.linalg import eigh
from shells import build,layer
g=np.random.default_rng(510000)
v={}
for L in range(23):
    xy=layer(L)
    v.update(zip(xy,2.309*g.standard_normal(len(xy))))
xy=[p for p in v if max(map(abs,p))<=11]
H,_,Q,o,_=build(xy,v)
e,s=eigh(H.toarray())
amp=s[Q,:]*s[o,:]
proj=amp.T@amp
for name,rate in [('1',1),('.3',.3),('.1',.1),('.03',.03)]:
    f=(proj/(1+((e[:,None]-e[None,:])/rate)**2)).sum()
    with open('patch11-'+name+'.csv') as fh: row=next(csv.DictReader(fh))
    print(rate,repr(f),float(row['open'])-f)
    assert float(row['low'])<=f<=float(row['high'])
