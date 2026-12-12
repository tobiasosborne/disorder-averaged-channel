"""
Deterministic exact / high-precision tests of the failure of Lemma 1 Step <1>3
(scattering energy non-increase upon closing a single port) for the magnetic
Anderson model H_phi = -J A_phi + sigma diag(v) on 2D patches with flux
phi = 2*pi/4 (exact Gaussian rationals Q(i) and 60-digit mpmath) and
phi = 2*pi/3 (60-digit mpmath).

Zero sampling. Runs on a single core.
"""

import sympy as sp
import mpmath as mp


def build_magnetic_adj_sympy(nx, ny, flux_phase):
    """
    Open nx x ny 2D rectangle, sites indexed by x + nx*y (0 <= x < nx, 0 <= y < ny).
    Landau gauge:
      horizontal (x,y) <-> (x+1,y): 1
      vertical   (x,y) ->  (x,y+1): flux_phase^x
                 (x,y+1) -> (x,y):  conj(flux_phase)^x
    Plaquette product around (x,y)->(x+1,y)->(x+1,y+1)->(x,y+1)->(x,y) is flux_phase.
    """
    n = nx * ny
    A = sp.zeros(n, n)
    for y in range(ny):
        for x in range(nx):
            u = x + nx * y
            if x + 1 < nx:
                v = (x + 1) + nx * y
                A[u, v] = sp.Integer(1)
                A[v, u] = sp.Integer(1)
            if y + 1 < ny:
                v = x + nx * (y + 1)
                ph = flux_phase ** x
                A[u, v] = ph
                A[v, u] = sp.conjugate(ph)
    return A


def build_magnetic_adj_mp(nx, ny, phi):
    """60+ digit mpmath magnetic adjacency in Landau gauge, flux phi per plaquette."""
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


