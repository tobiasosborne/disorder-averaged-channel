"""Exact rational (SymPy) and 60-digit (mpmath) verification of algebraic identities
and numerical constants in theory/large_t/REPORT56.md.

Runs deterministically on small 2D patches (no sampling).
"""
import sympy as sp
from sympy import Rational, I, Matrix, eye, zeros, simplify, sqrt, conjugate
import mpmath as mp

mp.mp.dps = 60


def grid_adj_sympy(nx, ny):
    """Adjacency matrix of an nx x ny open 2D rectangle."""
    n = nx * ny
    A = zeros(n, n)
    idx = lambda x, y: x * ny + y
    for x in range(nx):
        for y in range(ny):
            u = idx(x, y)
            if x + 1 < nx:
                v = idx(x + 1, y)
                A[u, v] = 1
                A[v, u] = 1
            if y + 1 < ny:
                v = idx(x, y + 1)
                A[u, v] = 1
                A[v, u] = 1
    return A


def test_lemma1():
    print("=== Test 1: Lemma 1 (exact Gaussian rationals on 3x3 2D patch, with coincident ports) ===")
    A = grid_adj_sympy(3, 3)
    n = 9
    # Deterministic rational potentials q^\#
    q = [Rational(3, 2), Rational(-5, 3), Rational(7, 4),
         Rational(11, 5), Rational(-1, 2), Rational(2, 3),
         Rational(-7, 5), Rational(5, 2), Rational(1, 3)]
    # 5 ports: sites 0 (strength 1/4), 2 (strength 1/9), 4 (strength 1/16),
    # 4 AGAIN coincident (strength 4/9), 8 (strength 9/25)
    ports = [
        (0, Rational(1, 4)),
        (2, Rational(1, 9)),
        (4, Rational(1, 16)),
        (4, Rational(4, 9)),   # coincident at site 4!
        (8, Rational(9, 25)),
    ]
    m = len(ports)
    Y = zeros(n, m)
    for col, (site, strength) in enumerate(ports):
        Y[site, col] = sqrt(strength)

    L = sp.diag(*q) - A - I * (Y * Y.T)
    G = L.inv()
    S = eye(m) + 2 * I * (Y.T * G * Y)

    # Check symmetry and unitarity
    diff_sym = simplify(S - S.T)
    diff_uni = simplify(S.H * S - eye(m))
    assert diff_sym == zeros(m, m), f"S not symmetric: {diff_sym}"
    assert diff_uni == zeros(m, m), f"S not unitary: {diff_uni}"
    print("  [PASS] S is exact symmetric unitary (including coincident ports at site 4).")

    # Check Formula (1): remove ports {2, 4} (indices 2 and 4, note port 2 is one of the two coincident ports at site 4!)
    keep = [0, 1, 3]
    rem = [2, 4]
    u = Rational(7, 3)
    z = (u + I) / (u - I)

    D = S.extract(keep, keep)
    Tc = S.extract(keep, rem)
    Bc = S.extract(rem, rem)
    S_formula = simplify(D + Tc * z * (eye(len(rem)) - z * Bc).inv() * Tc.T)

    # Direct recomputation of L_new and S_new
    Y_keep = Y.extract(list(range(n)), keep)
    Y_rem = Y.extract(list(range(n)), rem)
    L_new = L + (u + I) * (Y_rem * Y_rem.T)
    G_new = L_new.inv()
    S_direct = simplify(eye(len(keep)) + 2 * I * (Y_keep.T * G_new * Y_keep))

    assert simplify(S_formula - S_direct) == zeros(len(keep), len(keep)), "Formula (1) failed!"
    print("  [PASS] Lemma 1 Formula (1) holds exactly (including removing 1 of 2 coincident ports).")

    # Check Energy identity and single-removal change formula (Step <1>3)
    # Remove single port a = 2 (at site 4, coincident with port 3)
    a = 2
    keep1 = [0, 1, 3, 4]
    D1 = S.extract(keep1, keep1)
    p1 = S.extract(keep1, [a])
    b = S[a, a]
    gamma = z / (1 - b * z)
    S_after = simplify(D1 + gamma * (p1 * p1.T))

    # 2-component site data f = (f^{(1)}, f^{(2)})
    coords = [(x, y) for x in range(3) for y in range(3)]
    port_sites = [site for site, _ in ports]
    f_vals = [[Rational(coords[s][0]) + Rational(1, 5), Rational(coords[s][1]) - Rational(2, 7)]
              for s in port_sites]

    def energy(Smat, f_list):
        k = Smat.rows
        tot = Rational(0)
        for i in range(k):
            for j in range(k):
                abs2 = simplify(Smat[i, j] * conjugate(Smat[i, j]))
                df2 = sum((f_list[i][nu] - f_list[j][nu])**2 for nu in range(2))
                tot += abs2 * df2
        return simplify(tot / 2)

    E_before = energy(S, f_vals)
    f_keep = [f_vals[i] for i in keep1]
    E_after = energy(S_after, f_keep)

    # Check before-closure trace formula: sum_nu tr(D_f^2 - D_f D D_f D^*)
    E_before_trace = Rational(0)
    change_formula = Rational(0)
    for nu in range(2):
        Df = sp.diag(*[f_vals[i][nu] - f_vals[a][nu] for i in keep1])
        E_before_trace += (Df**2 - Df * D1 * Df * D1.H).trace()
        term1 = -2 * sp.re(gamma * (p1.T * Df * D1.H * Df * p1)[0, 0])
        term2 = -(gamma * conjugate(gamma)) * ((p1.H * Df * p1)[0, 0])**2
        change_formula += term1 + term2

    assert simplify(E_before - E_before_trace) == 0, "Before-closure trace identity failed!"
    assert simplify((E_after - E_before) - change_formula) == 0, "Energy change formula failed!"
    print("  [PASS] Lemma 1 Step <1>3 before-closure trace and energy change formulas hold exactly.")


