"""Tabulate marked gaps, curves, effective sample sizes and bootstrap scatter."""
from pathlib import Path
import numpy as np
def cross(grid,curve):
    hi=np.flatnonzero(curve>=.5)[0]
    return np.interp(.5,curve[hi-1:hi+1],grid[hi-1:hi+1])

def stat(f):
    a=np.load(f)
    grid,b,p=a['grid'],a['blocks'],a['pairs']
    n,batch=p.shape[0],p.shape[2]
    y=p[:,0].ravel()
    order=np.argsort(y)
    y=y[order]
    w=p[:,1].ravel()[order]
    block=order//batch
    def calc(count):
        c=count@b
        wgt=w*count[block]
        q=y[np.searchsorted(wgt.cumsum(),.5*wgt.sum())]
        return [q,cross(grid,c[3:]/c[0]),c[0]/(n*batch)]
    point=calc(np.ones(n))
    rng=np.random.default_rng(62521)
    boot=np.array([calc(count) for count in rng.multinomial(n,np.full(n,1/n),size=600)])
    ess=b[:,0].sum()**2/b[:,1].sum()
    return np.array(point),boot.std(axis=0,ddof=1),ess,b[:,2].sum()/b[:,0].sum()

if __name__=='__main__':
    root=Path(__file__).parent
    print("sigma/J width d gap_median SE log_half_time SE plateau SE ESS mean_row_defect")
    for s in [100,21,12]:
        for width in ([3,5] if s==21 else [3]):
            ds=([4,8,12] if width==5 else ([2,4,6,8,10,12,14,16,18] if s==21 else [2,4,6,8,10]))
            pts=[]
            ses=[]
            for d in ds:
                p,se,ess,defect=stat(root/f's{s}_d{d}_w{width}.npz')
                pts.append(p[0]); ses.append(se[0])
                print(s,width,d,'%.3f %.3f %.3f %.3f %.5g %.2g %.1f %.3f'%(p[0],se[0],p[1],se[1],p[2],se[2],ess,defect))
            if width==3:
                logd=np.log([4,6,8,10])
                l=logd-logd.mean()
                print('4--10 median no-offset slope %.3f %.3f'%(l@np.log(pts[1:5])/(l@l),np.linalg.norm(l*np.array(ses[1:5])/pts[1:5])/(l@l)))

            if s==21 and width==3:
                dist=np.array(ds[1:7])
                y=np.array(pts[1:7])
                se=np.array(ses[1:7])
                for alpha in (1/3,1/2,1.0):
                    X=np.column_stack([np.ones_like(dist),dist**alpha])
                    coefs=np.linalg.lstsq(X/se[:,None],y/se,rcond=None)[0]
                    print('offset fit, exponent, intercept, coefficient, squared residual sum',
                          alpha,*coefs,np.sum(((y-X@coefs)/se)**2))
