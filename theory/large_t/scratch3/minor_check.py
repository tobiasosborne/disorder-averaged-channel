"""Identity checks on the full open 9 by 9 patch. Units J=1."""
import numpy as np
from scipy.integrate import quad

side = 9
grid = np.arange(side * side).reshape(side, side)
adj = np.zeros((grid.size, grid.size))
for edge_start, edge_end in ((grid[:-1], grid[1:]), (grid[:, :-1], grid[:, 1:])):
    adj[edge_start, edge_end] = adj[edge_end, edge_start] = 1

potential = np.random.default_rng(10863).normal(0, 2.309, grid.size)
hopping = -adj
ham = hopping + np.diag(potential)
keep = np.array([grid[4, 4], grid[5, 6]])
drop = np.setdiff1d(grid, keep)
base = ham[np.ix_(drop,drop)]
bridge = hopping[np.ix_(drop,keep)]
bare = hopping[np.ix_(keep,keep)]

def effective(z):
    return z*np.eye(2) - bare + bridge.T @ np.linalg.solve(base-z*np.eye(len(drop)), bridge)

def flat_integral(w):
    # Shift the real diagonal parts. Numerically integrate the two-variable
    # determinant itself after a tangent substitution of each entire real axis.
    p, q = np.diag(w.imag)
    u, v = w[0, 1].real, w[0, 1].imag
    expected = np.pi**2 * np.sqrt((p*q-v*v)/(p*q+u*u))
    # x=p*tan(t), y=q*tan(s). Multiply cosines through before evaluating.
    def outer(t):
        def inner(s):
            denom = p*q*(np.sin(t)-1j*np.cos(t))*(np.sin(s)-1j*np.cos(s))
            denom -= w[0, 1]**2*np.cos(t)*np.cos(s)
            return p*q*(p*q-v*v)/abs(denom)**2
        return quad(inner, -np.pi/2, np.pi/2, epsabs=1e-10)[0]
    value = quad(outer, -np.pi/2, np.pi/2, epsabs=1e-10)[0]
    return value, expected

for eta in [0.2, 0.02, 0.002]:
    w = effective(0.7+1j*eta)
    actual, predicted = flat_integral(w)
    print(f'eta {eta:g}, flat double quadrature {actual:.10f}, explicit {predicted:.10f}')
    assert abs(actual-predicted) < 1e-8
z = 1e7j
leading = effective(z)[0,1] * z**2
print('distance-three complex asymptotic coefficient', leading, 'shortest paths 3')
assert abs(leading-3) < 1e-5
energies, vec = np.linalg.eigh(ham)
t = 2.3
source = keep[0]
target = keep[1]
# Include every eigenvector. The original propagation below uses the full
# matrix spectrum, the second calculation reconstructs each Laplacian from u.
prod = vec[source,:] * vec[target,:]
direct = abs(prod @ np.exp(-1j*t*energies))**2
reconstructed = 0.
for u in vec.T:
    k = hopping + np.diag((adj@u)/u)
    e, v = np.linalg.eigh(k)
    reconstructed += u[source]*u[target] * ((v[source,:]*v[target,:]) @ np.cos(t*e))
print(f'per-sample population {direct:.12g}, reconstructed from intensities and signs {reconstructed:.12g}')
assert abs(direct-reconstructed) < 1e-10

# Susceptibility of the sum of the lower 40 levels to a single diagonal source.
k = 40
w = vec[source,:]**2
gap = energies[k:][None,:]-energies[:k,None]
response = 2*np.sum(w[:k,None]*w[k:][None,:]/gap)
dv = 2e-5
def lower_source_weight(v):
    shifted = ham.copy()
    shifted[source,source] += v
    _, modes = np.linalg.eigh(shifted)
    return np.sum(modes[source,:k]**2)
measured = -(lower_source_weight(dv)-lower_source_weight(-dv))/(2*dv)
print(f'lower-level sum negative curvature, response {response:.10f}, finite difference {measured:.10f}')
assert abs(response-measured) < 1e-6
