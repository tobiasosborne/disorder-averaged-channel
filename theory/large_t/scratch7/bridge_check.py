"""Rejection-disintegrated uniform bridge. Last increment completes the sum."""
import numpy as np
from pathlib import Path
rng=np.random.default_rng(90793)
for d in [2,4,6,8,10,12,14,16,18]:
    qs=[]
    for _ in range(64):
        walk=np.cumsum(rng.uniform(-1,1,(4096,d-1)),axis=1)
        walk=walk[abs(walk[:,-1])<1]
        z=np.column_stack([np.zeros(len(walk)),walk,np.zeros(len(walk))])
        qs.extend((z[:,:-1]+z[:,1:]).max(axis=1)-2*z.min(axis=1))
    print(d,len(qs),np.quantile(qs,[.25,.5,.75]),flush=True)
