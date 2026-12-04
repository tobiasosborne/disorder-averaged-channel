# M17_moment_bounds — classical moment-problem / positivity bounds on the averaged dynamics

Idea. For R = 0, P_ret(t) = 1 - P_esc(t) = E|<0|e^{-itH}|0>|^2 = int cos(w t) dmu(w), where mu is a
POSITIVE symmetric probability measure (the disorder-averaged autocorrelation of the local spectral
measure, "gap measure") supported in [-(8+W), 8+W]. M04 computed its even moments EXACTLY through
order 22 (see `bench/methods/M04_time_series/REPORT.md`, `taylor.json`, `coefficients.py`). Given finitely
many exact moments + support + positivity, the set of possible values of int cos(w t) dmu at a fixed t
is an interval computable EXACTLY (Chebyshev–Markov–Stieltjes–Krein theory; Gordon, "Error bounds in
equilibrium statistical mechanics", J. Math. Phys. 9, 655 (1968); Platz & Gordon 1973; Wheeler–Gordon
"Bounds for averages using moment constraints"; Lasserre-type SDP duals). Sweep found no application
of this to disorder-averaged dynamics.

Tasks
1. Sharp moment bounds: for each grid W and t, compute inf/sup of int cos(wt) dmu over all positive
   measures with the given moments and support (LP on a fine grid with a rigorous dual certificate, or
   the SDP / principal-representation formulation). Report the certified interval for P_esc and the
   time t*(W, tol) where its width exceeds 1e-6, 1e-3, 1e-2. Compare with M04's Taylor-remainder
   windows: how much does positivity buy over the plain remainder bound?
2. Add every further exactly-known constraint and quantify what each buys:
   (a) mu is also positive-DEFINITE (its Fourier transform P_ret(s) >= 0 for all s, and P_ret(s) <= 1);
   (b) mu = E[nu_v * reflected(nu_v)] is an average of autocorrelations: an atom at w = 0 of weight
       P_ret(inf) = E sum_E |psi_E(0)|^4 > 0 — use rigorous lower bounds on that atom if available
       (M11 report), and state what a hypothetical exact value of the atom would buy;
   (c) Jensen: P_ret(t) >= |E<0|e^{-itH}|0>|^2 (averaged DOS; moments of the DOS are also exact);
   (d) smoothness/regularity of mu (Wegner estimate: the DOS is bounded by 1/W for the uniform
       distribution — does a density bound on mu follow, and does it tighten the bounds at long t?);
   (e) more moments: how does t* grow with the number of moments n (theory: roughly linearly?
       give the measured law and the cost of getting each extra moment from M04's cost model).
3. R > 0: P_in(t) = int int e^{it(E-E')} dM(E,E') with M(A,B) = E<0|P_H(A) Pi_box P_H(B)|0> a positive
   semidefinite bimeasure whose mixed moments E<0|H^j Pi_box H^k|0> are exactly computable (small j,k by
   exact averaging / enumeration; write your own code for low orders). Formulate the corresponding
   SDP bound and evaluate it at R = 3 as far as you can. Say honestly how far it gets.
4. Verdict: is this route capable, even in principle, of a non-trivial certificate at t >> 1? What is
   the obstruction (information-theoretic: n moments cannot resolve times beyond ~ n / bandwidth?).

Read first: M04, M11, M09 reports. Any bound labelled `rigorous` needs a dual certificate checked in
exact or interval arithmetic (python-flint / mpmath are installed), not just a solver's primal value.
