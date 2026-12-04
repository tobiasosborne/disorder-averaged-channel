"""Generate Gaussian controls with the benchmark library; finite sample spectral scale checked."""
from endpoint import anderson,np,time,sys
def main(W):
    a=4+9*W/np.sqrt(12);times=[.25,.5,1.];K=anderson.cheb_order(a,1e-12);L=(K+1)//2+12
    start=time.monotonic();rng=np.random.default_rng([98123,W])
    curves=[]
    for _ in range(256):
        v=anderson.sample_potential((2*L+1,)*2,W,rng,dist='gaussian')
        assert np.max(abs(v))+4<=a
        M=anderson.cheb_box_moments(v,anderson.initial_state(10,'A'),10,K,a)
        p=[]
        for r in [0,3,10]:
            reduced=M[:,10-r:11+r,10-r:11+r]
            p.append(1-anderson.pin_from_moments(reduced,times,a))
        curves.append(np.transpose(p))
    np.savez(f'data/sharedgauss_{W}.npz',x=curves,times=times,wall=time.monotonic()-start)
if __name__=='__main__':main(int(sys.argv[1]))
