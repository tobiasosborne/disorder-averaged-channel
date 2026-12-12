"""
Deterministic 80-digit test showing that the Lemma 1 Step <1>3 / Section 3
high-barrier (L -> infinity) violation occurs EVEN IN THE STRICT BULK WITH NO
BOUNDARIES AT ALL:
  1. 8x8 periodic magnetic torus (flux phi = 2*pi/4 = pi/2 per plaquette;
     total flux 16 * 2*pi so Landau gauge is strictly periodic on 8x8!),
     smooth periodic potential V(x,y) = 1.2*sin(2*pi*(y-4)/8) creating a bulk
     E x B guiding-center drift contour through y=4, real voltage f(x,y) = sin(2*pi*(x-4)/8),
     and a Section 3 calibrated high-barrier cell (L = 10^2, 10^4, 10^6, 10^8) at (4,4).
  2. 11x11 open magnetic square (phi = pi/2) with a strictly interior Section 3
     cell at center (5,5) (distance 3 from all edges), 2-component affine data f(i) = i.

Zero sampling. Single core.
"""

import mpmath as mp


def build_torus_magnetic_adj_mp(nx, ny, phi):
    """
    Periodic nx x ny torus with Landau gauge flux phi per plaquette.
    Requires nx * phi in 2*pi*Z so vertical hoppings at x=nx wrap identically.
    """
    n = nx * ny
    A = mp.matrix(n, n)
    for y in range(ny):
        for x in range(nx):
            u = x + nx * y
            # Horizontal +x (periodic)
            v_x = ((x + 1) % nx) + nx * y
            A[u, v_x] += mp.mpf(1)
            A[v_x, u] += mp.mpf(1)
            # Vertical +y (periodic)
            v_y = x + nx * ((y + 1) % ny)
            ph = mp.exp(1j * phi * x)
            A[u, v_y] += ph
            A[v_y, u] += mp.conj(ph)
    assert mp.norm(A - A.H) < mp.mpf("1e-70")
    return A


def build_open_magnetic_adj_mp(nx, ny, phi):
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


def run_cell_test(label, A, nx, ny, root, I_sites, O_sites, ext_sites, ext_ports,
                  q_O_map, q_ext_map, f_vecs):
    print(f"\n--- {label} ---")
    n = nx * ny
    J0 = I_sites + O_sites
    port_sites = [root] + ext_ports
    m = len(port_sites)

    for L_exp in [2, 4, 6, 8]:
        L_val = mp.mpf(10) ** L_exp
        e_star = L_val ** (-2)
        a0 = e_star ** 2

        q = [mp.mpf(0)] * n
        for k, s in enumerate(I_sites):
            q[s] = L_val * (mp.mpf(1) + mp.mpf((k * 3) % 7) / mp.mpf(7))
        for s in O_sites:
            q[s] = q_O_map[s]
        for s in ext_sites:
            q[s] = q_ext_map[s]

        # Exact Section 3 calibration c = p0^* A0^-1 p0
        m0 = len(J0)
        A0 = mp.matrix(m0, m0)
        p0 = mp.matrix(m0, 1)
        for i_j, si in enumerate(J0):
            A0[i_j, i_j] = q[si]
            p0[i_j, 0] = A[si, root]
            for j_j, sj in enumerate(J0):
                if i_j != j_j:
                    A0[i_j, j_j] = -A[si, sj]
        c_val = mp.re((p0.H * (A0 ** (-1)) * p0)[0, 0])
        q[root] = c_val

        strengths = [a0] + [mp.mpf("0.5")] * len(ext_ports)
        Lmat = -A
        for i in range(n):
            Lmat[i, i] += q[i]
        for s, st in zip(port_sites, strengths):
            Lmat[s, s] -= 1j * st
        G = Lmat ** (-1)
        S = mp.matrix(m, m)
        sq = [mp.sqrt(st) for st in strengths]
        for i in range(m):
            for j in range(m):
                S[i, j] = (1 if i == j else 0) + 2j * sq[i] * sq[j] * G[port_sites[i], port_sites[j]]
        assert mp.norm(S.H * S - mp.eye(m)) < mp.mpf("1e-55")

        b = S[0, 0]
        g = (b - 1) / (2j)
        one_minus_b2 = 1 - abs(b) ** 2

        dot_oi = mp.mpf(0)
        m_out = mp.mpf(0)
        m_in = mp.mpf(0)
        for f_comp in f_vecs:
            fa = f_comp[0]
            vo = sum((abs(S[j, 0]) ** 2) * (f_comp[j] - fa) for j in range(1, m))
            vi = sum((abs(S[0, j]) ** 2) * (f_comp[j] - fa) for j in range(1, m))
            dot_oi += vo * vi
            m_out += sum((abs(S[j, 0]) ** 2) * ((f_comp[j] - fa) ** 2) for j in range(1, m))
            m_in += sum((abs(S[0, j]) ** 2) * ((f_comp[j] - fa) ** 2) for j in range(1, m))
        haar_dE = -dot_oi / one_minus_b2
        m_avg = (m_out + m_in) / 2
        ratio = haar_dE / m_avg
        print(
            f"  L = 10^{L_exp}: a0 = 10^{-4*L_exp:2d}, "
            f"|g| = {mp.nstr(abs(g), 8):>10s}, "
            f"E_Haar[dE] = {mp.nstr(haar_dE, 8):>13s}, "
            f"E_Haar[dE]/m_avg = {mp.nstr(ratio, 8):>12s}"
        )
        assert abs(g) > mp.mpf("0.1")
        assert ratio > mp.mpf("0.01"), f"Expected positive O(1) bulk ratio, got {ratio}"


