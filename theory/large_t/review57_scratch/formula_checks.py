"""Referee checks of closed forms and counterexamples in REPORT57 (deterministic; exact rational/symbolic where said).
[A] (8.2): clean part of the fourth gap moment, per-site HS norm of [A,[A,D_q]] on the infinite lattice.
[B] 8C <1>5: coefficient of V_{e2} t^5 in p_t(o->e1) - p_t(e1->o) (exact power series, sympy).
[C] 8C <1>6: five-cycle with flux Phi = pi/2: Fourier coefficient identity and p_d(lam) > p_0(lam) for small lam.
[D] 5H <1>3: the two-near formula f_c against the direct expression rho^-2 F^0 = |g|/sqrt(G_oo G_xx - b^2).
[E] 5F: the sign probabilities p_+-(k) = 1/4 +- arcsin(1/(k-1))/(2 pi) and the Gram determinant k (exact/closed form).
[F] 7C: int rho A^2 dE = pi/(6 sqrt 3) by quadrature of the principal value."""
import numpy as np, sympy as sp, itertools, math

# ---------- [A]
def c4(q1, q2, phi):
    # column of [A,[A,D]] at site x0; a(x+e1,x)=1, a(x+e2,x)=exp(i phi x1)
    def hop(x):  # list of (y, a_{yx})
        x1, x2 = x
        return [((x1+1, x2), 1.0), ((x1-1, x2), 1.0), ((x1, x2+1), np.exp(1j*phi*x1)), ((x1, x2-1), np.exp(-1j*phi*x1))]
    D = lambda x: np.exp(1j*(q1*x[0] + q2*x[1]))
    x0 = (2, -1)
    # K1 = [A,D]: K1_{y,x} = a_{yx}(D(x) - D(y));  K2 = A K1 - K1 A
    col = {}
    # (A K1)_{z,x0} = sum_y a_{zy} K1_{y,x0}
    for y, ayx in hop(x0):
        k1 = ayx*(D(x0) - D(y))
        for z, azy in hop(y):
            col[z] = col.get(z, 0) + azy*k1
    # (K1 A)_{z,x0} = sum_y K1_{z,y} a_{y,x0}
    for y, ayx in hop(x0):
        for z, azy in hop(y):
            col[z] = col.get(z, 0) - azy*(D(y) - D(z))*ayx
    return sum(abs(v)**2 for v in col.values())
print("[A] fourth moment, clean part c4 = ||[A,[A,D_q]]||^2 per site vs the report's (8.2)")
worst = 0
for q1, q2, phi in [(0.7, 0.0, 1.1), (0.7, 1.9, 2*np.pi/3), (2.2, -0.4, 0.3), (1.0, 1.0, np.pi), (0.3, 2.5, 0.0), (3.0, 0.0, 2.0)]:
    b1, b2 = 1-np.cos(q1), 1-np.cos(q2)
    rep = 24*(b1*b1+b2*b2) + 96*b1*b2 + 16*(1-np.cos(phi))*(b1+b2-3*b1*b2)
    val = c4(q1, q2, phi); worst = max(worst, abs(val-rep))
    print(f"    q=({q1},{q2}) phi={phi:.4f}: direct {val:.12f}  report {rep:.12f}")
print("    max |difference| =", worst)

# ---------- [B] exact series on the plaquette o=(0,0), e1, e2, e1+e2 with potential V only on e2
t, V, J, ph = sp.symbols('t V J phi', real=True)
# sites: 0=o, 1=e1, 2=e2, 3=e1+e2 ; a(e1,o)=1, a(e2,o)=1, a(c,e1)=exp(i phi), a(c,e2)=1
H = sp.zeros(4, 4)
def setb(i, j, a): H[i, j] = -J*a; H[j, i] = -J*sp.conjugate(a)
setb(1, 0, 1); setb(2, 0, 1); setb(3, 1, sp.exp(sp.I*ph)); setb(3, 2, 1)
H[2, 2] = V
U = sp.zeros(4, 4); term = sp.eye(4)
for k in range(0, 7):
    U += term; term = (term*(-sp.I*t*H)/(k+1)).applyfunc(sp.expand)
amp10 = sp.expand(U[1, 0]); amp01 = sp.expand(U[0, 1])
p10 = sp.expand(amp10*sp.conjugate(amp10)); p01 = sp.expand(amp01*sp.conjugate(amp01))
diff = sp.series(sp.expand(sp.simplify(sp.expand(p10 - p01).rewrite(sp.cos))), t, 0, 6).removeO()
diff = sp.simplify(diff)
print("[B] p_t(o->e1) - p_t(e1->o) through t^5 on the plaquette with one potential V at e2:", diff, "  (report: magnitude J^4 V sin(phi) t^5 / 6)")

# ---------- [C]
Phi = np.pi/2
q = 2*np.pi*np.arange(5)/5
E = -2 - 2*np.cos(q - Phi/5)
lhs = -1j/5*sum(1/(E[k]-E[k-1]) for k in range(5))
rhs = -1j/(4*np.sin(np.pi/5)*np.sin(Phi))
print("[C] Fourier coefficient: sum form", lhs, " closed form", rhs)
def p(d, lam):
    return sum(np.exp(1j*(q[k]-q[l])*d)*lam/(lam+1j*(E[k]-E[l])) for k in range(5) for l in range(5)).real/25
