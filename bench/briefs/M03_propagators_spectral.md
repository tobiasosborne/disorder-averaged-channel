# M03_propagators_spectral — per-sample propagator zoo and the spectral (energy-domain) route

Every sampling method needs a per-realisation solver. Evaluate the standard ones for THIS observable,
focusing on what error bound each one gives (per sample, deterministic), and its cost vs t and eps.

Time-domain integrators (apply to the same fixed disorder samples so differences are pure solver error):
* Chebyshev expansion (baseline, in `common/anderson.py`; rigorous Bessel tail bound).
* Krylov / short-iterative Lanczos (Park–Light) with a-posteriori and a-priori error bounds
  (Hochbruck–Lubich; Saad). Are the a-posteriori estimates rigorous or indicators?
* Split-operator / Trotter–Suzuki (order 2, 4): hopping part exactly solvable by FFT or by
  checkerboard bond decomposition. Rigorous commutator-scaling Trotter error bounds (Childs et al. 2021)
  vs observed error for P_esc. Note the bond-Trotterised evolution is itself a quantum walk/circuit with
  a strict light cone.
* Crank–Nicolson / Cayley (unitary, implicit), RK4, truncated Taylor. Stability and error.

Spectral route:
* For R = 0, per sample, the return amplitude is the Fourier transform of the local spectral measure:
  <0|e^{-itH}|0> = int e^{-itE} dmu_0(E). Compute mu_0 via the kernel polynomial method (Jackson kernel)
  and via the recursion method (Haydock continued fraction with/without terminator), Fourier transform,
  square, average. What do the KPM kernel / broadening eta do to the time-domain signal (they multiply
  the amplitude by a known window: quantify the induced error bound in t)? For R > 0 you need
  off-diagonal spectral measures <x|delta(E-H)|0>.
* Energy-domain two-particle route: P(x,t) = FT over omega of E[G^R(x,0;E+omega/2) G^A(0,x;E-omega/2)]
  integrated over E. Implement at small scale with a recursive-Green's-function or direct sparse
  solver, and quantify the eta -> 0 / energy-grid / long-time trade-off: resolving time t needs energy
  resolution ~1/t. Which is cheaper for a given (t, eps): time-domain or energy-domain?

Deliver an error-vs-cost comparison (work = number of H applications or linear solves) at a few
representative cells, e.g. (W,R,t) in {(2,3,16), (8,3,64), (16,0,64)}, and a ranking with the kind of
per-sample error certificate each solver provides. Sampling error is NOT your concern (use ~50 fixed
samples); keep runs small.
