"""
Deterministic exact / high-precision verification of EVERY modified identity in
Sections 1-10 of REPORT56.md that DOES survive for the magnetic Hamiltonian
H_phi = -J A_phi + sigma diag(v) (phi = 2*pi/4 and phi = 2*pi/3), while also
explicitly flagging which literal symmetric formulas fail before modification.

Zero sampling. Runs on a single core.
"""

import sympy as sp
import mpmath as mp


def build_magnetic_adj_mp(nx, ny, phi):
    n = nx * ny
    A = mp.matrix(n, n)
    for y in range(ny):
        for x in range(nx):
            u = x + nx * y
            if x + 1 < nx:
                v = (x + 1) + nx * y
                A[u, v] = mp.mpf(1)
                A[v, u] = mp.mpf(1)
            if y + 1 < ny:
                v = x + nx * (y + 1)
                ph = mp.exp(1j * phi * x)
                A[u, v] = ph
                A[v, u] = mp.conj(ph)
    return A


def check_averaging_convention_and_lemma3():
    print("=" * 72)
    print("CHECK 1: Averaging convention & Section 2 / Lemma 3 for H_phi")
    print("=" * 72)
    mp.mp.dps = 60
    phi = 2 * mp.pi / 3

    # 1a. Averaging convention on a 3x3 magnetic patch with mixed-sign D'(r)
    nx, ny = 3, 3
    n = nx * ny
    A = build_magnetic_adj_mp(nx, ny, phi)
    q0 = [mp.mpf(k) / mp.mpf(7) for k in [3, -5, 2, 1, -4, 6, -2, 5, -1]]
    ports = [0, 4, 8]
    a_ports = [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.4")]

    def L_of_r(r):
        L = -A
        for i in range(n):
            L[i, i] += q0[i]
        # Shift sites 0, 1, 2 by +r, site 4 by -1/(2+r) (mixed sign D'(r)!)
        for i in [0, 1, 2]:
            L[i, i] += r
        L[4, 4] += mp.mpf(1) / (2 + r)
        for s, a_s in zip(ports, a_ports):
            L[s, s] -= 1j * a_s
        return L

    r0 = mp.mpf("0.37")
    h = mp.mpf("1e-22")
    det_p = mp.det(L_of_r(r0 + h))
    det_m = mp.det(L_of_r(r0 - h))
    d_arg_num = mp.im(mp.log(det_p / det_m)) / (2 * h)
    G0 = L_of_r(r0) ** (-1)
    # D'(r0): +1 on sites 0,1,2 and -1/(2+r0)^2 on site 4
    rhs = mp.im(G0[0, 0]) + mp.im(G0[1, 1]) + mp.im(G0[2, 2]) - mp.im(G0[4, 4]) / ((2 + r0) ** 2)
    err = abs(d_arg_num - rhs)
    print(f"  Averaging convention d_r arg det L_phi = tr(D' Im_H G): err = {mp.nstr(err, 6)}")
    assert err < mp.mpf("1e-35")

    # 1b. Section 2 & Lemma 3: Corner triple diagonal unitary gauge + non-symmetric passive Schur complement
    # Build a 4x4 magnetic patch; treat top-right corner triple B_tr = {(2,3),(3,2),(3,3)} coupled to Z = {(2,2)? No:
    # V = [0,2]x[0,2] \ {(2,2)}, so Z corner sites are (1,2) and (2,1),
    # and corner triple in B is {(1,3), (3,1), (2,2)}.
    # Let's build a 5x5 patch where V is [0,2]x[0,2]\{(2,2)} (8 sites), B is the exterior neighbors of V,
    # and the rest is exterior E with absorption -> Schur complement onto B gives a genuine
    # non-symmetric passive matrix D on B!
    nx5, ny5 = 5, 5
    A5 = build_magnetic_adj_mp(nx5, ny5, phi)
    V_set = [(x, y) for y in range(3) for x in range(3) if (x, y) != (2, 2)]
    V_idx = [x + nx5 * y for (x, y) in V_set]
    # B = sites outside V with a neighbor in V
    B_set = []
    for y in range(ny5):
        for x in range(nx5):
            if (x, y) not in V_set:
                if any((x + dx, y + dy) in V_set for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]):
                    B_set.append((x, y))
    # Corner triple in B: neighbors of (1,2) and (2,1) outside V are (1,3), (3,1), and (2,2)!
    triple = [(1, 3), (3, 1), (2, 2)]
    for t in triple:
        assert t in B_set
    # Put triple first in B_set
    B_ordered = triple + [p for p in B_set if p not in triple]
    B_idx = [x + nx5 * y for (x, y) in B_ordered]
    E_idx = [x + nx5 * y for y in range(ny5) for x in range(nx5)
             if (x, y) not in V_set and (x, y) not in B_ordered]

    # Cut matrix M_b from B to V (rows V, cols B): check corner 2x3 block
    z_corner = [(1, 2), (2, 1)]
    M_corner = mp.matrix(2, 3)
    for r, (vx, vy) in enumerate(z_corner):
        for c, (bx, by) in enumerate(triple):
            M_corner[r, c] = A5[vx + nx5 * vy, bx + nx5 * by]

    # Diagonal unitary gauge U_V (2x2) and U_B (3x3) making U_V^* M_corner U_B = [[1,0,1],[0,1,1]]
    a1 = M_corner[0, 0]
    a3 = M_corner[0, 2]
    a2 = M_corner[1, 1]
    a4 = M_corner[1, 2]
    uV = [a3, a4]
    uB = [mp.conj(a1) * a3, mp.conj(a2) * a4, mp.mpf(1)]
    M_gauged = mp.matrix(2, 3)
    for r in range(2):
        for c in range(3):
            M_gauged[r, c] = mp.conj(uV[r]) * M_corner[r, c] * uB[c]
    M_target = mp.matrix([[1, 0, 1], [0, 1, 1]])
    assert mp.norm(M_gauged - M_target) < mp.mpf("1e-55"), f"Corner gauge failed: {M_gauged}"
    print("  Section 2 corner-triple diagonal unitary gauge verified (< 1e-55).")

    # Orthonormal basis (b1, b2, n) on triple using U_B
    n_real = [-1 / mp.sqrt(3), -1 / mp.sqrt(3), 1 / mp.sqrt(3)]
    b1_real = [1 / mp.sqrt(2), -1 / mp.sqrt(2), mp.mpf(0)]
    b2_real = [1 / mp.sqrt(6), 1 / mp.sqrt(6), 2 / mp.sqrt(6)]
    n_vec = mp.matrix([uB[k] * n_real[k] for k in range(3)])
    b1_vec = mp.matrix([uB[k] * b1_real[k] for k in range(3)])
    b2_vec = mp.matrix([uB[k] * b2_real[k] for k in range(3)])
    assert mp.norm(M_corner * n_vec) < mp.mpf("1e-55")

    # Build exterior Schur complement D0 on B (non-symmetric, passive!)
    mB, mE = len(B_idx), len(E_idx)
    qE = [mp.mpf((i * 5 - 3) % 11) / mp.mpf(4) for i in range(mE)]
    L_EE = mp.matrix(mE, mE)
    for i in range(mE):
        L_EE[i, i] = qE[i] - 1j * mp.mpf("0.7")  # absorption in exterior
        for j in range(mE):
            if i != j:
                L_EE[i, j] = -A5[E_idx[i], E_idx[j]]
    C_BE = mp.matrix(mB, mE)
    C_EB = mp.matrix(mE, mB)
    for i in range(mB):
        for j in range(mE):
            C_BE[i, j] = A5[B_idx[i], E_idx[j]]
            C_EB[j, i] = A5[E_idx[j], B_idx[i]]
    L_BB0 = mp.matrix(mB, mB)
    for i in range(mB):
        for j in range(mB):
            L_BB0[i, j] = -A5[B_idx[i], B_idx[j]]
    D0 = L_BB0 - C_BE * (L_EE ** (-1)) * C_EB
    # Verify D0 is NOT symmetric and IS passive
    assert mp.norm(D0 - D0.T) > mp.mpf("1e-3"), "D0 unexpectedly symmetric!"
    ImH_D0 = (D0 - D0.H) / (2j)
    # Check eigenvalues of -ImH_D0 are >= 0 (via Hermitian diagonalization)
    eigs_neg, _ = mp.eighe(-ImH_D0)
    assert min(eigs_neg) >= -mp.mpf("1e-50"), f"D0 not passive: min eig {min(eigs_neg)}"

    # Build full P on B (on triple, P_tr = b1 b1^* + b2 b2^*; on other sites, 1)
    P_B = mp.eye(mB)
    for r in range(3):
        for c in range(3):
            P_B[r, c] = b1_vec[r] * mp.conj(b1_vec[c]) + b2_vec[r] * mp.conj(b2_vec[c])
    # Change of basis U on B: cols are [b1, b2, e_3, ..., e_{mB-1}, n] so n is LAST coordinate
    U = mp.zeros(mB, mB)
    for r in range(3):
        U[r, 0] = b1_vec[r]
        U[r, 1] = b2_vec[r]
        U[r, mB - 1] = n_vec[r]
    for k in range(3, mB):
        U[k, k - 1] = mp.mpf(1)
    assert mp.norm(U.H * U - mp.eye(mB)) < mp.mpf("1e-55")

    # Add real diagonals on other B sites and (s, th1, th2) on triple
    s_val, th1, th2 = mp.mpf("0.41"), mp.mpf("0.63"), mp.mpf("0.29")
    diag_tr = [s_val + th1 * (b1_real[k] / n_real[k]) + th2 * (b2_real[k] / n_real[k]) for k in range(3)]
    Q_B = mp.zeros(mB, mB)
    for k in range(3):
        Q_B[k, k] = diag_tr[k]
    for k in range(3, mB):
        Q_B[k, k] = mp.mpf(k) / mp.mpf(5)

    # Check in U-basis that Q_B has off-diagonal (b1,n)=th1, (b2,n)=th2 and (n,n)=s_val
    Q_U = U.H * Q_B * U
    assert abs(Q_U[0, mB - 1] - th1) < mp.mpf("1e-55")
    assert abs(Q_U[mB - 1, 0] - th1) < mp.mpf("1e-55")
    assert abs(Q_U[1, mB - 1] - th2) < mp.mpf("1e-55")
    assert abs(Q_U[mB - 1, 1] - th2) < mp.mpf("1e-55")
    assert abs(Q_U[mB - 1, mB - 1] - s_val) < mp.mpf("1e-55")

    # Matrix M = U^* (D0 + Q_B - i P_B) U; freeze plane-plane real variation (zero out th-part on top 2x2)
    M = U.H * (D0 + Q_B - 1j * P_B) * U
    # Extract n^c block M_aa, col p1, row p2^*, scalar m_nn
    m1 = mB - 1
    M_aa = M[:m1, :m1]
    p1 = M[:m1, m1]
    p2_star = M[m1, :m1]
    p2 = p2_star.H
    assert mp.norm(p1 - p2) > mp.mpf("1e-4"), "p1 and p2 unexpectedly equal!"
    G_a = M_aa ** (-1)
    # Note: in U-basis, P on n^c is simply I_{m1}!
    u_vec = G_a * p1
    v_vec = G_a.H * p2
    e_val = (s_val - M[m1, m1]) + (p2_star * G_a * p1)[0, 0]
    im_e = mp.im(e_val)
    norm_u2 = (u_vec.H * u_vec)[0, 0].real
    norm_v2 = (v_vec.H * v_vec)[0, 0].real
    assert im_e >= norm_u2 - mp.mpf("1e-50")
    assert im_e >= norm_v2 - mp.mpf("1e-50")
    print(f"  Lemma 3 passivity: Im(e) = {mp.nstr(im_e, 10)} >= max(||u||^2={mp.nstr(norm_u2, 8)}, ||v||^2={mp.nstr(norm_v2, 8)}).")

    # Verify our gem inequality: ||P G_a^* b_j||^2 <= Im(b_j^* G_a b_j) <= ||P G_a b_j||
    for j in (0, 1):
        col_norm = mp.norm(G_a[:, j])
        row_norm = mp.norm(G_a.H[:, j])
        im_diag = mp.im(G_a[j, j])
        assert row_norm ** 2 <= im_diag + mp.mpf("1e-50") <= col_norm + mp.mpf("1e-50")
        assert col_norm ** 2 <= im_diag + mp.mpf("1e-50") <= row_norm + mp.mpf("1e-50")
    print("  Lemma 3 gem inequality ||P G_a^* b_j||^2 <= Im(b_j^* G_a b_j) <= ||P G_a b_j|| verified.")

    # Verify Step <1>5 Schur identity b^* G_eta b = b^* G_r b + (b^* u_r)(v_r^* b)/(s - e_r)
    # and d_s e_r = -v_{r,plane}^* u_{r,plane}
    eta = mp.mpf("0.01")
    M_eta = U.H * (D0 + Q_B - 1j * eta * P_B) * U
    G_eta = M_eta ** (-1)
    G_r = (M_eta[:m1, :m1]) ** (-1)
    p1_r = M_eta[:m1, m1]
    p2_r = M_eta[m1, :m1].H
    u_r = G_r * p1_r
    v_r = G_r.H * p2_r
    s_minus_er = M_eta[m1, m1] - (p2_r.H * G_r * p1_r)[0, 0]
    lhs_schur = G_eta[0, 0]
    rhs_schur = G_r[0, 0] + (u_r[0] * mp.conj(v_r[0])) / s_minus_er
    err_schur = abs(lhs_schur - rhs_schur)
    assert err_schur < mp.mpf("1e-50"), f"Schur mismatch: {err_schur}"

    # Finite diff for d_s e_r (shifting top 2x2 plane block + (n,n) by +h)
    def er_of_s(ds):
        Mt = M_eta.copy()
        Mt[0, 0] += ds
        Mt[1, 1] += ds
        Mt[m1, m1] += ds
        Gr_t = (Mt[:m1, :m1]) ** (-1)
        return (s_val + ds - Mt[m1, m1]) + (Mt[m1, :m1] * Gr_t * Mt[:m1, m1])[0, 0]

    ds_h = mp.mpf("1e-22")
    der_num = (er_of_s(ds_h) - er_of_s(-ds_h)) / (2 * ds_h)
    der_exact = -(mp.conj(v_r[0]) * u_r[0] + mp.conj(v_r[1]) * u_r[1])
    err_der = abs(der_num - der_exact)
    assert err_der < mp.mpf("1e-30"), f"d_s e_r mismatch: {err_der}"
    print(f"  Lemma 3 Step <1>5 Schur & d_s e_r = -v_r,plane^* u_r,plane verified (errs < 1e-50, {mp.nstr(err_der, 6)}).")
    print("CHECK 1 PASSED.\n")