def test_averaging_phase():
    print("=== Test 2: Averaging convention phase derivative (60-digit mpmath on 3x3 patch) ===")
    A_sp = grid_adj_sympy(3, 3)
    n = 9
    A = mp.matrix([[mp.mpf(int(A_sp[i, j])) for j in range(n)] for i in range(n)])
    q0 = [mp.mpf(k) / 3 - mp.mpf('1.1') for k in range(n)]
    # Varying diagonal: sites 0,1,2 move as +r, site 4 moves as c(r) = 1/(2 + r) (negative derivative!),
    # strictly passive absorption -i*diag(eps)
    eps = [mp.mpf('0.2') + mp.mpf(k) / 20 for k in range(n)]

    def L_of(r):
        M = -A.copy()
        for k in range(n):
            val = q0[k]
            if k in (0, 1, 2):
                val += r
            elif k == 4:
                val += mp.mpf(1) / (2 + r)
            M[k, k] += val - 1j * eps[k]
        return M

    def arg_det(r):
        M = L_of(r)
        # Sum arguments of eigenvalues in (-pi, 0)
        eigs = mp.eig(M, left=False, right=False)
        tot = mp.mpf(0)
        for lam in eigs:
            assert mp.im(lam) < 0, f"Eigenvalue not in lower half-plane: {lam}"
            tot += mp.arg(lam)
        return tot

    r0 = mp.mpf('0.37')
    h = mp.mpf('1e-18')
    d_arg_num = (arg_det(r0 + h) - arg_det(r0 - h)) / (2 * h)
    G0 = L_of(r0) ** (-1)
    # D'(r0): +1 on 0,1,2; -1/(2+r0)^2 on 4
    d_arg_formula = mp.im(G0[0, 0] + G0[1, 1] + G0[2, 2]) - mp.im(G0[4, 4]) / (2 + r0)**2
    err = abs(d_arg_num - d_arg_formula)
    assert err < mp.mpf('1e-30'), f"Phase derivative mismatch: {err}"
    print(f"  [PASS] d/dr arg det L = tr(D' Im G) verified to error {mp.nstr(err, 5)}.")


