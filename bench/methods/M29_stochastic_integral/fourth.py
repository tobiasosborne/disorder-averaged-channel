from diffusion import *
lib4=ct.CDLL(str(Path('fourth_kernel.so').resolve()))
lib4.fourth_block.argtypes=[ct.c_double]*4+[ct.c_int]*3+[ptr,ct.c_double,ptr,ptr]
def compute(W,t,n,nk,np_,ref):
    b=bval(W,t)
    x,y,proj=weights(n);alpha=9 if ref else 8
    freq,iw=bromwich(alpha,24,18)
    rg=np.empty(len(freq));ru=rg.copy();ps=np.zeros((2,len(x)))
    for i,(qx,qy) in enumerate(zip(x,y)):
        lib4.fourth_block(t,b,qx,qy,np_,nk,len(freq),freq,alpha,rg,ru)
        ps[:,i]=[iw@rg,iw@ru]
    return -ps@proj.T
if __name__=='__main__':
    W=int(sys.argv[1]);t=float(sys.argv[2]);ref=int(sys.argv[3])
    start=time.monotonic()
    p=compute(W,t,24 if ref else 22,3 if ref else 2,6 if ref else 4,ref)
    np.savez(f'data/fourth_{W}_{t:g}_{ref}.npz',c=p,wall=time.monotonic()-start)
