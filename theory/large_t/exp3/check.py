"""Fixed-field direct checks of both kernels and the oscillator conventions."""
import numpy as np
from scipy import linalg, special

from core import Patch, RAW, TARGETS, fields, half_data, join, sparse_solve
from time_measure import TIMES, time_amplitudes

SEEDS = (440971,440973)
checks = []
for patch in [Patch(4,4,4),Patch(12,12,12),Patch(12,12,12,corner=-2),
              Patch(20,20,20,cut=5)]:
    left,right = patch.sides(*(fields(patch,3,s) for s in SEEDS))
    wants = patch.targets(TARGETS)
    for eta in [1.,.1,.01]:
        z = 2.+1j*eta
        data = half_data(patch,left,right,z.real,z.imag,wants,True)
        values,contact = join(data,True)
        linv,source,gr,_,direct,left_ext,right_ext = data
        for i,j in [(0,0),(0,1),(2,0),(2,2)]:
            v = np.empty(len(patch.xy))
            v[patch.left],v[patch.right] = left[i],right[j]
            exact = sparse_solve(patch.hopping,v,z,patch.source)
            marks = np.array([patch.lookup[t] for t in wants])
            errors = [
                linalg.norm(values[:,i,j]-exact[marks]),
                linalg.norm(contact[i,j]-exact[patch.left[patch.lb]]),
                linalg.norm(right_ext[j]@contact[i,j]-exact[patch.right[patch.ext_r]]),
                linalg.norm(direct[i]+left_ext[i]@gr[j]@contact[i,j]-exact[patch.left[patch.ext_l]]),
                linalg.norm((linv[i]-gr[j])@contact[i,j]-source[i])]
            checks.append(errors)
print("Schur, interface, right, left, linear solve maxima:",np.max(checks,axis=0))
assert np.max(checks)<1e-9

for l in [4,12,20]:
    patch = Patch(l,l,l)
    left,right = patch.sides(*(fields(patch,1,s) for s in SEEDS))
    values,degree = time_amplitudes(patch,left,right,np.zeros((1,2),np.int32),
                                    np.arange(len(patch.xy),dtype=np.int32))
    dense = patch.hopping.toarray()
    diag = np.empty(len(patch.xy))
    diag[patch.left],diag[patch.right] = left[0],right[0]
    dense.flat[::len(dense)+1] = diag
    e,u = linalg.eigh(dense,driver="evd")
    exact = (np.exp(-1j*TIMES[:,None]*e)*u[patch.origin])@u.T
    gap = linalg.norm(values[:,0]-exact,axis=1)
    mass = np.max(np.abs(np.sum(np.abs(values[:,0])**2,axis=1)-1))
    print("Time",2*l+1,"degree",degree,"errors",gap,"mass error",mass)
    assert gap.max()<2e-10

# Check (a) a coherent state with exactly Poisson number weights, and
# (b) the exact rank-one pole formula on one of the checked patches.
v,w = special.roots_hermitenorm(96)
w /= np.sqrt(2*np.pi)
frequency = 3.
exact = np.exp(-frequency**2)*frequency**(2*np.arange(32))/special.factorial(np.arange(32))
projected = np.array([abs(np.dot(w*special.eval_hermitenorm(k,v),np.exp(-1j*frequency*v)))**2
                       /special.factorial(k) for k in range(32)])
print("Coherent Poisson weight error",np.max(abs(projected-exact)))
assert np.max(abs(projected-exact))<1e-12
patch = Patch(4,4,4)
v = fields(patch,1,SEEDS[0])[0]
site = patch.lookup[(1,0)]
rhs = np.column_stack((patch.source,np.eye(len(patch.xy))[:,site]))
g = sparse_solve(patch.hopping,v,.3j,rhs)
pole = (v[site]-1/g[site,1])/2.309
part = g[:,1]*g[site,0]/g[site,1]
p = part/(2.309*g[site,1])
errors = []
for x in [-3.,-.4,0.,1.3,4.]:
    alt = v.copy()
    alt[site] = 2.309*x
    direct = sparse_solve(patch.hopping,alt,.3j,patch.source)
    errors.append(linalg.norm(direct-(g[:,0]-part+p/(x-pole))))
print("One-site reconstruction error",max(errors))
assert max(errors)<1e-10
