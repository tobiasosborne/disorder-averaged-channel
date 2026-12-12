"""Referee: numerical values of the field coefficients of REPORT57 section 5 (deterministic quadrature), and one sampled comparison.
[1] I_n(phi), n = 2, 3 (polar coordinates after the exact E integration; the angular integrand is bounded).
[2] J_c (box limit with the symmetric convention, sinh-compressed midpoint grid) and K_nn(phi) of (5.15).
[3] SAMPLED (decides nothing): plaquette {o,e1,e2,c}, Delta Pi_{c,o}/(pi h^2) against I_2(phi); fixed seed, common random numbers.
    The four-site system is the minimal support of the coefficient; it is a check of a formula, not evidence about the lattice."""
import numpy as np, math, sys
from scipy import integrate, special
def In(n, phi):
    # int rho(E)^n rho(E+u) rho(E+v) dE = (2 pi)^(-(n+2)/2) sqrt(2 pi/(n+2)) exp(-(u^2+v^2-(u+v)^2/(n+2))/2)
    pref = (2*math.pi)**(-(n+2)/2)*math.sqrt(2*math.pi/(n+2))
    def ang(th):
        s, c = math.sin(th), math.cos(th)
        num = abs(s + np.exp(1j*phi)*c) - abs(s + c)
        den = abs(s*c)
        if den < 1e-300: return 0.0
        q = 1 - (s+c)**2/(n+2)          # exponent: -r^2 q/2 ; radial integral of exp(-r^2 q/2) dr = sqrt(pi/(2q))
        return num/den*math.sqrt(math.pi/(2*q))
    tot = 0.0
    for k in range(4):
        tot += integrate.quad(ang, k*math.pi/2, (k+1)*math.pi/2, limit=400, epsabs=1e-13, epsrel=1e-12)[0]
    return pref*tot
print("[1] I_n(phi):")
phis = [0.05, 0.2, 0.5, 1.0, math.pi/2, 2.0, 2*math.pi/3, 2.5, 3.0, math.pi]
for n in (2, 3):
    print("   n=%d: " % n + "  ".join(f"{p:.4f}:{In(n,p):+.6f}" for p in phis))
# root of I_2 in cos(phi)
from scipy.optimize import brentq
for n in (2, 3):
    r = brentq(lambda p: In(n, p), 0.3, 3.1)
    print(f"   n={n}: sign change at phi = {r:.6f} (flux fraction {r/(2*math.pi):.6f}); positive below, negative above")

def fc(u, v, c):
    p = u*v; d = 1-c
    B0 = (p-1)**2 + u*u + v*v + 3; L = p*p + 2*d*(1-p)
    return L/np.sqrt(B0*L + (u+v)**2*(1-c*c))
def f1(u, v):
    p = u*v; B0 = (p-1)**2 + u*u + v*v + 3
    return np.abs(p)/np.sqrt(B0)
def Jc(c, S=10.0, m=6000):
    s = (np.arange(m)+0.5)/m*2*S - S; ds = 2*S/m
    u = np.sinh(s); w = np.cosh(s)*ds
    tot = 0.0
    for i in range(m):
        tot += w[i]*np.dot(w, fc(u[i], u, c) - f1(u[i], u))
    return tot
rho = lambda x: np.exp(-x*x/2)/math.sqrt(2*math.pi)
A = lambda E: -math.sqrt(2)*special.dawsn(E/math.sqrt(2))
r2A2 = integrate.quad(lambda E: rho(E)**2*A(E)**2, -30, 30, limit=400)[0]
r4 = integrate.quad(lambda E: rho(E)**4, -30, 30)[0]
print(f"[2] int rho^2 A^2 = {r2A2:.9f}, int rho^4 = {r4:.9f}")
for phi in (0.05, 0.2, 0.5, 1.0, math.pi/2, 2*math.pi/3, math.pi):
    c = math.cos(phi)
    j1 = Jc(c, 9.0, 4000); j2 = Jc(c, 10.0, 6000)
    K = 2*(c-1)*r2A2 + 2*j2*r4 - 8*In(3, phi)
    print(f"   phi={phi:.4f}: J_c (box sinh 9, 4000^2) {j1:+.5f}  (box sinh 10, 6000^2) {j2:+.5f};  K_nn = {K:+.6f}", flush=True)

print("[3] SAMPLED plaquette check of pi h^2 I_2(phi) (fixed seed 571; common random numbers; standard error in brackets)")
def plaq(h, phi, N, seed=571, chunk=500000):
    rng = np.random.default_rng(seed)
    def Amat(ph):
        A = np.zeros((4,4), complex)
        for (i,j,p) in [(1,0,1),(2,0,1),(3,1,np.exp(1j*ph)),(3,2,1)]:
            A[i,j] = p; A[j,i] = np.conj(p)
        return A
    A1, A0 = Amat(phi), Amat(0.0)
    s = s2 = 0.0; n = 0
    while n < N:
        v = rng.normal(size=(chunk,4))
        out = []
        for Am in (A1, A0):
            H = np.zeros((chunk,4,4), complex); H[:, range(4), range(4)] = v; H -= h*Am
            lam, U = np.linalg.eigh(H)
            out.append((np.abs(U[:,3,:])**2*np.abs(U[:,0,:])**2).sum(axis=1))
        d = out[0]-out[1]; s += d.sum(); s2 += (d*d).sum(); n += chunk
    mean = s/n; se = math.sqrt(max(s2/n-mean*mean, 0)/n)
    return mean, se
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000000
for phi in (math.pi/2, math.pi):
    for h in (0.05, 0.02):
        mval, se = plaq(h, phi, N)
        print(f"   phi={phi:.4f} h={h}: sampled Delta Pi/(pi h^2) = {mval/(math.pi*h*h):+.4f} [{se/(math.pi*h*h):.4f}]   I_2(phi) = {In(2,phi):+.4f}", flush=True)
