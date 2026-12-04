import numpy as np, sys
sys.path.insert(0, '.')
from sim import make_apply, cheb_step, time_grid
from scipy.special import jv
# 1: no disorder, 2D, against the product of Bessel functions
R=40; L=2*R+1; dim=2
times=time_grid(12.0,3.0,40)
a=0.0; b=4.0*1.01
diag=np.zeros((L,L)); apply=make_apply(diag,b,dim)
psi=np.zeros((L,L),complex); psi[R,R]=1
work=[np.empty((L,L),complex) for _ in range(3)]
for f in range(1,len(times)):
    psi=cheb_step(psi,times[f]-times[f-1],a,b,apply,work)
x=np.arange(-R,R+1); ex=np.outer(jv(x,2*times[-1])**2, jv(x,2*times[-1])**2)
print('free 2D, t=12: max abs error', abs(abs(psi)**2-ex).max())
# 2: disorder, 2D 9x9 patch, against diagonalisation (a check of code only)
rng=np.random.default_rng(1); R=4; L=9; sigma=2.309
v=rng.standard_normal((L,L))
N=L*L; H=np.diag(sigma*v.ravel())
idx=lambda i,j:i*L+j
for i in range(L):
    for j in range(L):
        if i+1<L: H[idx(i,j),idx(i+1,j)]=H[idx(i+1,j),idx(i,j)]=-1
        if j+1<L: H[idx(i,j),idx(i,j+1)]=H[idx(i,j+1),idx(i,j)]=-1
w,U=np.linalg.eigh(H)
lo,hi=sigma*v.min()-4,sigma*v.max()+4; a=.5*(lo+hi); b=.5*(hi-lo)*1.01
apply=make_apply((sigma*v-a)/b,b,2)
times=time_grid(500.0,7.0,60)
psi=np.zeros((L,L),complex); psi[R,R]=1
work=[np.empty((L,L),complex) for _ in range(3)]
for f in range(1,len(times)):
    psi=cheb_step(psi,times[f]-times[f-1],a,b,apply,work)
e0=np.zeros(N); e0[idx(R,R)]=1
ex=U@(np.exp(-1j*w*times[-1])*(U.T@e0))
print('disordered 9x9 patch, t=500: max abs amplitude error', abs(psi.ravel()-ex).max(), 'norm', (abs(psi)**2).sum())
# 3: single precision 3D drift
R=10;L=21; v=rng.standard_normal((L,L,L)).astype(np.float32)
lo,hi=sigma*v.min()-6,sigma*v.max()+6; a=.5*(lo+hi); b=.5*(hi-lo)*1.01
times=time_grid(150.0,5.0,60)
res=[]
for ct,rt in((np.complex64,np.float32),(np.complex128,np.float64)):
    apply=make_apply(((sigma*v-a)/b).astype(rt),rt(b),3)
    psi=np.zeros((L,L,L),ct); psi[R,R,R]=1
    work=[np.empty((L,L,L),ct) for _ in range(3)]
    for f in range(1,len(times)):
        psi=cheb_step(psi,times[f]-times[f-1],a,b,apply,work).astype(ct,copy=False)
    res.append(abs(psi)**2)
print('3D 21^3, t=150: max abs density difference single vs double', abs(res[0]-res[1]).max(), 'norm single', res[0].sum())
# 4: compiled kernels (zero-bordered arrays) against the numpy reference
from sim import cheb_step_fast, pad
import time
for dim,R,ct in((1,30,np.complex128),(2,12,np.complex128),(3,8,np.complex64)):
    L=2*R+1; shape=(L,)*dim; inner=(slice(1,-1),)*dim
    v=rng.standard_normal(shape); rt=np.float32 if ct==np.complex64 else np.float64
    lo,hi=sigma*v.min()-2*dim,sigma*v.max()+2*dim; a=.5*(lo+hi); b=.5*(hi-lo)*1.01
    diag=((sigma*v-a)/b).astype(rt)
    apply=make_apply(diag.astype(np.float64),b,dim)
    p_ref=np.zeros(shape,np.complex128); p_ref[(R,)*dim]=1
    p=pad(np.zeros(shape,ct)); p[(R+1,)*dim]=1
    work=[np.empty(shape,np.complex128) for _ in range(3)]; workf=[pad(np.zeros(shape,ct)) for _ in range(3)]
    times=time_grid(60.0,5.0,30)
    for f in range(1,len(times)):
        p_ref=cheb_step(p_ref,times[f]-times[f-1],a,b,apply,work)
        cheb_step_fast(p,times[f]-times[f-1],a,b,pad(diag),workf,dim)
    print(f'dim {dim}: compiled vs numpy, max abs amplitude difference', abs(p[inner]-p_ref).max(), 'border', abs(p).sum()-abs(p[inner]).sum())
R=128; L=257; v=rng.standard_normal((L,L)); lo,hi=sigma*v.min()-4,sigma*v.max()+4; a=.5*(lo+hi); b=.5*(hi-lo)*1.01
diag=pad((sigma*v-a)/b); p=pad(np.zeros((L,L),complex)); p[R+1,R+1]=1; workf=[pad(np.zeros((L,L),complex)) for _ in range(3)]
cheb_step_fast(p,1.0,a,b,diag,workf,2)
q=p.copy(); t0=time.time(); cheb_step_fast(q,100.0,a,b,diag,workf,2); print('2D R=128, dt=100, denormals on:', time.time()-t0,'s')
from sim import set_daz; print('mxcsr', hex(set_daz()))
t0=time.time(); cheb_step_fast(p,100.0,a,b,diag,workf,2); print('2D R=128, dt=100:', time.time()-t0,'s')
