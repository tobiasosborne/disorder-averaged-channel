"""Compare complete rerun with archive; independently read fixed-height data."""
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
src=root.parent/"scratch55"
errors={}
for i in range(48):
    name=f"benchmark41/{i:03}.npz"
    with np.load(root/name) as rep, np.load(src/name) as old:
        for key in ("plateau","curve","hist","profile","moments","tails"):
            diff=np.max(abs(rep[key]-old[key]))
            errors[key]=max(errors.get(key,0),diff)
print("48 side-41 fields, maximum absolute replay differences",errors)
x=np.stack([np.load(f)["values"] for f in sorted((src/"resolvent").glob("*.npz"))])
def statistic(p):
    z=p[:,1,:,1,:]/p[:,1,:,0,:]
    return np.stack((z[2]-z[0],z[3]-z[2]))
val=statistic(x.mean(0))
loo=np.stack([statistic(np.delete(x,i,axis=0).mean(0)) for i in range(len(x))])
se=np.sqrt(11*np.mean((loo-loo.mean(0))**2,axis=0))
for d in range(2):
    k,j=np.unravel_index(abs(val[d]).argmax(),val[d].shape)
    print("square ratio change",d,k,j,val[d,k,j],se[d,k,j])
z=x[:,2,1,:,0,0]
print("point maximum 41-69",np.max(abs(val[0,:,0])))
for name in ("rows",):
    archived=np.stack([np.load(f)[name] for f in sorted((src/"sweep").glob("*.npz"))])
    rerun=np.stack([np.load(f)[name] for f in sorted((root/"sweep").glob("*.npz"))])
    assert np.array_equal(np.isnan(archived),np.isnan(rerun))
    assert np.array_equal((archived[...,1]-archived[...,0])<=.01,(rerun[...,1]-rerun[...,0])<=.01)
    print("eight sweep fields, same evaluated radii and passing decisions; maximum absolute row difference", np.nanmax(abs(archived-rerun)))
