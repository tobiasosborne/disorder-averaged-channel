"""Deterministic check of the conditional Abel integrand on an open 3x3 square."""
import numpy as np
from scipy.integrate import quad
from scipy.special import voigt_profile

h = 1 / 2.309
rho = lambda v: np.exp(-v*v/2) / np.sqrt(2*np.pi)
z = .17 + .35j
sites = [(i, j) for i in range(3) for j in range(3)]
A = np.array([[abs(i-k)+abs(j-l) == 1 for k,l in sites] for i,j in sites], float)
o, x = 3, 5
sea = [i for i in range(9) if i not in (o,x)]
V = np.array([-.65,.24,1.35,0.,-.28,0.,.77,-1.16,.41])
H = np.diag(V)-h*A
G = np.linalg.inv(H[np.ix_(sea,sea)]-z*np.eye(len(sea)))
b0,bx = (h*A[sea,i] for i in (o,x))
w0,wx = G@b0,G@bx
a0,ax,g = b0@w0,bx@wx,h*A[o,x]+b0@wx

def reduced(vx):
    r = g/(vx-z-ax)
    norm = 1+abs(r)**2+np.linalg.norm(w0+r*wx)**2
    pole = z+a0+g*r
    assert abs(pole.imag-z.imag*norm) < 1e-12
    return rho(vx)*abs(r)**2/norm*voigt_profile(pole.real,1,pole.imag)

def direct(vx):
    def at_root(v0):
        matrix = H.astype(complex)-z*np.eye(9)
        matrix[o,o] += v0
        matrix[x,x] += vx
        col = np.linalg.solve(matrix, np.eye(9)[:,o])
        return rho(v0)*z.imag/np.pi*abs(col[x])**2
    return rho(vx)*quad(at_root,-9,9,epsabs=2e-11)[0]

value = quad(reduced,-9,9,epsabs=2e-11)[0]
original = quad(direct,-9,9,epsabs=2e-11)[0]
cap = .5*abs(g)**2/np.hypot(abs(g),z.imag+ax.imag)
print(f"direct {original:.12g}, reduced {value:.12g}, cap {cap:.12g}")
assert abs(value-original)<1e-10 and value<=cap
W = np.column_stack((w0, wx))
gram_det = np.linalg.det(np.eye(2)+W.conj().T@W).real
kap = abs(g)/np.sqrt(gram_det)
sharp_cap = .5*kap**2/np.hypot(kap,z.imag)
print(f"normalized hopping {kap:.12g}, symmetric cap {sharp_cap:.12g}")
assert value <= sharp_cap <= cap+1e-14
Y = np.zeros((len(sites), 2), dtype=complex)
Y[[o,x],:] = np.eye(2)
Y[sea,:] = W
F = np.diag([j for i,j in sites])
distance = int(abs(F[o,o]-F[x,x]))
current = Y.T@(H@F-F@H)@Y
assert abs(current[0,1]-(F[o,o]-F[x,x])*g) < 1e-12
assert kap <= 2*h/distance