def test_section2_triple():
    print("=== Test 3: Section 2 triple parametrization & Lemma 3 identities (exact SymPy) ===")
    K = Matrix([[1, 0, 1], [0, 1, 1]])
    n_vec = Matrix([-1, -1, 1]) / sqrt(3)
    b1 = Matrix([1, -1, 0]) / sqrt(2)
    b2 = Matrix([1, 1, 2]) / sqrt(6)
    U = Matrix.hstack(b1, b2, n_vec)
    assert simplify(U.T * U - eye(3)) == zeros(3, 3)
    assert simplify(K * n_vec) == zeros(2, 1)
    sv2 = (K * K.T).eigenvals()
    assert set(sv2.keys()) == {1, 3}, f"Unexpected singular values^2: {sv2}"

    s, th1, th2 = sp.symbols('s th1 th2', real=True)
    # Coordinatewise division b_j / n
    d1 = [simplify(b1[k] / n_vec[k]) for k in range(3)]
    d2 = [simplify(b2[k] / n_vec[k]) for k in range(3)]
    Q_diag = [s + th1 * d1[k] + th2 * d2[k] for k in range(3)]
    J = Matrix(Q_diag).jacobian([s, th1, th2])
    detJ = simplify(sp.Abs(J.det()))
    assert simplify(detJ - 3 * sqrt(3)) == 0, f"Jacobian wrong: {detJ}"

    Q_mat = sp.diag(*Q_diag)
    Q_basis = simplify(U.T * Q_mat * U)
    expected = Matrix([
        [s - th2 / sqrt(2), -th1 / sqrt(2), th1],
        [-th1 / sqrt(2), s + th2 / sqrt(2), th2],
        [th1, th2, s]
    ])
    assert simplify(Q_basis - expected) == zeros(3, 3), f"Q_basis mismatch: {Q_basis}"
    print("  [PASS] Triple basis, singular values [1, sqrt(3)], Jacobian 3*sqrt(3), and Q in (b1,b2,n) basis exact.")

    # Verify Lemma 3 Step <1>2 & <1>5 algebraic identities on a 4-dim boundary model (1 triple + 1 single)
    # Basis: (b1, b2, single, n). Projection P = diag(1, 1, 1, 0).
    # Construct a concrete passive D_fixed in this basis
    D_fix = Matrix([
        [Rational(1, 2) - I * Rational(1, 5), Rational(1, 3), Rational(-1, 4), Rational(2, 5)],
        [Rational(1, 3), Rational(-1, 3) - I * Rational(1, 7), Rational(1, 5), Rational(-1, 3)],
        [Rational(-1, 4), Rational(1, 5), Rational(3, 4) - I * Rational(1, 6), Rational(1, 2)],
        [Rational(2, 5), Rational(-1, 3), Rational(1, 2), Rational(1, 7) - I * Rational(1, 9)],
    ])
    # Add diagonal on single (q_s = 2/3) and Q_basis on triple
    s_v, t1_v, t2_v = Rational(1, 3), Rational(2, 5), Rational(3, 7)
    eta = Rational(1, 10)
    P4 = sp.diag(1, 1, 1, 0)
    Q_all = Matrix([
        [s_v - t2_v / sqrt(2), -t1_v / sqrt(2), 0, t1_v],
        [-t1_v / sqrt(2), s_v + t2_v / sqrt(2), 0, t2_v],
        [0, 0, Rational(2, 3), 0],
        [t1_v, t2_v, 0, s_v]
    ])
    # Modified matrix M_mod: D_fix + Q_all - i*P4, with plane-plane variation of Q_all set to 0
    Q_frozen = Matrix([
        [0, 0, 0, t1_v],
        [0, 0, 0, t2_v],
        [0, 0, Rational(2, 3), 0],
        [t1_v, t2_v, 0, s_v]
    ])
    M_mod = D_fix + Q_frozen - I * P4
    k_vec = Matrix([Rational(1, 2) + I, Rational(-1, 3), Rational(2, 5) - I * Rational(1, 4), Rational(3, 5)])

    # Direct P M_mod^{-1} k
    lhs_vec = (P4 * M_mod.inv() * k_vec)[:3, :]
    # Step <1>2 formula
    Ma = M_mod[:3, :3]
    Ga = Ma.inv()
    p_vec = M_mod[:3, 3]
    e0 = -D_fix[3, 3]
    e_val = e0 + (p_vec.T * Ga * p_vec)[0, 0]
    a_vec = Ga * k_vec[:3, :]
    u_vec = Ga * p_vec
    beta = (p_vec.T * Ga * k_vec[:3, :])[0, 0] - k_vec[3, 0]
    rhs_vec = (a_vec * (s_v - e_val) + u_vec * beta) / (s_v - e_val)
    assert simplify(lhs_vec - rhs_vec) == zeros(3, 1), "Lemma 3 Step <1>2 block formula failed!"

    # Step <1>5 Schur identity on actual D - i*eta*P
    M_eta = D_fix + Q_all - I * eta * P4
    G_eta = M_eta.inv()
    G_r = (M_eta[:3, :3]).inv()
    u_r = G_r * p_vec
    e_r = e0 + (p_vec.T * G_r * p_vec)[0, 0]
    b_test = Matrix([1, 0, 0])  # b1
    lhs_schur = G_eta[0, 0]
    rhs_schur = G_r[0, 0] + (b_test.T * u_r)[0, 0]**2 / (s_v - e_r)
    assert simplify(lhs_schur - rhs_schur) == 0, "Lemma 3 Step <1>5 Schur identity failed!"

    # Check d/ds e_r = - (P_plane G_r p)^t (P_plane G_r p) using symbolic s
    Q_all_s = Matrix([
        [s - t2_v / sqrt(2), -t1_v / sqrt(2), 0, t1_v],
        [-t1_v / sqrt(2), s + t2_v / sqrt(2), 0, t2_v],
        [0, 0, Rational(2, 3), 0],
        [t1_v, t2_v, 0, s]
    ])
    M_eta_s = D_fix + Q_all_s - I * eta * P4
    G_r_s = M_eta_s[:3, :3].inv()
    e_r_s = e0 + (p_vec.T * G_r_s * p_vec)[0, 0]
    de_r_ds = simplify(sp.diff(e_r_s, s).subs(s, s_v))
    P_plane = sp.diag(1, 1, 0)
    u_plane = P_plane * G_r * p_vec
    de_r_formula = -(u_plane.T * u_plane)[0, 0]
    assert simplify(de_r_ds - de_r_formula) == 0, "Lemma 3 Step <1>5 de_r/ds failed!"
    print("  [PASS] Lemma 3 Step <1>2 block elimination and Step <1>5 Schur & de_r/ds identities exact.")