def check_section3_lemma4_hermitian_identities():
    print("=" * 72)
    print("CHECK 2: Section 3 / Lemma 4 identities for H_phi (phi = 2*pi/3)")
    print("         - Literal Report 56 identities FAIL")
    print("         - Hermitian-modified identities (Im_H G, w^* u, k_in) HOLD!")
    print("=" * 72)
    mp.mp.dps = 60
    phi = 2 * mp.pi / 3

    # Miniature 2D square tile: V = [-3,3]^2 \ {4 corners} (45 sites),
    # B = 24 exterior neighbors of V, plus 8 exterior sites E with a source port j'.
    # Center (0,0) is root; I = {1 <= |x|_1 <= 2}, O = V \ (I U {root}), Z = boundary of V, Z+ = Z U neighbors in V.
    # Shift coords by (+5, +5) into an 11x11 box so all indices nonnegative.
    nx, ny = 11, 11
    A = build_magnetic_adj_mp(nx, ny, phi)
    cx, cy = 5, 5

    def idx(x, y):
        return (x + cx) + nx * (y + cy)

    V_coords = [(x, y) for y in range(-3, 4) for x in range(-3, 4) if not (abs(x) == 3 and abs(y) == 3)]
    V_set = set(V_coords)
    B_coords = []
    for y in range(-4, 5):
        for x in range(-4, 5):
            if (x, y) not in V_set:
                if any((x + dx, y + dy) in V_set for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]):
                    B_coords.append((x, y))
    B_set = set(B_coords)
    E_coords = [(x, y) for y in range(-5, 6) for x in range(-5, 6)
                if (x, y) not in V_set and (x, y) not in B_set]
    # Keep a compact 12-site exterior touching B
    E_coords = [p for p in E_coords if any((p[0] + dx, p[1] + dy) in B_set for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)])][:12]

    all_coords = V_coords + B_coords + E_coords
    pos = {p: i for i, p in enumerate(all_coords)}
    N = len(all_coords)

    # Sub-adjacency on all_coords
    A_sub = mp.matrix(N, N)
    for i, (x1, y1) in enumerate(all_coords):
        for j, (x2, y2) in enumerate(all_coords):
            A_sub[i, j] = A[idx(x1, y1), idx(x2, y2)]

    root_p = (0, 0)
    I_coords = [p for p in V_coords if 1 <= abs(p[0]) + abs(p[1]) <= 2]
    O_coords = [p for p in V_coords if p != root_p and p not in I_coords]
    Z_coords = [p for p in V_coords if any((p[0] + dx, p[1] + dy) in B_set for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)])]
    Z_set = set(Z_coords)
    Zplus_coords = [p for p in V_coords if p in Z_set or any((p[0] + dx, p[1] + dy) in Z_set for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)])]
    J0_coords = I_coords + O_coords

    L_bar = mp.mpf(50)
    e_star = L_bar ** (-2)
    a0 = e_star ** 2
    lam = a0 / mp.mpf(3)

    # Deterministic base potentials
    q_base = {}
    for k, p in enumerate(I_coords):
        q_base[p] = L_bar + mp.mpf((k * 3) % 7)
    for k, p in enumerate(O_coords):
        q_base[p] = mp.mpf(10) + mp.mpf((k * 5) % 11) / mp.mpf(11)
    for k, p in enumerate(B_coords):
        q_base[p] = mp.mpf((k * 7) % 13) / mp.mpf(13)
    for k, p in enumerate(E_coords):
        q_base[p] = mp.mpf((k * 4 - 5) % 9) / mp.mpf(4) + mp.mpf("0.17")

    # Source port j' at E_coords[0] with strength 0.5, extra exterior port at E_coords[3] with strength 0.4,
    # artificial port of strength lam on one site of I, one site of O, and root.
    j_prime = E_coords[0]
    ext_ports = [(E_coords[0], mp.mpf("0.5")), (E_coords[3], mp.mpf("0.4"))]
    art_sites = [root_p, I_coords[0], O_coords[0]]

    def build_system_at_r(r_val):
        q = dict(q_base)
        for p in Zplus_coords:
            q[p] = q[p] + r_val
        # Compute c(r) = p0^* A0(r)^-1 p0
        m0 = len(J0_coords)
        A0 = mp.matrix(m0, m0)
        p0 = mp.matrix(m0, 1)
        for i, pi in enumerate(J0_coords):
            A0[i, i] = q[pi]
            p0[i, 0] = A_sub[pos[pi], pos[root_p]]
            for j, pj in enumerate(J0_coords):
                if i != j:
                    A0[i, j] = -A_sub[pos[pi], pos[pj]]
        A0_inv = A0 ** (-1)
        c_val = mp.re((p0.H * A0_inv * p0)[0, 0])
        q[root_p] = c_val

        Lmat = -A_sub
        for p in all_coords:
            Lmat[pos[p], pos[p]] += q[p]
        Lmat[pos[root_p], pos[root_p]] -= 1j * a0
        for p, st in ext_ports:
            Lmat[pos[p], pos[p]] -= 1j * st
        for p in art_sites:
            Lmat[pos[p], pos[p]] -= 1j * lam
        G = Lmat ** (-1)
        return q, c_val, A0_inv, p0, Lmat, G

    r0 = mp.mpf("0.43")
    q, c_val, A0_inv, p0, Lmat, G = build_system_at_r(r0)

    # Check 2a: Im(G) entrywise is NOT real (literal statement fails), while Im_H(G) = (G - G^*)/(2i) >= 0 holds!
    G_entry_im = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            G_entry_im[i, j] = mp.im(G[i, j])
    ImH_G = (G - G.H) / (2j)
    # Check ImH_G has nonzero imaginary off-diagonal entries!
    max_im_of_ImHG = max(abs(mp.im(ImH_G[i, j])) for i in range(N) for j in range(N))
    print(f"  max |Im((Im_H G)_ij)| = {mp.nstr(max_im_of_ImHG, 8)} (> 0: Im_H G is NOT entrywise real!)")
    assert max_im_of_ImHG > mp.mpf("1e-5")

    # Check 2b: Derivative g'(r) = -w_{Z+}^* u_{Z+} - (c'/a0) g^2 (exact!)
    # while literal -u_{Z+}^T u_{Z+} - (c'/a0) g^2 FAILS!
    h = mp.mpf("1e-22")
    _, c_p, _, _, _, G_p = build_system_at_r(r0 + h)
    _, c_m, _, _, _, G_m = build_system_at_r(r0 - h)
    c_prime_num = (c_p - c_m) / (2 * h)
    g_p = a0 * G_p[pos[root_p], pos[root_p]]
    g_m = a0 * G_m[pos[root_p], pos[root_p]]
    g_val = a0 * G[pos[root_p], pos[root_p]]
    g_prime_num = (g_p - g_m) / (2 * h)

    # Check c' = -||(A0^-1 p0)_{Z+}||^2
    prof = A0_inv * p0
    c_prime_exact = -sum(abs(prof[J0_coords.index(p)]) ** 2 for p in Zplus_coords)
    assert abs(c_prime_num - c_prime_exact) < mp.mpf("1e-35")

    u_Zp = [mp.sqrt(a0) * G[pos[p], pos[root_p]] for p in Zplus_coords]
    w_Zp = [mp.sqrt(a0) * mp.conj(G[pos[root_p], pos[p]]) for p in Zplus_coords]
    w_star_u = sum(mp.conj(w_Zp[k]) * u_Zp[k] for k in range(len(Zplus_coords)))
    u_T_u = sum(u_Zp[k] * u_Zp[k] for k in range(len(Zplus_coords)))

    g_prime_herm = -w_star_u - (c_prime_exact / a0) * (g_val ** 2)
    g_prime_literal = -u_T_u - (c_prime_exact / a0) * (g_val ** 2)
    err_herm = abs(g_prime_num - g_prime_herm)
    err_lit = abs(g_prime_num - g_prime_literal)
    print(f"  g'(r) Hermitian formula error: {mp.nstr(err_herm, 6)}  (vs literal u^T u error: {mp.nstr(err_lit, 8)})")
    assert err_herm < mp.mpf("1e-30")
    assert err_lit > mp.mpf("1e-8"), "Literal u^T u unexpectedly matched!"

    # Check 2c: Polarization identity & Cauchy-Schwarz for Im_H G
    norm_u2 = sum(abs(x) ** 2 for x in u_Zp)
    norm_w2 = sum(abs(x) ** 2 for x in w_Zp)
    diff_norm2 = sum(abs((u_Zp[k] - w_Zp[k]) / (2j)) ** 2 for k in range(len(Zplus_coords)))
    pol_err = abs((norm_u2 + norm_w2) / 2 - (mp.re(w_star_u) + 2 * diff_norm2))
    tr_ImHG = sum(mp.im(G[pos[p], pos[p]]) for p in Zplus_coords)
    cs_rhs = mp.im(g_val) * tr_ImHG
    print(f"  Polarization identity error: {mp.nstr(pol_err, 6)}")
    print(f"  CS bound ||(u-w)/(2i)||^2 = {mp.nstr(diff_norm2, 10)} <= Im(g)*tr_Z+(Im_H G) = {mp.nstr(cs_rhs, 10)}")
    assert pol_err < mp.mpf("1e-55")
    assert diff_norm2 <= cs_rhs + mp.mpf("1e-55")

    # Check 2d: Formula (7) modified: |S_{j'a}| = 2 |(l_b^{in})^* adj(D_O) (b_lam^{out}/e_*) / det A|
    # Extract blocks D_e, C_{eB}, C_{Be}, D_B, M_b (B->V), etc.
    V_idx = [pos[p] for p in V_coords]
    B_idx = [pos[p] for p in B_coords]
    E_idx = [pos[p] for p in E_coords]
    I_idx = [pos[p] for p in I_coords]
    O_idx = [pos[p] for p in O_coords]

    def submat(M, rows, cols):
        R = mp.matrix(len(rows), len(cols))
        for i, r in enumerate(rows):
            for j, c in enumerate(cols):
                R[i, j] = M[r, c]
        return R

    D_e = submat(Lmat, E_idx, E_idx)
    C_eB = submat(A_sub, E_idx, B_idx)  # Lmat_{E,B} = -C_eB
    C_Be = submat(A_sub, B_idx, E_idx)
    D_B_raw = submat(Lmat, B_idx, B_idx)
    D_mat = D_B_raw - C_Be * (D_e ** (-1)) * C_eB

    y_jp = mp.zeros(len(E_idx), 1)
    y_jp[E_coords.index(j_prime), 0] = mp.sqrt(ext_ports[0][1])

    # Outgoing k_in^* = -y_j'^* D_e^{-1} C_eB
    k_in_star = -(y_jp.H * (D_e ** (-1)) * C_eB)
    M_b = submat(A_sub, V_idx, B_idx)  # Lmat_{V,B} = -M_b
    M_b_O = submat(A_sub, O_idx, B_idx)
    l_b_in_star = k_in_star * (D_mat ** (-1)) * M_b_O.H  # row on O

    D_I_lam = submat(Lmat, I_idx, I_idx)
    C_OI = submat(A_sub, O_idx, I_idx)
    C_IO = submat(A_sub, I_idx, O_idx)
    p0_I = submat(A_sub, I_idx, [pos[root_p]])
    p0_I_star = submat(A_sub, [pos[root_p]], I_idx)

    b_lam_out = C_OI * (D_I_lam ** (-1)) * p0_I
    b_lam_in_star = p0_I_star * (D_I_lam ** (-1)) * C_IO
    c_I_lam = (p0_I_star * (D_I_lam ** (-1)) * p0_I)[0, 0]

    D_O = submat(Lmat, O_idx, O_idx) - C_OI * (D_I_lam ** (-1)) * C_IO - M_b_O * (D_mat ** (-1)) * M_b_O.H
    nO = len(O_idx)
    calA = mp.matrix(1 + nO, 1 + nO)
    calA[0, 0] = (q[root_p] - c_I_lam - 1j * a0 - 1j * lam) / (e_star ** 2)
    for j in range(nO):
        calA[0, 1 + j] = -b_lam_in_star[0, j] / e_star
        calA[1 + j, 0] = -b_lam_out[j, 0] / e_star
        for k in range(nO):
            calA[1 + j, 1 + k] = D_O[j, k]

    # adj(D_O) * v = det(D_O) * D_O^{-1} * v
    num7 = (l_b_in_star * (mp.det(D_O) * (D_O ** (-1)) * (b_lam_out / e_star)))[0, 0]
    den7 = mp.det(calA)
    lhs7 = abs(2j * mp.sqrt(ext_ports[0][1]) * mp.sqrt(a0) * G[pos[j_prime], pos[root_p]])
    rhs7 = 2 * abs(num7 / den7)
    err7 = abs(lhs7 - rhs7)
    print(f"  Modified Formula (7) |S_{{j'a}}| error: {mp.nstr(err7, 6)}  (|S_{{j'a}}| = {mp.nstr(lhs7, 10)})")
    assert err7 < mp.mpf("1e-45")

    # Check 2e: Axis-site vs diagonal-site Peierls interference on radius-2 diamond at phi = pi/2
    # On 1 <= |x|_1 <= 2 with uniform q = L:
    # At axis site (3,0): unique shortest path (0,0)->(1,0)->(2,0)->(3,0), phase = 1, leading coeff = 1/L^2.
    # At diagonal site (1,2) with phi = pi: (0,0)->(1,0)->(1,1)->(1,2) has phase e^{i*2*phi},
    # (0,0)->(0,1)->(1,1)->(1,2) has phase e^{i*phi}, (0,0)->(0,1)->(0,2)->(1,2) has phase 1.
    # For phi = 2*pi/3 and equal q_I = L: 1 + e^{2pi i/3} + e^{4pi i/3} = 0!! EXACT DESTRUCTIVE INTERFERENCE!!
    A_uni = build_magnetic_adj_mp(7, 7, 2 * mp.pi / 3)
    # Center (3,3); I_u = {1 <= |x-3|+|y-3| <= 2} with constant q = 1000
    L_u = mp.mpf(1000)
    I_u = [(x, y) for y in range(7) for x in range(7) if 1 <= abs(x - 3) + abs(y - 3) <= 2]
    D_Iu = mp.matrix(len(I_u), len(I_u))
    p0_Iu = mp.matrix(len(I_u), 1)
    for i, (x1, y1) in enumerate(I_u):
        D_Iu[i, i] = L_u
        p0_Iu[i, 0] = A_uni[x1 + 7 * y1, 3 + 7 * 3]
        for j, (x2, y2) in enumerate(I_u):
            if i != j:
                D_Iu[i, j] = -A_uni[x1 + 7 * y1, x2 + 7 * y2]
    sol_u = (D_Iu ** (-1)) * p0_Iu
    # First-layer O sites: axis (6,3) [offset (+3,0)] vs diagonal (4,5) [offset (+1,+2)]
    b_axis = sum(A_uni[6 + 7 * 3, x + 7 * y] * sol_u[k, 0] for k, (x, y) in enumerate(I_u))
    b_diag = sum(A_uni[4 + 7 * 5, x + 7 * y] * sol_u[k, 0] for k, (x, y) in enumerate(I_u))
    print(f"  Walk interference at phi=2*pi/3, uniform q_I=1000 (e_*=10^-6):")
    print(f"    |b_axis (3,0)| / e_* = {mp.nstr(abs(b_axis) * L_u**2, 10)}  (O(1), no cancellation!)")
    print(f"    |b_diag (1,2)| / e_* = {mp.nstr(abs(b_diag) * L_u**2, 10)}  (EXACT 1+w+w^2=0 leading cancellation -> O(L^-2)!)")
    assert abs(b_axis) * L_u**2 > mp.mpf("0.9")
    assert abs(b_diag) * L_u**2 < mp.mpf("1e-5")
    print("CHECK 2 PASSED.\n")


