"""Wavefunction-pair unraveling of exp(-b Q ds) in the literal bridge slice."""
from bridge import np,expm,time,sys
def sample(W,t,nsamp=512):
    size=25;L=size//2;N=64;batch=16
    hop=-np.diag(np.ones(size-1),1);hop+=hop.T.copy()
    steps=[32,64]
    unitaries=[expm(-1j*hop*t/(2*l)) for l in steps]
    rng=np.random.default_rng([2849424,W,int(t*4)])
    z=W*t/np.sqrt(12);answer=[];start=time.monotonic()
    for _ in range(nsamp//batch):
        noise=rng.normal(size=(batch,N,size,size))/np.sqrt(N)
        noise-=noise.mean(axis=1,keepdims=True)
        phase=rng.normal(size=noise.shape)/np.sqrt(N)
        chunk=[]
        for l,u in zip(steps,unitaries):
            bridge=noise.reshape(batch,l,-1,size,size).sum(axis=2)
            white=phase.reshape(batch,l,-1,size,size).sum(axis=2)
            plus=np.zeros((batch,size,size),complex);plus[:,L,L]=1;minus=plus.copy()
            for j in range(l):
                e=np.exp(z*(bridge[:,j]-1j*white[:,j]))
                plus=u@((u@plus@u)*e)@u
                minus=u@((u@minus@u)/e.conj())@u
            densities=(plus*minus.conj()).real
            chunk.append(np.array([1-densities[:,L-r:L+r+1,L-r:L+r+1].sum(axis=(1,2)) for r in [0,3,10]]).T)
        answer.append(np.stack(chunk,axis=1))
    np.savez(f'data/gridbridge_{W}_{t:g}.npz',x=np.concatenate(answer),wall=time.monotonic()-start)
if __name__=='__main__':sample(int(sys.argv[1]),float(sys.argv[2]))
