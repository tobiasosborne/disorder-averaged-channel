"""Full surface load ball at E=0. Inner ring r=20 contains the detector square."""
import sys,csv
import numpy as np
from scipy import linalg,sparse
from shells import layer
def bonds(inner,outer):
    ids={p:j for j,p in enumerate(outer)}
    rows=[];cols=[]
    for j,(x,y) in enumerate(inner):
        for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
            if p in ids: rows.append(j);cols.append(ids[p])
    return sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(inner),len(outer)))
writer=csv.writer(sys.stdout);writer.writerow(['seed','rate','L','diameter','centre_norm','open_offset'])
for rate in [1.,.3,.1]:
    b=rate/2
    for seed in range(510000,510004):
        rng=np.random.default_rng(seed)
        for L in range(201):
            sites=layer(L)
            V=2.309*rng.standard_normal(len(sites))
            if L<=20:continue
            if L==21:
                inward=bonds(layer(20),sites)
                k=np.diag(1/(V-1j*b)); u=inward@k
                load=u@inward.T
            else:
                k=linalg.inv(np.diag(V-1j*b)-T.T@(k@T))
                u=w@k
                load=load+u@w.T
            T=bonds(sites,layer(L+1))
            w=u@T
            B=b*np.eye(T.shape[1])+T.T@(k.imag@T)
            half=linalg.solve(B,w.T,assume_a='pos').T*.5
            width=2*linalg.eigvalsh(half@w.conj().T,subset_by_index=[79,79])[0]
            offset=1j*half@w.T
            writer.writerow([seed,rate,L,width,np.linalg.norm(load+offset,2),np.linalg.norm(offset,2)])
            if width<1e-3:break
        else: raise RuntimeError("diameter not attained")
        sys.stdout.flush()
