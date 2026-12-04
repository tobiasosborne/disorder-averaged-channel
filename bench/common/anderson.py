"""
Shared, deliberately simple reference implementation for the 2D Anderson escape benchmark.
See bench/SPEC.md for the problem definition.  Clarity over speed: use this for cross-checks.

Model:  H = -sum_{<x,y>} (|x><y| + h.c.) + sum_x v_x |x><x|   on Z^2,  v_x iid.
Box:    Lambda_R = {x in Z^2 : |x|_inf <= R}.
P_esc(t) = 1 - E sum_{x in Lambda_R} <x| e^{-itH} rho0 e^{itH} |x>.

Key trick (exact locality of polynomials):  e^{-itH} psi = sum_k c_k(t) T_k(H/a) psi,
c_k(t) = (2 - delta_k0) (-i)^k J_k(a t),  a >= ||H||.   T_k(H/a) psi0 restricted to the box is
*exactly* its infinite-volume value on a Dirichlet domain of half-width Ldom as long as
k <= 2 (Ldom - R) + 1, because a k-hop path that leaves the domain and returns to the box needs
at least 2 (Ldom + 1 - R) hops.  So there is NO finite-volume error, only the Chebyshev tail
(rigorously bounded: ||tail|| <= 2 sum_{k>K} |J_k(a t)|, and |J_k(z)| <= (z/2)^k / k!).
"""
from __future__ import annotations
import numpy as np
from scipy.special import jv, gammaln

__all__ = [
    "sample_potential", "initial_state", "apply_H", "cheb_box_moments", "cheb_order",
    "cheb_tail_bound", "pin_from_moments", "escape_samples", "hoeffding_halfwidth",
    "empirical_bernstein_halfwidth", "pinf_ed_samples", "spectral_radius_bound",
]


def spectral_radius_bound(W: float, dist: str = "uniform") -> float:
    if dist != "uniform":
        raise ValueError("a-priori norm bound only for bounded (uniform) disorder")
    return 4.0 + W / 2.0


def sample_potential(shape, W, rng, dist="uniform"):
    """uniform: U[-W/2, W/2] (variance W^2/12).  gaussian: N(0, W^2/12).  cauchy: half-width W/2.
    bernoulli: +-W/(2 sqrt 3) (variance W^2/12)."""
    if dist == "uniform":
        return rng.uniform(-W / 2, W / 2, size=shape)
    if dist == "gaussian":
        return rng.normal(0.0, W / np.sqrt(12.0), size=shape)
    if dist == "cauchy":
        return (W / 2) * rng.standard_cauchy(size=shape)
    if dist == "bernoulli":
        return (W / (2 * np.sqrt(3.0))) * rng.choice([-1.0, 1.0], size=shape)
    raise ValueError(dist)


def initial_state(R: int, init: str, rng=None):
    """Return psi0 on the box, shape (2R+1, 2R+1), real, normalised.
    A: delta at the centre.  C: Dirichlet ground state of the free box (product of cosines).
    B: maximally mixed state on the box, represented by a random-sign vector (unbiased
       stochastic-trace estimator: E_signs sum_x |psi_t(x)|^2 = (1/|box|) sum_{x,y in box} |U_xy|^2)."""
    n = 2 * R + 1
    if init == "A":
        psi = np.zeros((n, n)); psi[R, R] = 1.0
        return psi
    if init == "C":
        j = np.arange(-R, R + 1)
        c = np.cos(np.pi * j / (2 * R + 2))
        psi = np.outer(c, c)
        return psi / np.linalg.norm(psi)
    if init == "B":
        assert rng is not None
        return rng.choice([-1.0, 1.0], size=(n, n)) / n
    raise ValueError(init)


def apply_H(psi, v, out=None):
    """(H psi) with Dirichlet boundary on a square array; hopping -1."""
    if out is None:
        out = np.empty_like(psi)
    np.multiply(v, psi, out=out)
    out[1:, :] -= psi[:-1, :]
    out[:-1, :] -= psi[1:, :]
    out[:, 1:] -= psi[:, :-1]
    out[:, :-1] -= psi[:, 1:]
    return out


def cheb_tail_bound(z: float, K: int) -> float:
    """Rigorous bound on 2 * sum_{k>K} |J_k(z)| using |J_k(z)| <= (z/2)^k / k!  (valid all k>=0, z>=0).
    For K+1 > z/2 the terms decay at least geometrically with ratio q=(z/2)/(K+2)."""
    if z == 0:
        return 0.0
    k0 = K + 1
    q = (z / 2.0) / (k0 + 1.0)
    if q >= 1.0:
        return np.inf
    log_first = k0 * np.log(z / 2.0) - gammaln(k0 + 1.0)
    return float(2.0 * np.exp(log_first) / (1.0 - q))


def cheb_order(z: float, eps: float = 1e-12) -> int:
    """Smallest K (searched upward) with cheb_tail_bound(z, K) <= eps."""
    K = int(np.ceil(np.e * z / 2.0)) + 1  # (z/2)^k/k! starts decaying fast past k ~ e z / 2
    while cheb_tail_bound(z, K) > eps:
        K += 1 + K // 50
    return K


