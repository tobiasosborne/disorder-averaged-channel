"""Finite-volume independent test of the momentum signs, contacts and fourth cumulant."""
import itertools,csv
import numpy as np
from scipy.special import roots_hermitenorm,roots_legendre
from scipy.sparse import csr_matrix,bmat
from scipy.sparse.linalg import expm_multiply
from bridge import graph
from diffusion import solve,bval
from fourth import compute
W=4;t=1.5
H=2*graph(2);I=np.eye(4);Q=csr_matrix(np.diag((np.ones((4,4))-I).ravel()))
K=csr_matrix(-1j*t*(np.kron(H,I)-np.kron(I,H)))-bval(W,t)*Q
f=compute(W,t,2,2,2,True)[:,0]
c=solve(W,t,2,True,True,2,2)[1][0]
with open('data/insertcheck.csv','w') as stream:
    writer=csv.writer(stream);writer.writerow(['dist','pairs','resolvent','static_derivative','difference'])
    for j,d in enumerate(['gaussian','uniform']):
        nodes,weights=roots_hermitenorm(3) if j==0 else roots_legendre(3)
        nodes*=W/(np.sqrt(12) if j==0 else 2);weights/=weights.sum()
        v=np.zeros(80);v[0]=1;out=np.zeros(5)
        for choice in itertools.product(range(3),repeat=4):
            vals=nodes[list(choice)]
            D=csr_matrix(np.diag((-1j*t*(vals[:,None]-vals[None,:])).ravel()))
            matrix=bmat([[{0:K,1:D,2:bval(W,t)*Q}.get(i-k) for k in range(5)] for i in range(5)],format='csr')
            out-=np.prod(weights[list(choice)])*expm_multiply(matrix,v)[::16].real
        for n,p in enumerate([c,f[j]],1):writer.writerow([d,n,p,out[2*n],p-out[2*n]])
