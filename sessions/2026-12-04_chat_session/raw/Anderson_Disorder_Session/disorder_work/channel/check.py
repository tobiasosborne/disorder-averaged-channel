import itertools
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
J,W,t=.73,.9,.61
# Four-site square, with open boundaries
sites=list(itertools.product(range(2),repeat=2))
A=np.array([[sum(abs(i-j) for i,j in zip(x,y))==1 for y in sites] for x in sites],float)
a,b=0,3
g,w=hermegauss(10);w/=np.sqrt(2*np.pi)
sample=np.array(list(itertools.product(range(len(g)),repeat=4)))
D=-J*A+np.eye(4)[None,:,:]*W*g[sample][:,None,:]
E,V=np.linalg.eigh(D)
U=(V*np.exp(-1j*t*E)[:,None,:])@V.transpose(0,2,1)
K=np.einsum('s,sx,sy->xy',w[sample].prod(1),U[:,:,a],U[:,:,b].conj())
N=9
nus=[v for v in itertools.product(range(N+1),repeat=4) if sum(v)<=N]
pos={v:k for k,v in enumerate(nus)}
rr=[];cc=[];dd=[]
def add(i,j,h):
    rr.append(i);cc.append(j);dd.append(h)
for k,nu in enumerate(nus):
 for x,y in itertools.product(range(4),repeat=2):
    ix=k*16+x*4+y
    for z in range(4):
        if A[x,z]: add(k*16+z*4+y,ix,-J)
        if A[y,z]: add(k*16+x*4+z,ix,J)
    if sum(nu)<N and x!=y:
        for i,sig in [(x,1),(y,-1)]:
            nxt=list(nu);nxt[i]+=1
            j=pos[tuple(nxt)]*16+x*4+y
            amp=W*sig*np.sqrt(nu[i]+1)
            add(j,ix,amp);add(ix,j,amp)
M=coo_matrix((dd,(rr,cc)),shape=(16*len(nus),)*2).tocsr()
v=np.zeros(M.shape[0]);v[a*4+b]=1
out=expm_multiply((-1j*t)*M,v,traceA=0.)[:16].reshape(4,4)
print('absolute max',float(abs(out-K).max()),'offdiag',K[1,3],out[1,3])
assert abs(out-K).max()<2e-10