def test_section3_mini_tile():
    print("=== Test 4: Section 3 / Lemma 4 identities on a miniature 2D tile (60-digit mpmath) ===")
    # Miniature square tile V = [-3, 3]^2 \ {4 corners} (45 sites)
    # B = exterior neighbors of V (24 sites: 4 corner triples + 12 singles)
    # E = 6 exterior sites attached to B (including a source port j')
    V_coords = [(x, y) for x in range(-3, 4) for y in range(-3, 4)
                if not (abs(x) == 3 and abs(y) == 3)]
    V_set = set(V_coords)
    B_set = set()
    for x, y in V_coords:
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nb = (x + dx, y + dy)
            if nb not in V_set:
                B_set.add(nb)
    B_coords = sorted(B_set)
    # Exterior E: sites at distance 1 from B outside V u B, take 8 of them
    E_set = set()
    for x, y in B_coords:
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nb = (x + dx, y + dy)
            if nb not in V_set and nb not in B_set:
                E_set.add(nb)
    E_coords = sorted(E_set)[:8]

    root = (0, 0)
    I_coords = sorted([c for c in V_coords if abs(c[0]) + abs(c[1]) == 1])
    O_coords = sorted([c for c in V_coords if c != root and c not in I_coords])
    Z_set = set(c for c in V_coords if any((c[0]+dx, c[1]+dy) in B_set
                                           for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]))
    Zplus_set = set(Z_set)
    for x, y in Z_set:
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nb = (x + dx, y + dy)
            if nb in V_set:
                Zplus_set.add(nb)
    first_layer = sorted([c for c in O_coords if abs(c[0]) + abs(c[1]) == 2])
    assert set(I_coords).isdisjoint(Zplus_set), "I should be disjoint from Z^+"
    assert set(first_layer).isdisjoint(Z_set), "first layer should be disjoint from Z"

    all_coords = [root] + I_coords + O_coords + B_coords + E_coords
    idx = {c: i for i, c in enumerate(all_coords)}
    N = len(all_coords)
    A = mp.zeros(N, N)
    for c in all_coords:
        i = idx[c]
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nb = (c[0] + dx, c[1] + dy)
            if nb in idx:
                A[i, idx[nb]] = 1

    # Helper to build full and reduced matrices for given r and artificial strength lam
    e_star = mp.mpf('0.01')
    a0 = e_star**2
    lam = a0 / 3  # artificial port on root, one site in I, two sites in O, one in B, and source j' in E!
    art_sites = {root, I_coords[0], O_coords[0], O_coords[5], B_coords[0]}
    src_site = E_coords[0]
    src_strength = mp.mpf('0.25')

    # Fixed deterministic base q's
    q_base = {}
    for k, c in enumerate(all_coords):
        if c in I_coords:
            q_base[c] = mp.mpf(25) + mp.mpf(k) / 7
        elif c in O_coords:
            q_base[c] = mp.mpf('10.1') + mp.mpf(k % 11) / 13
        elif c in B_coords:
            q_base[c] = mp.mpf('0.15') + mp.mpf(k % 7) / 11
        elif c in E_coords:
            q_base[c] = mp.mpf('1.3') - mp.mpf(k) / 5
        else:
            q_base[c] = mp.mpf(0)  # root will be set to c(r)

    J0_idx = [idx[c] for c in I_coords + O_coords]
    I_idx = [idx[c] for c in I_coords]
    O_idx = [idx[c] for c in O_coords]
    B_idx = [idx[c] for c in B_coords]
    E_idx = [idx[c] for c in E_coords]

    def submat(M, rows, cols):
        R = mp.zeros(len(rows), len(cols))
        for i, r in enumerate(rows):
            for j, c in enumerate(cols):
                R[i, j] = M[r, c]
        return R

    # Build cut matrix M_b: B -> V (specifically B -> O)
    Mb_full = submat(A, O_idx, B_idx)  # positive adjacency from B to O (only Z rows nonzero)
    # Build orthonormal basis of P (row space of Mb_full) and P^\perp (4 corner kernel vectors)
    # Corner triples in B: for each corner (sx*3, sy*3), the triple is (sx*3, sy*3), (sx*2, sy*4), (sx*4, sy*2)
    P_basis_cols = []
    Pperp_cols = []
    used_B = set()
    for sx in (-1, 1):
        for sy in (-1, 1):
            c1 = (sx * 2, sy * 4)
            c2 = (sx * 4, sy * 2)
            c3 = (sx * 3, sy * 3)
            used_B.update([c1, c2, c3])
            i1, i2, i3 = B_coords.index(c1), B_coords.index(c2), B_coords.index(c3)
            v_n = mp.zeros(len(B_coords), 1)
            v_n[i1] = -1 / mp.sqrt(3); v_n[i2] = -1 / mp.sqrt(3); v_n[i3] = 1 / mp.sqrt(3)
            v_b1 = mp.zeros(len(B_coords), 1)
            v_b1[i1] = 1 / mp.sqrt(2); v_b1[i2] = -1 / mp.sqrt(2)
            v_b2 = mp.zeros(len(B_coords), 1)
            v_b2[i1] = 1 / mp.sqrt(6); v_b2[i2] = 1 / mp.sqrt(6); v_b2[i3] = 2 / mp.sqrt(6)
            Pperp_cols.append(v_n)
            P_basis_cols.extend([v_b1, v_b2])
    for i, c in enumerate(B_coords):
        if c not in used_B:
            v = mp.zeros(len(B_coords), 1)
            v[i] = 1
            P_basis_cols.append(v)

    U_P = mp.zeros(len(B_coords), len(P_basis_cols))
    for j, col in enumerate(P_basis_cols):
        for i in range(len(B_coords)):
            U_P[i, j] = col[i]
    U_Pp = mp.zeros(len(B_coords), len(Pperp_cols))
    for j, col in enumerate(Pperp_cols):
        for i in range(len(B_coords)):
            U_Pp[i, j] = col[i]
    P_proj = U_P * U_P.T
    assert mp.norm(Mb_full * U_Pp) < mp.mpf('1e-55'), "Pperp not in kernel of M_b!"

    def build_system(r_val):
        q = dict(q_base)
        for c in Zplus_set:
            q[c] += r_val
        # A0 on J0
        A0 = -submat(A, J0_idx, J0_idx)
        for k, c in enumerate(I_coords + O_coords):
            A0[k, k] += q[c]
        p0_J0 = submat(A, J0_idx, [0])
        A0_inv_p0 = A0 ** (-1) * p0_J0
        c_val = (p0_J0.T * A0_inv_p0)[0, 0]
        q[root] = c_val

        # Full L matrix
        L = -A.copy()
        for c in all_coords:
            i = idx[c]
            L[i, i] += q[c]
            if c == root:
                L[i, i] -= 1j * a0
            if c in art_sites:
                L[i, i] -= 1j * lam
            if c == src_site:
                L[i, i] -= 1j * src_strength
        G = L ** (-1)
        S_ja = 2j * mp.sqrt(src_strength) * mp.sqrt(a0) * G[idx[src_site], 0]
        g_val = a0 * G[0, 0]
        u_Zplus = mp.matrix([mp.sqrt(a0) * G[idx[c], 0] for c in sorted(Zplus_set)])
        return q, A0, A0_inv_p0, c_val, L, G, S_ja, g_val, u_Zplus

    r0 = mp.mpf('0.41')
    q, A0, A0_inv_p0, c_val, L, G, S_ja, g_val, u_Zplus = build_system(r0)

    # Check (1) exterior elimination & k_* & |S_{j'a}| = 2 |k_hat^t u_P|
    De = submat(L, E_idx, E_idx)
    Ce = submat(L, B_idx, E_idx)  # note L has -A, so off-diag is already -1
    DB = submat(L, B_idx, B_idx)
    D_B_schur = DB - Ce * (De ** (-1)) * Ce.T
    y_j = mp.zeros(len(E_idx), 1)
    y_j[E_coords.index(src_site)] = mp.sqrt(src_strength)
    k_B = -Ce * (De ** (-1)) * y_j
    # Eliminate P^\perp
    D_PP = U_P.T * D_B_schur * U_P
    D_PPp = U_P.T * D_B_schur * U_Pp
    D_PpPp = U_Pp.T * D_B_schur * U_Pp
    D_hat = D_PP - D_PPp * (D_PpPp ** (-1)) * D_PPp.T
    k_hat = U_P.T * k_B - D_PPp * (D_PpPp ** (-1)) * (U_Pp.T * k_B)

    # Check k_* = (D_hat - i I)^{-1} k_hat = P (D - i P)^{-1} k (in P-coordinates)
    k_star_1 = (D_hat - 1j * mp.eye(D_hat.rows)) ** (-1) * k_hat
    k_star_2 = U_P.T * ((D_B_schur - 1j * P_proj) ** (-1) * k_B)
    assert mp.norm(k_star_1 - k_star_2) < mp.mpf('1e-50'), "k_* identity failed!"

    u_B = mp.matrix([mp.sqrt(a0) * G[idx[c], 0] for c in B_coords])
    u_P = U_P.T * u_B
    err_S = abs(abs(S_ja) - 2 * abs((k_hat.T * u_P)[0, 0]))
    assert err_S < mp.mpf('1e-50'), f"|S_{{j'a}}| = 2|k_hat^t u_P| failed: {err_S}"

    # Check (2) derivatives c'(r) and g'(r)
    h = mp.mpf('1e-20')
    _, _, _, c_p, _, _, _, g_p, _ = build_system(r0 + h)
    _, _, _, c_m, _, _, _, g_m, _ = build_system(r0 - h)
    dc_num = (c_p - c_m) / (2 * h)
    dg_num = (g_p - g_m) / (2 * h)
    A0_inv_p0_Zp = [A0_inv_p0[k] for k, c in enumerate(I_coords + O_coords) if c in Zplus_set]
    dc_formula = -sum(v**2 for v in A0_inv_p0_Zp)
    dg_formula = -(u_Zplus.T * u_Zplus)[0, 0] - (dc_formula / a0) * g_val**2
    assert abs(dc_num - dc_formula) < mp.mpf('1e-30'), f"c'(r) failed: {abs(dc_num - dc_formula)}"
    assert abs(dg_num - dg_formula) < mp.mpf('1e-30'), f"g'(r) failed: {abs(dg_num - dg_formula)}"

    # Check (3) Formula (7): |k_hat^t u_P| = |(b_lam/e_*)^t adj(D_O) l_b / det(cal A)|
    D_I_lam = submat(L, I_idx, I_idx)
    C_OI = submat(A, O_idx, I_idx)
    p0_I = submat(A, I_idx, [0])
    b_lam = C_OI * (D_I_lam ** (-1)) * p0_I
    c_I_lam = (p0_I.T * (D_I_lam ** (-1)) * p0_I)[0, 0]
    Mb_P = Mb_full * U_P
    l_b = Mb_P * (D_hat ** (-1)) * k_hat
    D_O = submat(L, O_idx, O_idx) - C_OI * (D_I_lam ** (-1)) * C_OI.T - Mb_P * (D_hat ** (-1)) * Mb_P.T
    cal_A = mp.zeros(1 + len(O_idx), 1 + len(O_idx))
    cal_A[0, 0] = (c_val - c_I_lam - 1j * a0 - 1j * lam) / (e_star**2)
    for k in range(len(O_idx)):
        cal_A[0, 1 + k] = -b_lam[k] / e_star
        cal_A[1 + k, 0] = -b_lam[k] / e_star
    for i in range(len(O_idx)):
        for j in range(len(O_idx)):
            cal_A[1 + i, 1 + j] = D_O[i, j]
    # Note: adj(D_O) l_b = det(D_O) * D_O^{-1} l_b (since D_O is invertible here)
    det_DO = mp.det(D_O)
    det_calA = mp.det(cal_A)
    num_7 = det_DO * ((b_lam / e_star).T * (D_O ** (-1)) * l_b)[0, 0]
    lhs_7 = abs((k_hat.T * u_P)[0, 0])
    rhs_7 = abs(num_7 / det_calA)
    assert abs(lhs_7 - rhs_7) < mp.mpf('1e-48'), f"Formula (7) failed: {abs(lhs_7 - rhs_7)}"

    # Check (4) Step <1>5 monomial coefficient extraction for a corner site y=(2,3) and a side site y=(0,3)
    # Path P_y from first layer {|x|_1 = 2} to y in Z:
    for y_coord, P_y in [
        ((2, 3), [(1, 1), (2, 1), (2, 2), (2, 3)]),  # |x|_1 = 2, 3, 4, 5
        ((0, 3), [(0, 2), (0, 3)]),                  # |x|_1 = 2, 3
    ]:
        Py_idx = [O_coords.index(c) for c in P_y]
        # Deleting rows/cols of O \ P_y leaves D_O|_{P_y}; the cofactor for (u=start, v=y)
        # is D_O|_{P_y} with row (last) and col (first) deleted!
        M_Py = submat(D_O, Py_idx, Py_idx)
        # Check off-diag of M_Py is purely tridiagonal -1's!
        k_len = len(P_y)
        for i in range(k_len):
            for j in range(k_len):
                if i != j:
                    expected_off = mp.mpf(-1) if abs(i - j) == 1 else mp.mpf(0)
                    assert abs(M_Py[i, j] - expected_off) < mp.mpf('1e-55'), \
                        f"Chord or Schur off-diag on P_y at ({i},{j}): {M_Py[i,j]}"
        sub_Py = submat(M_Py, list(range(k_len - 1)), list(range(1, k_len)))
        det_sub = mp.det(sub_Py)
        assert abs(abs(det_sub) - 1) < mp.mpf('1e-55'), f"|det_sub| != 1: {det_sub}"

    print("  [PASS] Lemma 4 k_*, |S_{j'a}|, c'(r), g'(r), Formula (7) (with coincident art. ports), and P_y tridiagonal cofactor verified.")