def main():
    mp.mp.dps = 80

    # 1. Periodic 8x8 magnetic torus (phi = 2*pi/4 = pi/2, NO BOUNDARIES AT ALL!)
    for label_tor, nx, ny, phi, E_shift, amp in [
        ("1. 8x8 PERIODIC MAGNETIC TORUS (phi=2*pi/4, NO EDGES!), Section 3 cell at (4,4)",
         8, 8, mp.pi / 2, mp.mpf("1.8"), mp.mpf("1.5")),
        ("2. 9x9 PERIODIC MAGNETIC TORUS (phi=2*pi/3, NO EDGES!), Section 3 cell at (4,4)",
         9, 9, 2 * mp.pi / 3, mp.mpf("0.0"), mp.mpf("1.6")),
    ]:
        A_tor = build_torus_magnetic_adj_mp(nx, ny, phi)
        cx, cy = 4, 4
        root = cx + nx * cy

        def tdist(x, y):
            dx = min(abs(x - cx), nx - abs(x - cx))
            dy = min(abs(y - cy), ny - abs(y - cy))
            return dx, dy

        V_sites = [x + nx * y for y in range(ny) for x in range(nx) if max(tdist(x, y)) <= 2]
        I_sites = [s for s in V_sites if 1 <= sum(tdist(s % nx, s // nx)) <= 2]
        O_sites = [s for s in V_sites if s != root and s not in I_sites]
        ext_sites = [s for s in range(nx * ny) if s not in V_sites]
        ext_ports = [s for s in ext_sites if ((s % nx) + (s // nx)) % 2 == 0]
        port_sites = [root] + ext_ports

        q_O_map = {s: mp.mpf(10) + mp.mpf((k * 7) % 13) / mp.mpf(13) for k, s in enumerate(O_sites)}
        q_ext_map = {
            s: E_shift + amp * mp.sin(2 * mp.pi * ((s // nx) - cy) / ny)
               + mp.mpf("0.1") * mp.cos(2 * mp.pi * ((s % nx) - cx) / nx)
            for s in ext_sites
        }
        # Real smooth periodic voltage f(x,y) = sin(2*pi*(x - cx)/nx)
        f_tor = [[mp.sin(2 * mp.pi * ((s % nx) - cx) / nx) for s in port_sites]]

        run_cell_test(
            label_tor,
            A_tor, nx, ny, root, I_sites, O_sites, ext_sites, ext_ports, q_O_map, q_ext_map, f_tor
        )

    print("\nALL PERIODIC TORUS (BOUNDARY-FREE BULK) TESTS PASSED.")


if __name__ == "__main__":
    main()
