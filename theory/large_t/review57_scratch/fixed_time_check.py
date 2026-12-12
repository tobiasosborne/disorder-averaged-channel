"""Referee check of REPORT57 5F, (5.10)-(5.11), on the single plaquette {o,e1,e2,c=e1+e2} (deterministic quadrature).
p_t(x) = E |<x| exp(-i s (diag v - h A_phi)) |o>|^2, s = sigma t = a/h, depends on v only through its part orthogonal to (1,1,1,1);
that part is a standard Gaussian on a 3-dimensional hyperplane: 3-d trapezoid rule (spacing far below the oscillation period 2 pi h/a).
Predictions tested (5F): Delta p_t(c) = h^3 [A_c + O(h)], A_c = 2 (cos phi - 1) G_4 p_+(4) a + O(a^3)   (one shortened list: |T_x| = 1);
on ONE plaquette the axial neighbour has half the plane's count: Delta p_t(e1) = h^3 [A_1 + O(h)], A_1 = -2 (cos phi - 1) G_4 p_-(4) a + O(a^3).
A check of a closed-form coefficient on the minimal support that carries it; not evidence about anything else."""
import numpy as np, math, sys
def run(h, a, phi, n=None):
    s = a/h
    dy = min(0.12, 0.35*2*math.pi/s/2.0)      # well below half the shortest period
    Y = 7.0
    g = np.arange(-Y, Y+dy/2, dy)
    # orthonormal basis of the hyperplane sum v = 0 (sites o,e1,e2,c)
    F = np.array([[1,-1,0,0],[1,1,-2,0],[1,1,1,-3]], float); F /= np.linalg.norm(F, axis=1)[:,None]
    A = np.zeros((4,4), complex)
    # a(e1,o)=1, a(e2,o)=1, a(c,e1)=exp(i phi), a(c,e2)=1  (sites 0=o,1=e1,2=e2,3=c)
    for (i,j,ph) in [(1,0,1),(2,0,1),(3,1,np.exp(1j*phi)),(3,2,1)]:
        A[i,j] = ph; A[j,i] = np.conj(ph)
    tot = np.zeros(4); wsum = 0.0
    w1 = np.exp(-g*g/2)*dy/math.sqrt(2*math.pi)
    Y2, Y3 = np.meshgrid(g, g, indexing='ij'); W23 = np.outer(w1, w1)
    for i1, y1 in enumerate(g):
        V = y1*F[0][None,None,:] + Y2[...,None]*F[1] + Y3[...,None]*F[2]          # (n,n,4)
        Hm = np.zeros(V.shape[:2]+(4,4), complex); Hm[..., range(4), range(4)] = V; Hm -= h*A
        lam, U = np.linalg.eigh(Hm)
        amp = np.einsum('...xk,...k,...k->...x', U, np.exp(-1j*s*lam), np.conj(U[...,0,:]))
        tot += w1[i1]*np.einsum('ij,ijx->x', W23, np.abs(amp)**2); wsum += w1[i1]*W23.sum()
    return tot, wsum
G4 = (2*math.pi)**1.5/2
pp = 0.25+math.asin(1/3)/(2*math.pi); pm = 0.25-math.asin(1/3)/(2*math.pi)
for phi in (math.pi/2, math.pi):
    for a in (0.2, 0.4):
        for h in (0.1, 0.05, 0.025):
            p1, w = run(h, a, phi); p0, _ = run(h, a, 0.0)
            d = (p1-p0)/h**3
            print(f"phi={phi:.4f} a={a} h={h}: mass {w:.12f}  sum p {p1.sum():.12f}  Delta p/h^3 at c: {d[3]:+.5f} (first Taylor term {2*(math.cos(phi)-1)*G4*pp*a:+.5f});"
                  f" at e1: {d[1]:+.5f}, e2: {d[2]:+.5f} (first Taylor term {-2*(math.cos(phi)-1)*G4*pm*a:+.5f}); at o: {d[0]:+.5f}", flush=True)