for lam in (1e-1, 1e-2, 1e-3):
    print(f"    lam={lam}: p_0={p(0,lam):.9f}", " p_d - p_0 for d=1..4:", [round(p(d, lam)-p(0, lam), 9) for d in range(1, 5)])
# direct check on the cycle Hamiltonian (not the Fourier formula): B = -2I - A_cyc with uniform link phase exp(i Phi/5)
A = np.zeros((5, 5), complex)
for k in range(5): A[(k+1) % 5, k] = np.exp(1j*Phi/5); A[k, (k+1) % 5] = np.exp(-1j*Phi/5)
B = -2*np.eye(5) - A
w, Vv = np.linalg.eigh(B)
lam = 1e-2
P = np.zeros((5, 5))
for a in range(5):
    for b_ in range(5):
        P += (lam/(lam+1j*(w[a]-w[b_]))*np.outer(Vv[:, a]*np.conj(Vv[0, a]), np.conj(Vv[:, b_]*np.conj(Vv[0, b_])))).real*0
# clock probabilities P_{x,0} = sum_{a,b} lam/(lam+i(w_a-w_b)) V_xa conj(V_0a) conj(V_xb) V_0b
Px0 = np.array([sum(lam/(lam+1j*(w[a]-w[b_]))*Vv[x, a]*np.conj(Vv[0, a])*np.conj(Vv[x, b_])*Vv[0, b_] for a in range(5) for b_ in range(5)).real for x in range(5)])
print("    direct clock kernel from site 0 at lam=1e-2:", np.round(Px0, 9), " sum", Px0.sum(), "; max_x P_x0 - P_00 =", (Px0[1:].max()-Px0[0]))

# ---------- [D]
rng = np.random.default_rng(3); worst = 0
for _ in range(2000):
    u, v = rng.normal(size=2)*3; th = rng.uniform(0, 2*np.pi); c = np.cos(th)
    # sea sites y (attached to o), z (attached to x); D = [[u,-a],[-conj a, v]], a = link z<-y phase so that the loop holonomy is e^{i th}
    a = np.exp(1j*th)
    Dm = np.array([[u, -a], [-np.conj(a), v]]); Di = np.linalg.inv(Dm)
    bo = np.array([1, 0], complex); bx = np.array([0, 1], complex)
    wo, wx = Di@bo, Di@bx
    g = 1 + np.vdot(bx, wo); e = g/abs(g)
    Goo, Gxx, Gox = 1+np.vdot(wo, wo).real, 1+np.vdot(wx, wx).real, np.vdot(wo, wx)
    bb = (e*Gox).real
    direct = abs(g)/np.sqrt(Goo*Gxx - bb*bb)
    pq = u*v; B0 = (pq-1)**2+u*u+v*v+3; Lc = pq*pq+2*(1-c)*(1-pq)
    fc = Lc/np.sqrt(B0*Lc+(u+v)**2*(1-c*c))
    worst = max(worst, abs(direct-fc))
print("[D] max |direct - f_c| over 2000 pseudo-random (u,v,phi):", worst)

# ---------- [E]
for k in (4, 5, 6):
    G = np.eye(k-1) + np.ones((k-1, k-1))
    print(f"[E] k={k}: det Gram =", round(np.linalg.det(G), 9), " correlation of two nonroot coordinates =", round(-np.linalg.inv(G)[0, 1]/np.linalg.inv(G)[0, 0]*-1, 9) if False else round(np.linalg.inv(G)[0, 1]/np.linalg.inv(G)[0, 0], 9), " (-1/(k-1) =", round(-1/(k-1), 9), ")")
th = math.asin(1/3)
print("    p_+(4) =", 0.25+th/(2*math.pi), " p_-(4) =", 0.25-th/(2*math.pi), " 4p_+ - 8p_- =", 4*(0.25+th/(2*math.pi))-8*(0.25-th/(2*math.pi)), "; 16*(1/8 - 3 asin(1/3)/(4 pi)) =", 16*(1/8-3*th/(4*math.pi)), " = -2[4p_+ - 8p_-] ?", -2*(4*(0.25+th/(2*math.pi))-8*(0.25-th/(2*math.pi))))

# ---------- [F]
from scipy import integrate, special
rho = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
# A(E) = PV int rho(E+u)/u du = -sqrt(2) * Dawson(E/sqrt2) * ... ; use the closed form PV int rho(v)/(v-E) dv = -sqrt(2) dawsn(E/sqrt(2))  [Hilbert transform of the Gaussian]
A = lambda E: -np.sqrt(2)*special.dawsn(E/np.sqrt(2))
# numerical confirmation of that closed form at one point by a symmetric-difference quadrature
E0 = 0.83
num = integrate.quad(lambda u: (rho(E0+u)-rho(E0-u))/u, 0, 40, limit=400)[0]
print("[F] A(0.83): quadrature", num, " closed form", A(E0))
val = integrate.quad(lambda E: rho(E)*A(E)**2, -40, 40, limit=400)[0]
print("    int rho A^2 =", val, "  pi/(6 sqrt 3) =", np.pi/(6*np.sqrt(3)), "  (pi^2/3) int rho^3 =", np.pi**2/3/(2*np.pi*np.sqrt(3)))