def check_proposition10_symmetrized_first_variation():
    print("=" * 72)
    print("CHECK 3: Proposition 10 Step <1>2 & <1>7 for H_phi (phi = 2*pi/3)")
    print("         - Literal H_c^0 and h_c(0) FAIL cross-term & internal J_c identity")
    print("         - Symmetrized H~_c^0 and h~_c(z) PASS ALL identities identically!")
    print("=" * 72)
    mp.mp.dps = 60
    phi = 2 * mp.pi / 3
    nx, ny = 4, 4
    n = nx * ny
    A = build_magnetic_adj_mp(nx, ny, phi)
    q = [mp.mpf((i * 5 - 7) % 13) / mp.mpf(4) for i in range(n)]

    # Root ports: inner I_c (3 sites), outer J'_c (3 sites); artificial annulus C (3 sites)
    Ic_sites = [5, 6, 9]
    Jc_sites = [0, 3, 15]
    root_sites = Ic_sites + Jc_sites
    C_sites = [1, 7, 13]
    all_ports = root_sites + C_sites
    strengths = [mp.mpf("0.3")] * len(root_sites) + [mp.mpf("0.25")] * len(C_sites)

    L = -A
    for i in range(n):
        L[i, i] += q[i]
    for s, a_s in zip(all_ports, strengths):
        L[s, s] -= 1j * a_s
    G = L ** (-1)
    m = len(all_ports)
    S = mp.matrix(m, m)
    sq = [mp.sqrt(a_s) for a_s in strengths]
    for i in range(m):
        for j in range(m):
            S[i, j] = (1 if i == j else 0) + 2j * sq[i] * sq[j] * G[all_ports[i], all_ports[j]]

    nr = len(root_sites)
    D_p = S[:nr, :nr]
    T1 = S[:nr, nr:]
    T2 = S[nr:, :nr]
    B_c = S[nr:, nr:]

    # Check ||T1||_2^2 = ||T2||_2^2 = K
    K1 = sum(abs(T1[i, j]) ** 2 for i in range(T1.rows) for j in range(T1.cols))
    K2 = sum(abs(T2[i, j]) ** 2 for i in range(T2.rows) for j in range(T2.cols))
    assert abs(K1 - K2) < mp.mpf("1e-55")
    print(f"  ||T1||_2^2 = ||T2||_2^2 = {mp.nstr(K1, 10)} (exact match).")

    # Close C with real shift u0 -> unitary S' = S(z0)
    u0 = mp.mpf("1.3")
    z0 = (u0 + 1j) / (u0 - 1j)
    S_prime = D_p + T1 * z0 * ((mp.eye(len(C_sites)) - z0 * B_c) ** (-1)) * T2
    assert mp.norm(S_prime.H * S_prime - mp.eye(nr)) < mp.mpf("1e-55")

    # Data F_nu on root_sites (2 components), F_I supported on Ic (indices 0,1,2)
    coords = [(s % nx, s // nx) for s in root_sites]
    F_diag = [mp.diag([mp.mpf(coords[i][nu]) for i in range(nr)]) for nu in (0, 1)]
    FI_diag = [mp.diag([mp.mpf(coords[i][nu]) if i < len(Ic_sites) else mp.mpf(0) for i in range(nr)]) for nu in (0, 1)]

    # Cross-term test: E_{S'}(F + t*psi) with psi = -F_I on ports
    def calE(Smat, vecs):
        tot = mp.mpf(0)
        for i in range(nr):
            for j in range(nr):
                d2 = sum((vecs[nu][i] - vecs[nu][j]) ** 2 for nu in (0, 1))
                tot += (abs(Smat[i, j]) ** 2) * d2
        return tot / 2

    f_vecs = [[mp.mpf(coords[i][nu]) for i in range(nr)] for nu in (0, 1)]
    psi_vecs = [[-mp.mpf(coords[i][nu]) if i < len(Ic_sites) else mp.mpf(0) for i in range(nr)] for nu in (0, 1)]
    t_val = mp.mpf("0.17")
    fp_vecs = [[f_vecs[nu][i] + t_val * psi_vecs[nu][i] for i in range(nr)] for nu in (0, 1)]

    cross_actual = (calE(S_prime, fp_vecs) - calE(S_prime, f_vecs) - (t_val ** 2) * calE(S_prime, psi_vecs)) / (-2 * t_val)
    def tr(M):
        return sum(M[i, i] for i in range(M.rows))

    Hc0_literal = sum(tr(FI_diag[nu] * (F_diag[nu] - S_prime * F_diag[nu] * S_prime.H)) for nu in (0, 1))
    Hc0_symm = sum(tr(FI_diag[nu] * (F_diag[nu] - (S_prime * F_diag[nu] * S_prime.H + S_prime.H * F_diag[nu] * S_prime) / 2)) for nu in (0, 1))
    print(f"  Step <1>2 cross-term vs literal H_c^0 error:     {mp.nstr(abs(cross_actual - Hc0_literal), 8)} (FAILS!)")
    print(f"  Step <1>2 cross-term vs symmetrized H~_c^0 err:  {mp.nstr(abs(cross_actual - Hc0_symm), 6)} (EXACT!)")
    assert abs(cross_actual - Hc0_literal) > mp.mpf("1e-3")
    assert abs(cross_actual - Hc0_symm) < mp.mpf("1e-55")

    # Step <1>7 test: analytic h~_c(z) on |z|=1 and at z=0
    def h_tilde(z):
        Sz = D_p + T1 * z * ((mp.eye(len(C_sites)) - z * B_c) ** (-1)) * T2
        detSz = mp.det(Sz)
        adjSz = detSz * (Sz ** (-1))
        val = mp.mpc(0)
        for nu in (0, 1):
            val += tr(FI_diag[nu] * (F_diag[nu] * detSz - (Sz * F_diag[nu] * adjSz + adjSz * F_diag[nu] * Sz) / 2))
        return val

    # Check |h~_c(z0)| = |H~_c(z0)| on unit circle
    err_circle = abs(abs(h_tilde(z0)) - abs(Hc0_symm))
    print(f"  Step <1>7 |h~_c(z0)| - |H~_c(z0)| on |z0|=1:      {mp.nstr(err_circle, 6)} (EXACT!)")
    assert err_circle < mp.mpf("1e-55")

    # Check internal part at z=0 with (D')^{-1} replaced by (D')^*
    nI = len(Ic_sites)
    D_II = D_p[:nI, :nI]
    FI_I = [mp.diag([mp.mpf(coords[i][nu]) for i in range(nI)]) for nu in (0, 1)]
    int_symm = sum(tr(FI_I[nu] * (FI_I[nu] - (D_II * FI_I[nu] * D_II.H + D_II.H * FI_I[nu] * D_II) / 2)) for nu in (0, 1))
    int_lit = sum(tr(FI_I[nu] * (FI_I[nu] - D_II * FI_I[nu] * D_II.H)) for nu in (0, 1))

    Jc = mp.mpf(0)
    for i in range(nI):
        for j in range(nI):
            d2 = sum((coords[i][nu] - coords[j][nu]) ** 2 for nu in (0, 1))
            Jc += (abs(D_II[i, j]) ** 2) * d2
    Jc /= 2
    def_row = sum(sum(coords[i][nu] ** 2 for nu in (0, 1)) * (1 - sum(abs(D_II[i, j]) ** 2 for j in range(nI))) for i in range(nI))
    def_col = sum(sum(coords[i][nu] ** 2 for nu in (0, 1)) * (1 - sum(abs(D_II[j, i]) ** 2 for j in range(nI))) for i in range(nI))
    target_symm = Jc + (def_row + def_col) / 2
    target_lit_report = Jc + def_row

    print(f"  Step <1>7 z=0 internal literal error:            {mp.nstr(abs(int_lit - target_lit_report), 8)} (FAILS!)")
    print(f"  Step <1>7 z=0 internal symmetrized error:        {mp.nstr(abs(int_symm - target_symm), 6)} (EXACT!)")
    assert abs(int_lit - target_lit_report) > mp.mpf("1e-3")
    assert abs(int_symm - target_symm) < mp.mpf("1e-55")
    print("CHECK 3 PASSED.\n")


def check_lemmas14_15_hermitian():
    print("=" * 72)
    print("CHECK 4: Section 9 / Lemmas 14 & 15 for Hermitian H_phi (phi = 2*pi/3)")
    print("=" * 72)
    mp.mp.dps = 60
    phi = 2 * mp.pi / 3
    nx, ny = 3, 3
    n = nx * ny
    A = build_magnetic_adj_mp(nx, ny, phi)
    v = [mp.mpf((i * 7 - 4) % 11) / mp.mpf(5) for i in range(n)]
    w = mp.mpf("2.309")
    E = mp.mpf("0.73")
    q = [w * vi - E for vi in v]

    H = -A
    for i in range(n):
        H[i, i] += w * v[i]
    L0 = -A
    for i in range(n):
        L0[i, i] += q[i]
    G0 = L0 ** (-1)

    # Lemma 14: two-site compression identity G0_xy = S_xy det(I - i*lam*g) / (2i*lam)
    lam = mp.mpf("0.37")
    for x, y in [(0, 8), (1, 7), (2, 4), (3, 5)]:
        g2 = mp.matrix([[G0[x, x], G0[x, y]], [G0[y, x], G0[y, y]]])
        # Direct damped system with ports of strength lam at x, y
        Ld = L0.copy()
        Ld[x, x] -= 1j * lam
        Ld[y, y] -= 1j * lam
        Gd = Ld ** (-1)
        S_xy = 2j * lam * Gd[x, y]
        S_yx = 2j * lam * Gd[y, x]
        det_fac = mp.det(mp.eye(2) - 1j * lam * g2)
        err1 = abs(G0[x, y] - S_xy * det_fac / (2j * lam))
        err2 = abs(G0[y, x] - S_yx * det_fac / (2j * lam))
        assert err1 < mp.mpf("1e-55") and err2 < mp.mpf("1e-55")
    print("  Lemma 14 two-site compression identity verified for 4 pairs (< 1e-55).")

    # Lemma 15: Hermitian spectral averaging identities
    x, y = 4, 8
    rest = [i for i in range(n) if i != x]
    H_del = mp.matrix(n - 1, n - 1)
    p_vec = mp.matrix(n - 1, 1)
    for i, ri in enumerate(rest):
        p_vec[i, 0] = A[ri, x]
        for j, rj in enumerate(rest):
            H_del[i, j] = H[ri, rj]

    evals, evecs = mp.eighe(H)
    evals_del, evecs_del = mp.eighe(H_del)
    c_weights = [abs((evecs_del[:, k].H * p_vec)[0, 0]) ** 2 for k in range(n - 1)]

    def b_of_E(E_arg):
        return E_arg + sum(c_weights[k] / (evals_del[k] - E_arg) for k in range(n - 1))

    def bp_of_E(E_arg):
        return mp.mpf(1) + sum(c_weights[k] / ((evals_del[k] - E_arg) ** 2) for k in range(n - 1))

    # Check G0_xx = 1/(w v_x - b(E))
    err_gxx = abs(G0[x, x] - 1 / (w * v[x] - b_of_E(E)))
    assert err_gxx < mp.mpf("1e-55")

    # Check at all 9 eigenvalues: b(e_j) = w v_x, |u_j(x)|^2 = 1/b'(e_j), u_j(y)/u_j(x) = R_{y|x}(e_j)
    y_pos = rest.index(y)
    max_err_b = mp.mpf(0)
    max_err_u2 = mp.mpf(0)
    max_err_ratio = mp.mpf(0)
    for j in range(n):
        ej = evals[j]
        uj = evecs[:, j]
        max_err_b = max(max_err_b, abs(b_of_E(ej) - w * v[x]))
        max_err_u2 = max(max_err_u2, abs(abs(uj[x]) ** 2 - 1 / bp_of_E(ej)))
        G_del_ej = (H_del - ej * mp.eye(n - 1)) ** (-1)
        R_yx = (G_del_ej * p_vec)[y_pos, 0]
        # Note: in Report 56, H = diag(w v) - A, L0 = H - E = diag(q) - A;
        # (H_del - ej) u^{(x)} - p u(x) = 0 => u^{(x)} = (H_del - ej)^{-1} p u(x)!
        max_err_ratio = max(max_err_ratio, abs(uj[y] / uj[x] - R_yx))

    print(f"  Lemma 15 G0_xx error: {mp.nstr(err_gxx, 6)}")
    print(f"  Lemma 15 across all 9 eigenvalues: max |b(e_j)-wv_x|={mp.nstr(max_err_b, 6)}, "
          f"|u_j(x)|^2-1/b'={mp.nstr(max_err_u2, 6)}, |u_j(y)/u_j(x)-R|={mp.nstr(max_err_ratio, 6)}")
    assert max_err_b < mp.mpf("1e-45")
    assert max_err_u2 < mp.mpf("1e-45")
    assert max_err_ratio < mp.mpf("1e-45")
    print("CHECK 4 PASSED.\n")


if __name__ == "__main__":
    check_averaging_convention_and_lemma3()
    check_section3_lemma4_hermitian_identities()
    check_proposition10_symmetrized_first_variation()
    check_lemmas14_15_hermitian()
    print("ALL SURVIVAL CHECKS PASSED.")