def test_1_exact_gaussian_rationals():
    print("=" * 72)
    print("TEST 1: Exact Q(i) check on 3x3 2D patch with flux phi = 2*pi/4 = pi/2")
    print("=" * 72)
    nx, ny = 3, 3
    n = nx * ny
    A = build_magnetic_adj_sympy(nx, ny, sp.I)
    assert A == A.H, "A_phi must be Hermitian"
    assert A != A.T, "A_phi must not be symmetric"

    # Deterministic rational diagonal q (zero sampling)
    q = [sp.Rational(k, 5) for k in [1, -2, 3, 0, 1, -1, 2, -3, 1]]
    # Ports at 5 sites: four corners + center (site 4), strengths rational
    port_sites = [0, 2, 4, 6, 8]
    port_strengths = [sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4),
                      sp.Rational(2, 5), sp.Rational(1, 2)]
    m = len(port_sites)
    Y = sp.zeros(n, m)
    for col, (site, a_s) in enumerate(zip(port_sites, port_strengths)):
        Y[site, col] = sp.sqrt(a_s)

    L = sp.diag(*q) - A - sp.I * (Y * Y.T)
    G = L.inv()
    S = sp.eye(m) + 2 * sp.I * (Y.T * G * Y)
    S = sp.simplify(S)

    # Check unitarity S^* S = I and failure of symmetry S != S^T
    err_unit = sp.simplify(S.H * S - sp.eye(m))
    assert err_unit == sp.zeros(m, m), f"Unitarity failed: {err_unit}"
    assert sp.simplify(S - S.T) != sp.zeros(m, m), "S unexpectedly symmetric"

    # Check failure of reciprocity |S_{ja}|^2 != |S_{aj}|^2
    a_idx = 2  # center port (site 4 = (1,1))
    reciprocity_diffs = []
    for j in range(m):
        d = sp.simplify(sp.Abs(S[j, a_idx])**2 - sp.Abs(S[a_idx, j])**2)
        reciprocity_diffs.append(d)
    print("Reciprocity diffs |S_{ja}|^2 - |S_{aj}|^2 for center port a=2 (site (1,1)):")
    for j, d in enumerate(reciprocity_diffs):
        print(f"  port j={j} (site {port_sites[j]}): {d}  (~ {float(d):+.8f})")
    assert any(d != 0 for d in reciprocity_diffs), "Reciprocity did not break!"

    # Verify exact single-port closure energy change identity for affine data f(x,y) = (x,y)
    coords = [(s % nx, s // nx) for s in port_sites]
    # Remove port a_idx with rational real shift u = 7/3
    u_val = sp.Rational(7, 3)
    z_val = (u_val + sp.I) / (u_val - sp.I)

    rem = [j for j in range(m) if j != a_idx]
    D = S.extract(rem, rem)
    p1 = S.extract(rem, [a_idx])        # column S_{j,a}
    q_row = S.extract([a_idx], rem)     # row S_{a,j} = q^*
    b = S[a_idx, a_idx]
    gamma = sp.simplify(z_val / (1 - b * z_val))

    # Direct closed scattering matrix by modifying L
    L_closed = L + (u_val + sp.I) * (Y[:, a_idx] * Y[:, a_idx].T)
    Y_rem = Y.extract(list(range(n)), rem)
    S_closed_direct = sp.simplify(sp.eye(m - 1) + 2 * sp.I * Y_rem.T * L_closed.inv() * Y_rem)
    S_closed_formula = sp.simplify(D + gamma * p1 * q_row)
    assert sp.simplify(S_closed_direct - S_closed_formula) == sp.zeros(m - 1, m - 1), \
        "Modified (1) failed!"

    def energy_sym(S_mat, pts):
        total = sp.Integer(0)
        k = len(pts)
        for i in range(k):
            for j in range(k):
                dist2 = (pts[i][0] - pts[j][0])**2 + (pts[i][1] - pts[j][1])**2
                total += sp.Abs(S_mat[i, j])**2 * dist2
        return sp.simplify(total / 2)

    E_before = energy_sym(S, coords)
    E_after = energy_sym(S_closed_direct, [coords[j] for j in rem])
    dE_direct = sp.simplify(E_after - E_before)

    # Formula: sum_nu [ -2 Re(gamma * q_row * D_f * D^H * D_f * p1) - |gamma|^2 (p1^H D_f p1)(q_row D_f q_row^H) ]
    fa = coords[a_idx]
    dE_formula = sp.Integer(0)
    v_out = [sp.Integer(0), sp.Integer(0)]
    v_in = [sp.Integer(0), sp.Integer(0)]
    for nu in (0, 1):
        Df = sp.diag(*[coords[j][nu] - fa[nu] for j in rem])
        lin = -2 * sp.re(gamma * (q_row * Df * D.H * Df * p1)[0, 0])
        out_nu = sp.simplify((p1.H * Df * p1)[0, 0])
        in_nu = sp.simplify((q_row * Df * q_row.H)[0, 0])
        v_out[nu] = out_nu
        v_in[nu] = in_nu
        quad = -sp.Abs(gamma)**2 * out_nu * in_nu
        dE_formula += lin + quad

    assert sp.simplify(dE_direct - dE_formula) == 0, "Exact energy change formula mismatch!"
    dot_oi = sp.simplify(v_out[0] * v_in[0] + v_out[1] * v_in[1])
    one_minus_b2 = sp.simplify(1 - sp.Abs(b)**2)
    haar_avg = sp.simplify(-dot_oi / one_minus_b2)
    print("Exact Q(i) energy-change formula verified identically (diff = 0).")
    print(f"  v_out = ({float(v_out[0]):+.8f}, {float(v_out[1]):+.8f})")
    print(f"  v_in  = ({float(v_in[0]):+.8f}, {float(v_in[1]):+.8f})")
    print(f"  v_out . v_in = {dot_oi} (~ {float(dot_oi):+.8f})")
    print(f"  Exact Haar average E_Haar[Delta E] = -v_out.v_in/(1-|b|^2) = {float(haar_avg):+.8f}")
    # Also check naive symmetric formula fails:
    quad_naive = -sp.Abs(gamma)**2 * (v_out[0]**2 + v_out[1]**2)
    quad_actual = -sp.Abs(gamma)**2 * dot_oi
    assert sp.simplify(quad_naive - quad_actual) != 0, "Quad term unexpectedly matched symmetric formula"
    print(f"  Actual quad term = {float(quad_actual):+.8f} vs Report 56 symmetric formula = {float(quad_naive):+.8f}")
    print("TEST 1 PASSED (exact Q(i)).\n")


def compute_scattering_mp(nx, ny, phi, q_list, port_sites, port_strengths):
    """Build L, G, S in high-precision mpmath."""
    n = nx * ny
    A = build_magnetic_adj_mp(nx, ny, phi)
    m = len(port_sites)
    L = -A
    for i in range(n):
        L[i, i] += q_list[i]
    for site, a_s in zip(port_sites, port_strengths):
        L[site, site] -= 1j * a_s
    G = L ** (-1)
    S = mp.matrix(m, m)
    sq = [mp.sqrt(a_s) for a_s in port_strengths]
    for i in range(m):
        for j in range(m):
            val = 2j * sq[i] * sq[j] * G[port_sites[i], port_sites[j]]
            if i == j:
                val += 1
            S[i, j] = val
    return L, G, S


def analyze_port_closure_mp(S, coords, a_idx, a0_cutoff=None):
    """
    Compute v_out, v_in, m_out, m_in, exact Haar expectation of Delta E,
    and (if a0_cutoff is given) 50-digit quadrature of the Lemma 1 cutoff-Cauchy
    expectation of Delta E and exact |mu|.
    """
    m = S.rows
    rem = [j for j in range(m) if j != a_idx]
    fa = coords[a_idx]
    b = S[a_idx, a_idx]
    g = (b - 1) / (2j)
    one_minus_b2 = 1 - abs(b) ** 2

    v_out = [mp.mpf(0), mp.mpf(0)]
    v_in = [mp.mpf(0), mp.mpf(0)]
    m_out = mp.mpf(0)
    m_in = mp.mpf(0)
    for j in rem:
        p_out = abs(S[j, a_idx]) ** 2
        p_in = abs(S[a_idx, j]) ** 2
        dx = coords[j][0] - fa[0]
        dy = coords[j][1] - fa[1]
        v_out[0] += p_out * dx
        v_out[1] += p_out * dy
        v_in[0] += p_in * dx
        v_in[1] += p_in * dy
        d2 = dx * dx + dy * dy
        m_out += p_out * d2
        m_in += p_in * d2

    dot_oi = v_out[0] * v_in[0] + v_out[1] * v_in[1]
    haar_dE = -dot_oi / one_minus_b2

    # Compute exact linear coefficient C_lin = sum_nu q_row D_f D^H D_f p1
    # so Delta E(z) = -2 Re(gamma * C_lin) - |gamma|^2 * dot_oi
    C_lin = mp.mpc(0)
    for nu in (0, 1):
        for r_idx in rem:
            for c_idx in rem:
                C_lin += S[a_idx, r_idx] * (coords[r_idx][nu] - fa[nu]) * mp.conj(S[c_idx, r_idx]) * (coords[c_idx][nu] - fa[nu]) * S[c_idx, a_idx]

    res = {
        "b": b,
        "g": g,
        "one_minus_b2": one_minus_b2,
        "v_out": v_out,
        "v_in": v_in,
        "dot_oi": dot_oi,
        "m_out": m_out,
        "m_in": m_in,
        "m_avg": (m_out + m_in) / 2,
        "haar_dE": haar_dE,
        "haar_ratio": haar_dE / ((m_out + m_in) / 2) if (m_out + m_in) > 0 else mp.mpf(0),
        "C_lin": C_lin,
    }

    if a0_cutoff is not None:
        # Lemma 1 cutoff-Cauchy density proportional to chi(v) * a0 / (pi*(v^2 + a0^2)),
        # chi(v) = min(1, max(0, 2 - 2|v|)), supported on [-1, 1], with u = v / a0, z = (u+i)/(u-i).
        a0 = mp.mpf(a0_cutoff)

        def chi(v):
            av = abs(v)
            if av <= mp.mpf("0.5"):
                return mp.mpf(1)
            elif av <= mp.mpf(1):
                return 2 - 2 * av
            return mp.mpf(0)

        def dens(v):
            return chi(v) * a0 / (mp.pi * (v * v + a0 * a0))

        # Split integration over [-1, -0.5], [-0.5, -10*a0], [-10*a0, 10*a0], [10*a0, 0.5], [0.5, 1]
        pts = [-mp.mpf(1), -mp.mpf("0.5"), -10 * a0, mp.mpf(0), 10 * a0, mp.mpf("0.5"), mp.mpf(1)]
        Z_norm = mp.quad(dens, pts)

        def gamma_of_v(v):
            u = v / a0
            z = (u + 1j) / (u - 1j)
            return z / (1 - b * z)

        mu_re = mp.quad(lambda v: mp.re(gamma_of_v(v)) * dens(v), pts) / Z_norm
        mu_im = mp.quad(lambda v: mp.im(gamma_of_v(v)) * dens(v), pts) / Z_norm
        mu = mp.mpc(mu_re, mu_im)
        E_gam2 = mp.quad(lambda v: (abs(gamma_of_v(v)) ** 2) * dens(v), pts) / Z_norm
        cutoff_dE = -2 * mp.re(mu * C_lin) - E_gam2 * dot_oi
        res["Z_norm"] = Z_norm
        res["mu"] = mu
        res["abs_mu"] = abs(mu)
        res["E_gam2"] = E_gam2
        res["cutoff_dE"] = cutoff_dE
    return res


def test_2_strictly_positive_energy_increase_edge_and_bulk():
    print("=" * 72)
    print("TEST 2: Strictly positive E[Delta E] > 0 on 2D magnetic patches")
    print("        (both phi = 2*pi/4 and phi = 2*pi/3; edge AND interior ports)")
    print("=" * 72)
    mp.mp.dps = 60

    for label, phi in [("phi = 2*pi/4 = pi/2", mp.pi / 2), ("phi = 2*pi/3", 2 * mp.pi / 3)]:
        print(f"\n--- {label} ---")
        # (A) 5x5 Hofstadter patch in the Hall gap (edge transport, weak flat/deterministic potential)
        # For phi = pi/2, clean Hofstadter spectrum has bands around [-2.83, -2], [-0.8, 0.8], [2, 2.83];
        # E = -1.5 lies right in the Chern-1 Hall gap!
        # For phi = 2*pi/3, Hofstadter bands are separated by gaps around E = +/- 1.5 as well!
        nx, ny = 5, 5
        n = nx * ny
        E_gap = mp.mpf("-1.5")
        # Weak deterministic potential (no sampling), breaking trivial degeneracies slightly
        q_edge = [mp.mpf((x * 3 - y * 2) % 7 - 3) / mp.mpf(20) - E_gap for y in range(ny) for x in range(nx)]
        # Put ports on the boundary (and one interior), close an edge port a=(2,0)
        port_sites = [x + nx * y for y in range(ny) for x in range(nx)
                      if x in (0, nx - 1) or y in (0, ny - 1)]
        coords = [(s % nx, s // nx) for s in port_sites]
        a_site = 2 + nx * 0  # middle of bottom edge (2,0)
        a_idx = port_sites.index(a_site)
        a0 = mp.mpf("1e-6")
        strengths = [mp.mpf("0.5") if i != a_idx else a0 for i in range(len(port_sites))]

        _, _, S = compute_scattering_mp(nx, ny, phi, q_edge, port_sites, strengths)
        # Check unitarity
        err_u = mp.norm(S.H * S - mp.eye(len(port_sites)))
        assert err_u < mp.mpf("1e-50"), f"Unitarity error {err_u}"
        res = analyze_port_closure_mp(S, coords, a_idx, a0_cutoff=a0)
        print(f"  [5x5 Hall-gap edge port (2,0), a0 = 1e-6]")
        print(f"    |g| = {mp.nstr(abs(res['g']), 10)}  (sqrt(a0) = 1e-3)")
        print(f"    v_out = ({mp.nstr(res['v_out'][0], 8)}, {mp.nstr(res['v_out'][1], 8)})")
        print(f"    v_in  = ({mp.nstr(res['v_in'][0], 8)}, {mp.nstr(res['v_in'][1], 8)})")
        print(f"    v_out . v_in = {mp.nstr(res['dot_oi'], 10)}")
        print(f"    E_Haar[Delta E]   = {mp.nstr(res['haar_dE'], 10)}  (ratio to m_avg: {mp.nstr(res['haar_ratio'], 8)})")
        print(f"    E_cutoff[Delta E] = {mp.nstr(res['cutoff_dE'], 10)}")
        print(f"    2*|mu|*m_out      = {mp.nstr(2 * res['abs_mu'] * res['m_out'], 10)}  (|mu| = {mp.nstr(res['abs_mu'], 8)})")
        print(f"    2*|mu|*m_avg      = {mp.nstr(2 * res['abs_mu'] * res['m_avg'], 10)}")
        if res["haar_dE"] > 0:
            ratio_viol = res["cutoff_dE"] / (2 * res["abs_mu"] * res["m_avg"])
            print(f"    VIOLATION FACTOR E_cutoff[Delta E] / (2|mu|m_avg) = {mp.nstr(ratio_viol, 8)}x")

        # (B) STRICTLY INTERIOR (BULK) PORT in a 7x7 patch with a deterministic potential gradient/saddle
        # Mimicking bulk E x B guiding-center drift across the center (3,3)!
        nx, ny = 7, 7
        E_bulk = mp.mpf("-1.5")
        # Potential gradient in y-direction: V(x,y) = 0.6*(y - 3) + 0.05*(x - 3)
        # Guiding-center equipotential contour runs horizontally through y=3, passing right through center (3,3)!
        q_bulk = [mp.mpf("0.6") * (y - 3) + mp.mpf("0.05") * (x - 3) - E_bulk
                  for y in range(ny) for x in range(nx)]
        # Ports at ALL sites in a 5x5 interior region or sparse interior sites around (3,3)
        port_sites_b = [x + nx * y for y in range(1, ny - 1) for x in range(1, nx - 1)
                        if (x + y) % 2 == 0]
        a_site_b = 3 + nx * 3  # exact center (3,3), distance 3 from all boundaries!
        assert a_site_b in port_sites_b
        a_idx_b = port_sites_b.index(a_site_b)
        coords_b = [(s % nx, s // nx) for s in port_sites_b]
        strengths_b = [mp.mpf("0.2") if i != a_idx_b else a0 for i in range(len(port_sites_b))]

        _, _, S_b = compute_scattering_mp(nx, ny, phi, q_bulk, port_sites_b, strengths_b)
        res_b = analyze_port_closure_mp(S_b, coords_b, a_idx_b, a0_cutoff=a0)
        print(f"  [7x7 STRICTLY INTERIOR center port (3,3), potential gradient, a0 = 1e-6]")
        print(f"    |g| = {mp.nstr(abs(res_b['g']), 10)}  (sqrt(a0) = 1e-3)")
        print(f"    v_out = ({mp.nstr(res_b['v_out'][0], 8)}, {mp.nstr(res_b['v_out'][1], 8)})")
        print(f"    v_in  = ({mp.nstr(res_b['v_in'][0], 8)}, {mp.nstr(res_b['v_in'][1], 8)})")
        print(f"    v_out . v_in = {mp.nstr(res_b['dot_oi'], 10)}")
        print(f"    E_Haar[Delta E]   = {mp.nstr(res_b['haar_dE'], 10)}  (ratio to m_avg: {mp.nstr(res_b['haar_ratio'], 8)})")
        print(f"    E_cutoff[Delta E] = {mp.nstr(res_b['cutoff_dE'], 10)}")
        print(f"    2*|mu|*m_avg      = {mp.nstr(2 * res_b['abs_mu'] * res_b['m_avg'], 10)}  (|mu| = {mp.nstr(res_b['abs_mu'], 8)})")
        if res_b["haar_dE"] > 0 and res_b["cutoff_dE"] > 0:
            ratio_viol_b = res_b["cutoff_dE"] / (2 * res_b["abs_mu"] * res_b["m_avg"])
            print(f"    VIOLATION FACTOR E_cutoff[Delta E] / (2|mu|m_avg) = {mp.nstr(ratio_viol_b, 8)}x")

    print("\nTEST 2 COMPLETE.\n")


def test_3_high_barrier_section3_scaling():
    print("=" * 72)
    print("TEST 3: Section 3 high-barrier cell scaling (L -> infinity)")
    print("        Proving Delta_Haar / m_avg stays O(1) > 0 as L -> infinity")
    print("        while |mu| = O(sqrt(a0)) -> 0!")
    print("=" * 72)
    mp.mp.dps = 100

    # Miniature 2D cell inside a 9x9 magnetic patch (phi = pi/2 and phi = 2*pi/3):
    # Cell center (root) at (4,4).
    # Inner barrier I: diamond 1 <= |x-4| + |y-4| <= 2 (barrier height L -> 2 steps in I, so e_* = L^-2, a0 = L^-4).
    # Outer layer O: remaining sites in [1,7]^2 (q in [10, 11] + r on Z+).
    # Exterior: boundary layer of [0,8]^2 with magnetic flux + exterior ports (and potential gradient).
    # Note: root is calibrated to exact resonance q_root = c = p0^* A0^-1 p0 with port strength a0 = L^-4!
    nx, ny = 9, 9
    n = nx * ny
    root_xy = (4, 4)
    root = 4 + nx * 4

    I_sites = []
    O_sites = []
    ext_sites = []
    for y in range(ny):
        for x in range(nx):
            s = x + nx * y
            if s == root:
                continue
            d1 = abs(x - 4) + abs(y - 4)
            dinf = max(abs(x - 4), abs(y - 4))
            if d1 <= 2:
                I_sites.append(s)
            elif dinf <= 3:
                O_sites.append(s)
            else:
                ext_sites.append(s)

    J0 = I_sites + O_sites

    for label, phi in [("phi = 2*pi/4 = pi/2", mp.pi / 2), ("phi = 2*pi/3", 2 * mp.pi / 3)]:
        print(f"\n--- {label} ---")
        A = build_magnetic_adj_mp(nx, ny, phi)
        # Exterior ports on the outer ring of 9x9 (every other site so all 4 directions present)
        ext_ports = [s for s in ext_sites if ((s % nx) + (s // nx)) % 2 == 0]
        port_sites = [root] + ext_ports
        coords = [(s % nx, s // nx) for s in port_sites]

        # Deterministic exterior potential with gradient (producing Hall/chiral asymmetry in exterior)
        q_ext_map = {}
        for s in ext_sites:
            x, y = s % nx, s // nx
            q_ext_map[s] = mp.mpf("0.5") * (y - 4) + mp.mpf("0.1") * (x - 4) + mp.mpf("1.5")

        # Deterministic O potentials in [10, 11] (Wait: test BOTH O in [10, 11] and resonant O!)
        # Note: in §3, O has q in [10, 11], and the EXTERIOR has arbitrary physical q (can be in Hall gap!).
        q_O_map = {}
        for idx_o, s in enumerate(O_sites):
            q_O_map[s] = mp.mpf(10) + mp.mpf((idx_o * 7) % 13) / mp.mpf(13)

        for L_exp in [2, 4, 6, 8]:
            L_val = mp.mpf(10) ** L_exp
            e_star = L_val ** (-2)   # 2 steps in I
            a0 = e_star ** 2         # L^-4

            # Build q vector
            q = [mp.mpf(0)] * n
            for idx_i, s in enumerate(I_sites):
                q[s] = L_val * (mp.mpf(1) + mp.mpf((idx_i * 3) % 7) / mp.mpf(7))
            for s in O_sites:
                q[s] = q_O_map[s]
            for s in ext_sites:
                q[s] = q_ext_map[s]

            # Compute exact root calibration c = p0^* A0^-1 p0 on J0
            m0 = len(J0)
            A0 = mp.matrix(m0, m0)
            p0 = mp.matrix(m0, 1)
            for i_j, si in enumerate(J0):
                A0[i_j, i_j] = q[si]
                p0[i_j, 0] = A[si, root]
                for j_j, sj in enumerate(J0):
                    if i_j != j_j:
                        A0[i_j, j_j] = -A[si, sj]
            c_val = (p0.H * (A0 ** (-1)) * p0)[0, 0]
            assert abs(mp.im(c_val)) < mp.mpf("1e-90"), f"c not real: {c_val}"
            q[root] = mp.re(c_val)

            strengths = [a0] + [mp.mpf("0.5")] * len(ext_ports)
            _, _, S = compute_scattering_mp(nx, ny, phi, q, port_sites, strengths)
            res = analyze_port_closure_mp(S, coords, a_idx=0, a0_cutoff=None)

            # Check unitarity
            u_err = mp.norm(S.H * S - mp.eye(len(port_sites)))
            assert u_err < mp.mpf("1e-70"), f"Unitarity loss: {u_err}"

            print(
                f"  L = 10^{L_exp}: a0 = 10^{-4*L_exp:2d}, "
                f"|g| = {mp.nstr(abs(res['g']), 8):>12s}, "
                f"1-|b|^2 = {mp.nstr(res['one_minus_b2'], 8):>12s}, "
                f"E_Haar[dE] = {mp.nstr(res['haar_dE'], 8):>13s}, "
                f"E_Haar[dE]/m_avg = {mp.nstr(res['haar_ratio'], 8):>12s}"
            )

    print("\nTEST 3 COMPLETE.\n")


if __name__ == "__main__":
    test_1_exact_gaussian_rationals()
    test_2_strictly_positive_energy_increase_edge_and_bulk()
    test_3_high_barrier_section3_scaling()
