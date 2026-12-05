from common import *
ts=np.arange(1,9)
def val(v):
    W=len(v); H=patch.hopping(W,W); H.flat[::W*W+1]=v.ravel()
    e,u=la.eigh(H,driver='evd',check_finite=False)
    col=W*W//2
    a=abs(u@(u[col,:,None]*np.exp(-1j*e[:,None]*ts)))**2
    d=np.max(abs(np.indices((W,W))-W//2),axis=0).ravel()
    return [a[d>r].sum(0) for r in (1,10)]
if __name__=='__main__':
    from fasted import field
    val=lambda v: field(v,"evd")
    mode=sys.argv[1]; rng=np.random.default_rng(49300+int(mode))
    t=time.process_time()
    arr=[]
    for i in range(1024 if mode!='9' else 96):
        if mode=='9':
            v=2.309*rng.normal(size=(33,33))
            arr.append(np.array(val(v))-val(v[4:-4,4:-4]))
        else:arr.append(val(2.309*rng.normal(size=(25,25))))
    np.save(D/f'fulltime{mode}.npy',arr);np.save(D/f'timed{mode}.npy',np.array(arr)[:,:,:8]);print(mode,time.process_time()-t)