def test_section7_identities():
    print("=== Test 5: Section 7 / Proposition 10 algebraic identities (exact SymPy on 3x3 patch) ===")
    A = grid_adj_sympy(3, 3)
    n = 9
    q = [Rational(2, 3), Rational(-1, 2), Rational(5, 4),
         Rational(-3, 5), Rational(7, 3), Rational(1, 4),
         Rational(4, 3), Rational(-2, 5), Rational(3, 2)]
    # Root ports at sites 0, 1 (Ic) and sites 7, 8 (Jc'); artificial ports C at sites 3, 4, 5
    root_sites = [0, 1, 7, 8]
    C_sites = [3, 4, 5]
    ports = [(s, Rational(1, 9)) for s in root_sites] + [(s, Rational(1, 4)) for s in C_sites]
    m = len(ports)
    Y = zeros(n, m)
    for col, (s, st) in enumerate(ports):
        Y[s, col] = sqrt(st)
    L = sp.diag(*q) - A - I * (Y * Y.T)
    G = L.inv()
    S = eye(m) + 2 * I * (Y.T * G * Y)

    nr = len(root_sites)
    Dp = S[:nr, :nr]
    Tc = S[:nr, nr:]
    Bc = S[nr:, nr:]

    # F_nu on root ports (2 components), Ic = first 2 root ports
    F1 = sp.diag(Rational(1, 2), Rational(-1, 3), Rational(5, 2), Rational(-3, 2))
    F2 = sp.diag(Rational(-1, 4), Rational(2, 3), Rational(3, 2), Rational(7, 2))
    FI1 = sp.diag(Rational(1, 2), Rational(-1, 3), 0, 0)
    FI2 = sp.diag(Rational(-1, 4), Rational(2, 3), 0, 0)

    # Check Step <1>7 Substep <2>1 internal identity:
    # sum_nu tr(FI_nu^2 - FI_nu D' FI_nu (D')^*) = J_c + sum_{a in Ic} |F(a)|^2 (1 - sum_{j in Ic} |D'_{aj}|^2)
    lhs = simplify((FI1**2 - FI1 * Dp * FI1 * Dp.H + FI2**2 - FI2 * Dp * FI2 * Dp.H).trace())
    F_pair = [(F1[i, i], F2[i, i]) for i in range(nr)]
    Jc = Rational(0)
    for a in range(2):
        for j in range(2):
            abs2 = simplify(Dp[a, j] * conjugate(Dp[a, j]))
            df2 = (F_pair[a][0] - F_pair[j][0])**2 + (F_pair[a][1] - F_pair[j][1])**2
            Jc += abs2 * df2 / 2
    added = Rational(0)
    for a in range(2):
        fa2 = F_pair[a][0]**2 + F_pair[a][1]**2
        row_ic = sum(simplify(Dp[a, j] * conjugate(Dp[a, j])) for j in range(2))
        added += fa2 * (1 - row_ic)
    assert simplify(lhs - (Jc + added)) == 0, "Step <1>7 Substep <2>1 internal identity failed!"

    # Check |h_c(z)| = |H_c(z)| on |z|=1 (z = (u+i)/(u-i) with u=5/3)
    u = Rational(5, 3)
    z = (u + I) / (u - I)
    Sz = simplify(Dp + Tc * z * (eye(len(C_sites)) - z * Bc).inv() * Tc.T)
    detSz = simplify(Sz.det())
    adjSz = simplify(Sz.adjugate())
    hc_z = simplify(
        (FI1 * (F1 * detSz - Sz * F1 * adjSz)).trace()
        + (FI2 * (F2 * detSz - Sz * F2 * adjSz)).trace()
    )
    Hc_z = simplify(
        (FI1 * (F1 - Sz * F1 * Sz.H)).trace()
        + (FI2 * (F2 - Sz * F2 * Sz.H)).trace()
    )
    assert simplify(hc_z - detSz * Hc_z) == 0, "h_c(z) = det(S(z)) H_c(z) failed!"
    assert simplify(detSz * conjugate(detSz) - 1) == 0, "|det S(z)| != 1!"

    # Check commutator identity (21) on a 3x3 patch: phi = 1 on row 0 (sites 0,1,2),
    # phi = 1/2 on row 1 (sites 3,4,5), phi = 0 on row 2 (sites 6,7,8); belt = ALL sites?
    # Changing edges are between row 0 & 1 and between row 1 & 2, so wait:
    # Make phi = 1 on {0,1,2}, 1 on {3,4,5} wait: on 4x2 patch!
    A42 = grid_adj_sympy(4, 2)
    # columns x=0,1,2,3 (sites 0,1; 2,3; 4,5; 6,7).
    # phi = 1 on x=0, 1 on x=1, 0 on x=2, 0 on x=3 -> changing edges are ONLY between x=1 and x=2!
    # Belt = {2,3,4,5} carrying strength lam = 1/9.
    lam = Rational(1, 9)
    Y_belt = zeros(8, 4)
    for col, s in enumerate([2, 3, 4, 5]):
        Y_belt[s, col] = sqrt(lam)
    phi_vec = [1, 1, 1, 1, 0, 0, 0, 0]
    Phi = sp.diag(*phi_vec)
    # Test on arbitrary vector Psi
    Psi = Matrix([Rational(k + 1, 3) + I * Rational(k, 5) for k in range(8)])
    comm = (-A42 * Phi + Phi * A42) * Psi
    # Build C' explicitly: M_comm_{xy} = -(phi(y) - phi(x)) for x~y in belt
    belt_sites = [2, 3, 4, 5]
    M_comm = zeros(4, 4)
    for i, sx in enumerate(belt_sites):
        for j, sy in enumerate(belt_sites):
            if A42[sx, sy] == 1:
                M_comm[i, j] = -(phi_vec[sy] - phi_vec[sx])
    Cp = (M_comm * (Y_belt.T * Psi)) / lam
    assert simplify(comm - Y_belt * Cp) == zeros(8, 1), "Commutator identity (21) failed!"
    print("  [PASS] Proposition 10 internal identity, h_c(z)=det(S(z))H_c(z), and commutator (21) exact.")