def cheb_box_moments(v, psi0_box, R, K, a):
    """M[k] = (T_k(H/a) psi0) restricted to the box, k = 0..K.  v: potential on the (2Ldom+1)^2 domain.
    Exact infinite-volume values provided K <= 2 (Ldom - R) + 1."""
    n = v.shape[0]
    Ldom = (n - 1) // 2
    assert K <= 2 * (Ldom - R) + 1, "domain too small for exact box moments"
    sl = slice(Ldom - R, Ldom + R + 1)
    t0 = np.zeros((n, n)); t0[sl, sl] = psi0_box
    M = np.empty((K + 1, 2 * R + 1, 2 * R + 1))
    M[0] = t0[sl, sl]
    t1 = apply_H(t0, v) / a
    if K >= 1:
        M[1] = t1[sl, sl]
    tmp = np.empty_like(t0)
    for k in range(2, K + 1):
        apply_H(t1, v, out=tmp)
        tmp *= 2.0 / a
        tmp -= t0
        t0, t1, tmp = t1, tmp, t0
        M[k] = t1[sl, sl]
    return M


def pin_from_moments(M, times, a):
    """P_in(t) = sum_{x in box} |sum_k c_k(t) M[k,x]|^2 for each t (uses however many moments M has)."""
    K = M.shape[0] - 1
    k = np.arange(K + 1)
    phase = (-1j) ** (k % 4)
    out = np.empty(len(times))
    Mf = M.reshape(K + 1, -1)
    for i, t in enumerate(times):
        c = 2.0 * jv(k, a * t) * phase
        c[0] *= 0.5
        psi = c @ Mf
        out[i] = np.sum(np.abs(psi) ** 2)
    return out


def escape_samples(W, R, init, times, nsamp, seed=0, dist="uniform", eps=1e-10, a=None):
    """Per-sample values of P_esc(t) = 1 - P_in(t), shape (nsamp, len(times)).
    Exact in infinite volume up to the Chebyshev tail eps (rigorous for dist='uniform')."""
    rng = np.random.default_rng(seed)
    times = np.asarray(times, float)
    if a is None:
        a = spectral_radius_bound(W, dist)
    K = cheb_order(a * times.max(), eps)
    Ldom = int(np.ceil((K - 1) / 2)) + R + 1
    n = 2 * Ldom + 1
    out = np.empty((nsamp, len(times)))
    for s in range(nsamp):
        v = sample_potential((n, n), W, rng, dist)
        psi0 = initial_state(R, init, rng)
        M = cheb_box_moments(v, psi0, R, K, a)
        out[s] = 1.0 - pin_from_moments(M, times, a)
    return out


def hoeffding_halfwidth(n: int, delta: float = 1e-2) -> float:
    """Two-sided Hoeffding half-width for the mean of n iid samples in [0,1], confidence 1-delta."""
    return float(np.sqrt(np.log(2.0 / delta) / (2.0 * n)))


def empirical_bernstein_halfwidth(x, delta: float = 1e-2) -> float:
    """Maurer-Pontil (2009) empirical Bernstein, two-sided, samples in [0,1]:
    |mean - E| <= sqrt(2 Var_n ln(4/delta) / n) + 7 ln(4/delta) / (3 (n-1))."""
    x = np.asarray(x, float); n = len(x)
    var = x.var(ddof=1)
    lg = np.log(4.0 / delta)
    return float(np.sqrt(2.0 * var * lg / n) + 7.0 * lg / (3.0 * (n - 1)))


def pinf_ed_samples(W, R, init, Ldom, nsamp, seed=0, dist="uniform"):
    """Infinite-time escape probability on a FINITE Dirichlet domain via exact diagonalisation:
    P_in(inf) = sum_E |<psi_E|psi0>|^2 sum_{x in box} |psi_E(x)|^2  (non-degenerate spectrum).
    Finite-size effects are NOT controlled here (need Ldom >> localisation length)."""
    rng = np.random.default_rng(seed)
    n = 2 * Ldom + 1
    idx = np.arange(n * n).reshape(n, n)
    sl = slice(Ldom - R, Ldom + R + 1)
    box = idx[sl, sl].ravel()
    out = np.empty(nsamp)
    for s in range(nsamp):
        v = sample_potential((n, n), W, rng, dist)
        H = np.diag(v.ravel())
        for a_, b_ in ((idx[1:, :], idx[:-1, :]), (idx[:, 1:], idx[:, :-1])):
            H[a_.ravel(), b_.ravel()] = -1.0
            H[b_.ravel(), a_.ravel()] = -1.0
        _, U = np.linalg.eigh(H)
        psi0 = initial_state(R, init, rng).ravel()
        ov = (U[box, :].T @ psi0) ** 2            # |<psi_E|psi0>|^2
        wbox = np.sum(U[box, :] ** 2, axis=0)     # sum_{x in box} |psi_E(x)|^2
        out[s] = 1.0 - float(ov @ wbox)
    return out


if __name__ == "__main__":
    # self-test: W=0 return probability must equal J_0(2t)^4
    from scipy.special import j0
    ts = np.array([0.5, 1.0, 3.0])
    p = escape_samples(0.0, 0, "A", ts, 1, a=4.0)[0]
    print("W=0 check:", np.max(np.abs((1 - p) - j0(2 * ts) ** 4)))
    p = escape_samples(4.0, 3, "A", ts, 20, seed=1)
    print("W=4,R=3:", p.mean(0), "+-", p.std(0, ddof=1) / np.sqrt(len(p)))
