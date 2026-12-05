from common import *
from scipy.special import ndtr
times=(1,2,3,4,5,6,7,8,10,12,16)
def evolve(v,L,dt):
    batch,W,_=v.shape;c=W//2
    pts=np.indices((W,W));mask=abs(pts-c).sum(axis=0)<=L
    d=abs(pts-c).max(axis=0).ravel()
    faces=[]
    for ax in [1,0]:
        for par in (0,1):
            valid=(mask & ((pts[ax]-c)%2==par) & (pts[ax]<W-1) & np.roll(mask,-1,axis=ax)).ravel()
            ii=np.flatnonzero(valid);jj=ii+(1 if ax==1 else W)
            faces.append((ii,jj))
    psi=np.zeros((batch,W*W),complex);psi[:,W*W//2]=1.
    phase=np.exp(-1j*dt/2*v.reshape(batch,-1))
    co=np.cos(dt);si=1j*np.sin(dt);out=[]
    for i in range(round(16/dt)):
        psi*=phase
        for a,b in faces[::(-1 if i%2 else 1)]:
            p,q=psi[:,a],psi[:,b];psi[:,a]=co*p+si*q;psi[:,b]=co*q+si*p
        psi*=phase
        if (i+1)*dt in times:out.append([(abs(psi[:,d>r])**2).sum(1) for r in (1,10)])
    return np.array(out).transpose(2,1,0)
def run():
    rng=np.random.default_rng(49846);out=[]
    for _ in range(32):
        v=rng.normal(size=(16,25,25))
        def gh(k):
            x,w=special.roots_hermitenorm(k)
            return 2.309*x[np.searchsorted(np.cumsum(w/w.sum()),ndtr(v)).clip(0,k-1)]
        out.append([evolve(a,L,dt) for a,L,dt in [(2.309*v,25,.125),(2.309*v,25,.25),(2.309*v,13,.25),(gh(16),13,.25),(gh(20),17,.25)]])
    ar=np.concatenate(out,axis=1);np.save(D/'controls.npy',ar)
    print(ar.shape,ar.mean(1))
if __name__=='__main__':run()
