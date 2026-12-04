"""Formula check (coding/algebra only, not physics): expand the Brydges-van der Hofstad-Koenig local-time
density  cofactor(-A + d/dl) applied to  CT_z exp(sum_{x!=y} A_xy sqrt(l_x l_y) z_x/z_y)
on a lattice plaquette (4-cycle) with a general zero-diagonal matrix A (no stochasticity assumed), and compare
order by order in A with brute-force enumeration of walks a -> b that visit all four sites, each with dwell
density prod_i l_i^{v_i-1}/(v_i-1)!.  Tests both index conventions."""
import itertools, sympy as sp
n = 4
edges = [(i, (i+1) % n) for i in range(n)] + [((i+1) % n, i) for i in range(n)]
vals = [sp.Rational(p, q) for p, q in [(2,3),(5,7),(3,11),(7,5),(11,13),(13,4),(17,9),(19,6)]]
A = {e: v for e, v in zip(edges, vals)}            # A[(x,y)]: weight of a hop x -> y, all different
l = sp.symbols('l0:4', positive=True); eps = sp.Symbol('eps'); d = sp.symbols('d0:4')
D = 7                                               # compare through total degree D in A

def walks_density(a, b):
    tot = 0
    def rec(path, w):
        nonlocal tot
        if path[-1] == b and len(set(path)) == n:
            v = [path.count(i) for i in range(n)]
            dens = sp.Integer(1)
            for i in range(n): dens *= l[i]**(v[i]-1)/sp.factorial(v[i]-1)
            tot += w*dens*eps**(len(path)-1)
        if len(path)-1 < D:
            x = path[-1]
            for y in ((x+1) % n, (x-1) % n): rec(path+[y], w*A[(x, y)])
    rec([a], sp.Integer(1)); return sp.expand(tot)

def torus(K):
    """constant term in z of exp(sum A_xy sqrt(l_x l_y) z_x/z_y), through K edges: balanced multiplicities"""
    tot = 0
    for ks in itertools.product(range(K+1), repeat=len(edges)):
        if sum(ks) > K: continue
        out = [0]*n; inn = [0]*n
        for e, k in zip(edges, ks): out[e[0]] += k; inn[e[1]] += k
        if out != inn: continue
        term = eps**sum(ks)
        for e, k in zip(edges, ks): term *= A[e]**k/sp.factorial(k)
        for i in range(n): term *= l[i]**out[i]
        tot += term
    return tot

def bhk(a, b, transpose):
    M = sp.zeros(n, n)
    for (x, y), v in A.items():
        if transpose: M[y, x] = -eps*v
        else: M[x, y] = -eps*v
    for i in range(n): M[i, i] = d[i]
    res = {}
    for (row, col) in ((b, a), (a, b)):
        cof = sp.expand((-1)**(row+col)*M.minor_submatrix(row, col).det())
        T = torus(D)
        out = 0
        for mon, c in sp.Poly(cof, *d).terms():
            g = T
            for i, p in enumerate(mon):
                if p: g = sp.diff(g, l[i], p)
            out += c*g
        out = sp.expand(out)
        res[(row, col)] = sum(out.coeff(eps, k)*eps**k for k in range(D+1))
    return res

for (a, b) in ((0, 1), (0, 2)):
    W = walks_density(a, b); W = sum(W.coeff(eps, k)*eps**k for k in range(D+1))
    for tr in (False, True):
        for key, val in bhk(a, b, tr).items():
            ok = sp.expand(val - W) == 0
            print(f'a={a} b={b}  M_xy=-A_{"yx" if tr else "xy"}  cofactor{key}: matches enumeration through degree {D}: {ok}')
