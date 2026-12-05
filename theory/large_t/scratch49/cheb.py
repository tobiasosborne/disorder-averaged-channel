from common import *
import ctypes
from fasted import field,ts
lib=ctypes.CDLL(str(D/'libcheb49.so'))
ptr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.propagate.argtypes=[ctypes.c_int]*3+[ctypes.c_double,ptr,ptr,ptr]
lib.propagate.restype=None
def propagate(v):
    v=np.ascontiguousarray(v)
    a=4+np.max(abs(v));m=int(np.ceil((.75*16*a+np.log(2e15))/np.log(2)))
    k=np.arange(m+1)
    coeff=special.jv(k[:,None],a*ts)
    coeff[1:]*=2
    coeff[(k%4==1)|(k%4==2)]*=-1
    out=np.zeros((2,len(ts)))
    lib.propagate(len(v),len(ts),m,a,v,coeff,out)
    return out
if __name__=='__main__':
    rng=np.random.default_rng(49765)
    a=[];t=time.process_time()
    for i in range(512):a.append(propagate(2.309*rng.normal(size=(25,25))))
    print('25 fields/cpu',len(a),time.process_time()-t,flush=True)
    np.save(D/'cheb25.npy',a)
    v=2.309*rng.normal(size=(25,25));diff=abs(propagate(v)-field(v,'evd')).max()
    print('max same field ED difference',diff,flush=True);assert diff<5e-12
    a=[]
    for i in range(192):
        v=2.309*rng.normal(size=(65,65))
        a.append([propagate(v),propagate(v[16:-16,16:-16]),propagate(v[20:-20,20:-20])])
    np.save(D/'chebpairs.npy',a)
