from common import *
ts=np.array([1,2,3,4,5,6,7,8,10,12,16])
def field(v,method='band'):
    w=len(v);n=w*w
    if method=='band':
        ab=np.zeros((w+1,n),order='F');ab[0]=v.ravel()
        ab[w,:-w]=-1;ab[1,:-1]=-1;ab[1,w-1::w]=0
        e,u=la.eig_banded(ab,lower=True,check_finite=False,overwrite_a_band=True)
    else:
        H=patch.hopping(w,w);H.flat[::n+1]=v.ravel()
        e,u=la.eigh(H,driver=method,check_finite=False)
    m=u[n//2,:,None]*np.exp(-1j*e[:,None]*ts)
    a=(u@m.real)**2+(u@m.imag)**2
    d=np.max(abs(np.indices((w,w))-w//2),axis=0).ravel()
    return np.array([a[d>r].sum(0) for r in (1,10)])
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='bench':
        v=np.random.default_rng(1).normal(size=(25,25))
        outs=[]
        for m in ['band','evd','evr']:
            t=time.process_time()
            for _ in range(8):a=field(v,m)
            outs.append(a);print(m,(time.process_time()-t)/8,abs(a-outs[0]).max(),flush=True)
    else:
        rng=np.random.default_rng(49300+int(mode));t=time.process_time()
        out=[]
        for i in range(1024 if mode!='9' else 96):
            if mode=='9':
                v=2.309*rng.normal(size=(33,33));out.append(field(v,sys.argv[2])-field(v[4:-4,4:-4],sys.argv[2]))
            else:out.append(field(2.309*rng.normal(size=(25,25)),sys.argv[2]))
        np.save(D/f'fulltime{mode}.npy',out);print(mode,time.process_time()-t)