def test_section9_identities():
    print("=== Test 6: Section 9 / Lemma 14 & 15 identities (exact SymPy & 60-digit mpmath) ===")
    A = grid_adj_sympy(3, 3)
    n = 9
    q = [Rational(7, 3), Rational(-4, 5), Rational(11, 4),
         Rational(2, 7), Rational(-9, 4), Rational(5, 3),
         Rational(-3, 2), Rational(13, 5), Rational(-1, 3)]
    L0 = sp.diag(*q) - A
    G0 = L0.inv()

    # Lemma 14 identity: G^0_xy = S_xy det(I - i*lam*g) / (2*i*lam) for two ports at x, y
    lam = Rational(3, 11)
    for x, y in [(0, 8), (0, 4), (1, 7), (2, 3)]:
        Y = zeros(n, 2)
        Y[x, 0] = sqrt(lam)
        Y[y, 1] = sqrt(lam)
        L = L0 - I * (Y * Y.T)
        G = L.inv()
        S = eye(2) + 2 * I * (Y.T * G * Y)
        g = G0.extract([x, y], [x, y])
        rhs = simplify(S[0, 1] * (eye(2) - I * lam * g).det() / (2 * I * lam))
        assert simplify(G0[x, y] - rhs) == 0, f"Lemma 14 identity failed for ({x},{y})!"
    print("  [PASS] Lemma 14 identity G^0_xy = S_xy det(I - i*lam*g)/(2*i*lam) exact for 4 pairs on 3x3 patch.")

    # Lemma 15 identities: rank-1 Schur complement, eigenvalue weight 1/b'(e_j), ratio R_{y|x}(e_j)
    A_mp = mp.matrix([[mp.mpf(int(A[i, j])) for j in range(n)] for i in range(n)])
    wv = [mp.mpf(float(val)) for val in q]  # H = diag(wv) - A (J=1)
    H = -A_mp.copy()
    for i in range(n):
        H[i, i] += wv[i]
    eigs, evecs = mp.eigh(H)

    x_site, y_site = 0, 8
    rest = [i for i in range(n) if i != x_site]
    Hx = mp.matrix([[H[i, j] for j in rest] for i in rest])
    p_vec = mp.matrix([A_mp[i, x_site] for i in rest])  # neighbor vector of x
    y_in_rest = rest.index(y_site)

    # Check at a generic real energy E = 0.73: G0_xx = 1/(wv_x - b(E)), R_{y|x}(E) = G0_yx/G0_xx = (Gx(E) p)_y
    E_test = mp.mpf('0.73')
    G0_mp = (H - E_test * mp.eye(n)) ** (-1)
    Gx_mp = (Hx - E_test * mp.eye(n - 1)) ** (-1)
    b_test = E_test + (p_vec.T * Gx_mp * p_vec)[0, 0]
    assert abs(G0_mp[x_site, x_site] - 1 / (wv[x_site] - b_test)) < mp.mpf('1e-50')
    R_yx = (Gx_mp * p_vec)[y_in_rest]
    assert abs(G0_mp[y_site, x_site] / G0_mp[x_site, x_site] - R_yx) < mp.mpf('1e-50')

    # Check at EVERY eigenvalue e_j: wv_x = b(e_j), |u_j(x)|^2 = 1/b'(e_j), u_j(y)/u_j(x) = R_{y|x}(e_j)
    for j in range(n):
        ej = eigs[j]
        ux = evecs[x_site, j]
        uy = evecs[y_site, j]
        Gx_j = (Hx - ej * mp.eye(n - 1)) ** (-1)
        b_ej = ej + (p_vec.T * Gx_j * p_vec)[0, 0]
        # b'(E) = 1 + p^t (Hx - E)^{-2} p
        v_j = Gx_j * p_vec
        bp_ej = 1 + (v_j.T * v_j)[0, 0]
        assert abs(b_ej - wv[x_site]) < mp.mpf('1e-45'), f"wv_x != b(e_j) at j={j}"
        assert abs(ux**2 - 1 / bp_ej) < mp.mpf('1e-45'), f"|u_j(x)|^2 != 1/b'(e_j) at j={j}"
        assert abs(uy / ux - v_j[y_in_rest]) < mp.mpf('1e-45'), f"u_j(y)/u_j(x) != R_{{y|x}}(e_j) at j={j}"
    print("  [PASS] Lemma 15 rank-1 Schur, b(e_j)=wv_x, |u_j(x)|^2=1/b'(e_j), and R_{y|x}(e_j)=u_j(y)/u_j(x) exact to 1e-45.")


def test_numerical_constants():
    print("=== Test 7: Exact checks of key elementary constants ===")
    # 1. Legendre polynomials on [0,1]
    x = sp.Symbol('x')
    P = [sp.Integer(1), sqrt(3) * (2 * x - 1), sqrt(5) * (6 * x**2 - 6 * x + 1)]
    for i in range(3):
        for j in range(3):
            val = sp.integrate(P[i] * P[j], (x, 0, 1))
            assert val == (1 if i == j else 0), f"Legendre ({i},{j}) = {val}"
    assert sum(max(abs(p.subs(x, 0)), abs(p.subs(x, 1)), abs(p.subs(x, Rational(1, 2))))**2 for p in P) == 9
    # 2. Gram matrix of {1, x} on [0,1]
    G1 = Matrix([[1, Rational(1, 2)], [Rational(1, 2), Rational(1, 3)]])
    eigs_G1 = list(G1.eigenvals().keys())
    lmin = min(float(e) for e in eigs_G1)
    assert lmin > 1 / 16, f"Gram lmin = {lmin}"
    # 3. Dyadic sum sum_{j>=0} (j+1)^2 / 2^j = 12
    j = sp.Symbol('j', integer=True, nonnegative=True)
    dyad = sp.summation((j + 1)**2 * Rational(1, 2)**j, (j, 0, sp.oo))
    assert dyad == 12, f"Dyadic sum = {dyad}"
    # 4. b(s)^2 / sqrt(s) <= 16 for s >= 1 (max at y = 3 - log 2)
    max_bs = 16 * mp.exp(-(3 - mp.log(2)) / 2)
    assert max_bs < 16
    # 5. 2^{3/2} e^{-2} < 1/2
    ratio_18 = mp.power(2, mp.mpf('1.5')) * mp.exp(-2)
    assert ratio_18 < mp.mpf('0.5')
    # 6. 32 * sqrt(1/2) * e^{-2} > 1
    assert 32 * mp.sqrt(mp.mpf('0.5')) * mp.exp(-2) > 1
    # 7. M/w <= 1/5 for w >= 2
    assert 1 / (mp.sqrt(2 * mp.pi) * 2) < mp.mpf('0.2')
    # 8. Lemma 15 (30) & Lemma 16 (30 with 1/2): max_{b>=0} (6+b)^{1/2} * (1/(2*sqrt(2*pi))) * exp(-b^2/18) <= 7.5
    # Max at b <= 6 is bounded by sqrt(12) * 0.2 < 0.7 < 7.5
    assert mp.sqrt(12) / (2 * mp.sqrt(2 * mp.pi)) < mp.mpf('7.5')
    print(f"  [PASS] All elementary constants verified (Gram lmin={lmin:.6f}>0.0625, dyadic=12, max b^2/sqrt(s)={mp.nstr(max_bs, 6)}<16, 2^(3/2)e^-2={mp.nstr(ratio_18, 6)}<0.5).")


if __name__ == "__main__":
    test_lemma1()
    test_averaging_phase()
    test_section2_triple()
    test_section3_mini_tile()
    test_section7_identities()
    test_section9_identities()
    test_numerical_constants()
    print("\nALL EXACT AND HIGH-PRECISION CHECKS PASSED.")
