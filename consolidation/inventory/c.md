# Inventory c: REPORT6 ("The residence cone, virtual visits, and the time needed to see a resonance") and REVIEW6

Source files: theory/large_t/REPORT6.md (226 lines), theory/large_t/REVIEW6.md (88 lines). Line numbers below are file lines.
REVIEW6 structure: lines 1-32 verdict table; lines 34-88 referee report (§1 lines 38-54, §2 lines 56-68, §3 lines 70-78, §4 lines 80-88).
Throughout REPORT6, energies are dimensionless (units of sigma): H_1 = H/sigma = diag(v) - hA, v = V/sigma, h = J/sigma, rho(v)=e^{-v^2/2}/sqrt(2 pi), M = ||rho||_inf (so pi M^2 = 1/2), s = sigma t dimensionless time, a = Jt = hs.
Report label code (line 27): P = proved in a linked source, D = derivation here, N = numerical identity check, C = conjecture or judgment.
The report says (line 19) that the derivation of (A) "has not been independently refereed"; REVIEW6 nevertheless reviews and accepts it (see c-ordinary-window-law).

## 1. Nodes

#### c-endpoint-integration
- Title: Exact two-endpoint integration at positive width
- Kind: formula
- Statement: Fix distinct sites o, x; C={o,x}, D = complement (depleted lattice). With G=(H_{1,D}-E-i eta)^{-1}, z=E+i eta, eta>0, b_i = h A_{Di}, w_i = G b_i, W=(w_o,w_x), a_i = b_i^T G b_i, g = h A_{ox} + b_o^T G b_x. The endpoint block of the full Green function is the inverse of the 2x2 matrix [[v_o - z - a_o, -g],[-g, v_x - z - a_x]] (2). With r = g/(v_x - z - a_x): D(r) = 1+|r|^2+||w_o + r w_x||^2, zeta = z + a_o + g r (3); the full column applied to a source at o is (1, r, w_o + r w_x)/(v_o - zeta) and Im zeta = eta D(r). Exponential window of rate 2 eta in dimensionless time: P_eta(x) = 2 eta int_0^infty e^{-2 eta s} p_{s/sigma}(x) ds = int_R E_D I_eta(E) dE, with I_eta(E) = (eta/pi) E_{v_o,v_x} |(H_1 - z)^{-1}_{xo}|^2 (4), and the exact positive formula I_eta(E) = int rho(v_x) (P_{eta D(r)} * rho)(Re zeta) |r|^2/D(r) dv_x, P_b(u)=b/[pi(u^2+b^2)] (5). Eqs (2)-(5) also hold on the infinite lattice at eta>0 (bounded resolvent, finite-rank coupling). At eta=0, finite patch, real energy off depleted poles (r real, v_x = E + a_x + g/r): I_0(E) = |g| int rho(E+a_o+g r) rho(E+a_x+g/r) / (1+r^2+||w_o + r w_x||^2) dr (6); disconnected endpoints give 0. (6) is REPORT2 (10), identified as the zero-width member of the same family.
- Source: REPORT6 §3.1-3.3, eqs (2)-(6), lines 66-96 (Results-in-one-page, "What to eliminate", lines 7-11, is the summary).
- Label in the report: Derived here (D). Uses REPORT2 (10) as a cross-check.
- Depends on: (ii) REPORT2 §§3,5 (eq (10), spectral averaging at the root, positive-width lattice estimates); (iii) Schur complement, Plancherel.
- Referee: Correct as written (REVIEW6 table line 3; §1 "(2)-(6)", lines 40-42). Notes the sign of -g, Im(G_full)_{oo} = eta||G_full delta_o||^2, and that the equality after energy integration follows from REPORT2 (4),(10).
- Checks: N, c-numerical-check-3x3 below (REPORT6 §3.7): full nine-site quadrature versus (5) agree to displayed digits.
- Proof length: about 25 lines.

#### c-resolution-bound
- Title: Symmetric resolution bound with Gram determinant
- Kind: bound
- Statement: Write A_0 = 1+||w_o||^2, C_0 = 1+||w_x||^2, B_0 = w_o^* w_x (real), d_0 = A_0 C_0 - B_0^2 = det(I + W^*W), kappa = |g|/sqrt(d_0). For every sea configuration (all disorder strengths, any volume, depleted real symmetric operator), every real E and every eta>0, with the two endpoint potentials averaged: I_eta(E) <= min{ M, pi M^2 kappa^2/sqrt(kappa^2+eta^2) }, pi M^2 = 1/2 (7). The first bound uses |r|^2/D(r) <= 1 in (5); the second bounds both densities by M, uses Im g = eta B_0, Im(z+a_x) = eta C_0, and the rational function |g|^2/(A_0|q + g B_0/A_0|^2 + |g|^2 d_0/A_0), q = v_x - z - a_x, integrated as a scalar Lorentzian (imaginary shift of size eta d_0/A_0). d_0 >= 1+||w_x||^2.
- Source: REPORT6 §3.4, eq (7), lines 98-108.
- Label in the report: Derived here (D).
- Depends on: c-endpoint-integration (eq (5)); (iii) Cauchy-Schwarz.
- Referee: Correct as written (REVIEW6 line 4; §1 "(7)", line 44). Referee recomputes the scalar integral as pi M^2 |g|^2/sqrt(eta^2 d_0^2 + |g|^2 d_0).
- Checks: c-numerical-check-3x3 (right side of (7) = 0.00225687777908 in the 3x3 example, not an independent check of (7) itself). Referee's 7x7 check below covers (7a).
- Proof length: about 12 lines.

#### c-commutator-kappa-bound
- Title: Coordinate commutator bound kappa <= 2h/d
- Kind: bound
- Statement: Let d = ||x-o||_inf > 0 and F = multiplication by a lattice coordinate attaining that separation, signed and clipped between its endpoint values. Then ||[H_1,F]|| <= 2h. With Y the two induced columns (endpoint block I_2, sea block W), (H_1 - z)Y supported on the endpoints with endpoint block S_z = matrix (2); Y^T [H_1,F] Y = S_z^T F_C - F_C S_z and d|g| = |Y_o^T [H_1,F] Y_x| (ordinary transpose; uses reality of the hopping). Subtracting from Y_x its Hermitian projection onto Y_o and using skewness of the commutator under transpose, Cauchy-Schwarz gives, for every sea, every energy and every eta>0: kappa(E,eta) <= 2h/d (7a). Valid directly on the lattice with bounded clipped F. Combined with (7): I_eta(E) <= h/d on [-K,K] (as used in §3.6).
- Source: REPORT6 §3.5, eq (7a), lines 110-119; summary lines 25 (and line 7-11 for kappa).
- Label in the report: Derived here (D).
- Depends on: c-resolution-bound (definition of kappa, d_0), c-endpoint-integration (S_z).
- Referee: Correct as written (REVIEW6 line 5; §1 "(7a)", line 46).
- Checks: referee, independent open 7x7 lattice check, 1,600 cases (varied endpoints, hopping, Gaussian potentials, positive widths, 400 at a depleted eigenenergy): max d kappa/(2h) = 0.4999712515; largest transpose-identity discrepancy divided by max(1, 2h sqrt(det(Y^*Y))) = 4.39e-10. Files: review6_scratch/check_commutator.py, review6_scratch/commutator.out (under theory/large_t). Report's own check: transposed identity to 1e-12 on the 3x3 example (scratch6/check.py).
- Proof length: about 10 lines.

#### c-plateau-bound-7b
- Title: Infinite-lattice plateau bound per landing
- Kind: bound
- Statement: For the infinite Gaussian lattice, Pi_{xo} <= inf_{K>4h} { 2Kh/d + 2 e^{-(K-4h)^2/2} } (7b), d = ||x-o||_inf. The proof integrates (7)+(7a) (I_eta <= h/d) on [-K,K]; outside, the sum over all landings is the Poisson-smoothed expected root spectral measure, whose tail is at most 2 e^{-(K-4h)^2/2} for K>4h, uniformly in volume (REPORT2 §3 step 6); the Abel limit of one landing equals its Cesaro plateau (spectral theorem). Example: h = 1/2.309, d = 100, K = 4h + sqrt(2 log(d/h)) gives Pi_{xo} < 0.053. Large-d order O_h(sqrt(log d)/d); per landing, uniform over the other coordinate; summing over a two-dimensional exterior gives no finite tail bound. Report's judgment (label C, line 25): below 10% odds that this argument yields a useful full-spectrum infinite-volume plateau value at the benchmark without a new spatial estimate.
- Source: REPORT6 §3.6, eq (7b), lines 121-126; summary line 25; §7.1 lines 220.
- Label in the report: Derived here (D) for the bound; C for the odds.
- Depends on: c-resolution-bound, c-commutator-kappa-bound; (ii) REPORT2 §3 step 6 and §§1,3 (Gaussian energy tail, Abel/Cesaro equality of the two time averages).
- Referee: Correct as written (REVIEW6 line 6; §1 "(7b)", lines 48-50). Referee: at the stated choice K = 5.031437819, bound 0.05224285681. Referee repair for rate quoting (line 30, §4 line 88): quote the integrated plateau bound as O_h(sqrt(log d)/d); the h/d bound is only for the conditional density at each energy. Referee notes the argument needs neither localization at the benchmark nor convergence of finite-volume static plateaus; optimisation over fixed K>4h is legitimate after taking the limit at each K.
- Checks: referee recomputed the benchmark value 0.05224285681. No sampling.
- Proof length: about 12 lines.

#### c-samplewise-7b-false
- Title: Samplewise version of (7b) is false
- Kind: obstruction
- Statement: Not in REPORT6; stated by the referee. A configuration-wise (deterministic, per-sample) version of the bound (7b) is false: on the full square lattice take v_o = v_x = 0 and all sea potentials equal to L > 8h. As L -> infinity the projection onto the two-dimensional low spectral cluster converges in operator norm to the projection onto the endpoints (gap resolvent estimate); reflection exchanging the endpoints gives one even and one odd eigenvector, converging to the normalized symmetric and antisymmetric endpoint vectors, with distinct eigenvalues (for E < L-4h the depleted resolvent has positive path expansion and g(E)>0; reflection makes the two diagonal Schur entries equal, so both parity equations cannot vanish at the same energy). Their combined contribution to the sample plateau pi_{xo}(V) tends to 1/2 (two distant equal wells below a constant sea).
- Source: REVIEW6 §1, lines 52 (table line 7).
- Label in the report: not in the report (referee counterexample); (7b) is only claimed for the disorder-averaged Pi_{xo}.
- Depends on: (iii) gap resolvent estimate; none of the report's nodes.
- Referee: Wrong (for the configuration-wise reading), REVIEW6 table line 7; §1 line 52. The averaged bound (7b) stands.
- Checks: none numerical (analytic argument by the referee).
- Proof length: about 8 lines (in REVIEW6).

#### c-numerical-check-3x3
- Title: 3x3 endpoint integral check (numerics)
- Kind: numerics
- Statement: Open 3x3 square, opposite axial endpoints, seven fixed sea potentials, h = 1/2.309, z = 0.17+0.35i. Direct quadrature over the two independent Gaussian endpoints with full nine-site inverses gives 0.000765333621872; eq (5) with the depleted matrix and a Voigt density gives the same displayed digits; the right side of (7) is 0.00225687777908; the transposed commutator identity holds to absolute tolerance 1e-12. Estimates no disorder-averaged benchmark population.
- Source: REPORT6 §3.7, line 128.
- Label in the report: Numerics (N).
- Depends on: c-endpoint-integration, c-resolution-bound, c-commutator-kappa-bound.
- Referee: Correct as written (REVIEW6 line 8; §1 "Computational checks", line 54): referee reran the supplied script on one pinned core: both integrals 0.000765333621872 and (7) 0.00225687777908. Referee notes the first printed "cap" in the script's output is a distinct asymmetric upper bound.
- Checks: scratch6/check.py (report); review6_scratch/supplied.out (referee).
- Proof length: not applicable (numerics).

#### c-abel-log-law
- Title: h^2 log law for exponential windows
- Kind: theorem
- Statement: Take any sequence h -> 0, eta/h -> 0 (eta arbitrarily small), U = min(1, h^2/eta), L = log(U/h) -> infinity. Then P_eta(B_1^c) ~ (4/sqrt3) h^2 L, where B_1 is the centered 3x3 square (retention square), P_eta is the exponential-window (rate 2 eta, dimensionless time) escape probability; proved first on a fixed finite open square containing the radius-two square (constants may depend on the square Lambda), then on the infinite lattice. Mechanism: E_D I_eta(E)/(h^2 L) -> 2 pi rho(E)^3 for the axial endpoint x=(2,0) with unique common neighbor m=(1,0) (9); integral of 2 pi rho^3 is 1/sqrt3 per endpoint; four axial distance-two endpoints outside B_1 (an endpoint at graph distance d>=3 contributes O_Lambda(h^{3 beta}), beta=3/4, before energy integration, o(h^2 L) after). Ingredients: rare off-path event {min_{j in S}|v_j - E| <= h^{1/4}} has E_D[1_B I_eta] = o(h^2); exact elimination (8): g = k_dir + k_o k_x/(p - iq), a_i = t_ii + k_i^2/(p - iq), w_i(m) = k_i/(p-iq), w_i|_S = R(b_{iS} + b_{mS} w_i(m)), with p = v_m - E - Re t_mm, q = eta + Im t_mm >= eta; detuning ranges |p| <= h (O(h^2)), |p| >= U (O(h^2)), h<<|p|<<U gives the log with |p| = h e^{uL}, 0<u<1; I_eta/|g| -> pi rho(E)^2 there. Energy tails by comparison with variance-two Gaussian density (ratio at most 2^{|Lambda|/2} e^{-E^2/16}). Infinite volume (§5.1): one-root comparison of REPORT2 (4)-(5) at positive eta, square radius n=40, beta=1/2, interval [-K,K], K=h^{-4}, error bound 2K C_h h^{beta/2} sqrt(2 D_n (8n+4) c_beta X), C_h = 3M + 2h||rho'||_inf, which is O(h^{25/4}); tail outside [-K,K] at most 4(1+4h^2)/K^2 + 4 eta/(pi K) (root second moment at most 1+4h^2); both o(h^2); also valid for windows much longer than h^{-2} in dimensionless time.
- Source: REPORT6 §4.1-4.6, eqs (8)-(9), lines 130-172; §5.1 lines 176-181; summary lines 13-21.
- Label in the report: Derived here (D); the summary states the derivation "has not been independently refereed" (line 19).
- Depends on: c-endpoint-integration, c-resolution-bound (the Gram bound, both cutoffs); (ii) REPORT2 §§3,5, §5.1 (simple-path expansion of g, fractional moments, widened density, eq (10), eq (4)-(5)); (iii) fractional-moment single-site conditional integration.
- Referee: Correct as written (REVIEW6 table lines 9, 10, 11; §2 lines 58-64). Referee repair: the opening summary's explanation of the upper detuning cutoff is Wrong (REVIEW6 table line 14; §2 line 62): in the saturated regime (U=1) the order-one cutoff comes from the finite density of the potential (rho), not from the transfer time; e.g. with eta = h^3 and p = 2 on the good sea, eta/|g| -> 0 although |p| > U = 1, so that detuning is time-resolved; order-one detunings and beyond contribute no leading logarithm because of the finite detuning density.
- Checks: none numerical; analytic. The comparison constants are explicit (K=h^{-4}, n=40; the referee confirms O(h^{25/4})).
- Proof length: about 45 lines (§4) plus 6 lines (§5.1).

#### c-ordinary-window-law
- Title: Law (A): ordinary-window escape asymptotics
- Kind: theorem
- Statement: For the infinite Gaussian square lattice, P_1 = escape outside the centered 3x3 square, ordinary time average over [0,T], along every sequence h -> 0, JT -> infinity: bar P_1(T) ~ (4/sqrt3) h^2 log(min{JT, 1/h}) (A). Valid including the pre-saturation window and late windows, even when the ratio of the two logarithms has no limit. Resolves only the leading logarithm, not the additive O(1) position or shape of the crossover inside the logarithm. Proof (§5.2): with calT = sigma T, N_h = (4/sqrt3) h^2 log(min(h calT, 1/h)), Abel result at eta = c/(2 calT) gives P_eta(B_1^c)/N_h -> 1 for each fixed c>0; positive measures dmu_h(u)=P_1(Tu)du/N_h have Laplace transforms -> 1/c; tilt by e^{-u}, push forward y=e^{-u}: total masses -> 1, k-th moments -> 1/(k+1), hence convergence to Lebesgue on [0,1]; integrating y^{-1}1_{[e^{-1},1]} gives mu_h([0,1]) -> 1. No pointwise-in-time statement. Uses the uniform spatial comparison of §5.1.
- Source: REPORT6 §5.2, line 183; summary lines 13-19 (eq (A)).
- Label in the report: Derived here (D); the summary says "has not been independently refereed" (line 19).
- Depends on: c-abel-log-law; (ii) REPORT2 (4)-(5), §3 (positive-width spatial comparison, used inside the c-abel-log-law infinite-volume step); (iii) Hausdorff/Weierstrass moment determinacy.
- Referee: Correct as written (REVIEW6 table line 12; §2 line 66). Referee: L differs from log(min(JT,1/h)) by at most |log(2/c)|, so the ratio -> 1 regardless of the relative growth of the two logarithms. (Report's "not independently refereed" status is superseded by REVIEW6 only as far as stated; no repair.)
- Checks: none numerical.
- Proof length: about 12 lines.

#### c-intensity-law-weak-limit
- Title: Two-copy eigenvector intensity law on a finite patch
- Kind: theorem
- Statement: On any fixed connected finite patch at fixed h>0, testing the full marked REPORT3 (19) measure with exp[-i f.l^+ + i f'.l^-] in the super residence fractions (real fixed vectors f, f'; branch Hamiltonians H + diag(f)/t, H + diag(f')/t), the large-time disorder-averaged limit is E sum_j |u_j(o) u_j(x)|^2 e^{-i(f-f').l_j} = int_Delta e^{-i(f-f').l} l_o l_x w(l) dl (11), l_j(i)=|u_j(i)|^2, w the signed-tree-sum intensity density of REPORT3 (12) with absolute tree Jacobians. Distributional convergence for smooth compactly supported tests, evaluated at (l,l) on the right; no uniform total-variation bound on the signed occupation measure needed or asserted; unequal frequencies cancel by Riemann-Lebesgue (coarea on simple analytic charts) or by sample time-average. Supplement (§6.2): a.s. on a finite connected graph with h>0 every eigenvector has nonzero intensity at every site; so the limiting law charges no proper face and each landing has positive mass; it can put large weight near a face at small h; strict assignment of the whole sea to l = O(1/s) misses this; tests shrinking as 1/s are not covered; the weak theorem does not identify signed finite-time contributions as probabilities.
- Source: REPORT6 §6.1-6.2, eq (11), lines 197-204; summary lines 23.
- Label in the report: Derived here (D); relies on proved input of REPORT3 (P).
- Depends on: (ii) REPORT3 §§5,6 (intensity law (12), gap proof, full-support proof), REPORT3 (18)-(19) (source rule/blow-up measure), REPORT3 §6; (iii) first-order perturbation theory, coarea formula, Riemann-Lebesgue.
- Referee: Correct as written for (11) (REVIEW6 table line 26; §4 line 82) and for full support (table line 27). Referee: (11) is a finite-patch assertion.
- Checks: none recorded in REPORT6.
- Proof length: about 12 lines.

#### c-intermediate-log-intensity-uniform
- Title: Log-intensity of the intermediate site is uniform
- Kind: theorem
- Statement: On a fixed centered square containing the axial distance-two pair {o,x}, bias the disorder/eigenpair count by |u_j(o) u_j(x)|^2 and normalize by its ensemble integral; with l_m = |u_j(m)|^2 for the normalized eigenvector at the common neighbor m: (-log l_m)/(2 log(1/h)) => Uniform[0,1] as h down to 0 (12). Patch proof: real two-endpoint formula (6) with bounded continuous mark of l_m = |w_o(m) + r w_x(m)|^2/D(r); at fixed r != -1 the middle intensity is h^{2u}[(1+r)^2/(1+r^2)+o(1)] in the interval |p| = h e^{u log(1/h)}; r=-1 null under the limiting Cauchy weight dr/(1+r^2); both signs of p; no small-residence assumption on other sites. Lattice extension (§6.4): for an atom e of the root spectral measure u_e = P_{{e}} delta_o/||P_{{e}} delta_o||, weighted by ||P_{{e}} delta_o||^2 |u_e(x)|^2 (covers degenerate atoms); root spectral measure pure point at small enough h by REPORT2 §4; with ell = log(1/h) (ell here, not the global ell) and clipped mark f(-log(max(l_m, h^4))/(2 ell)), f bounded Lipschitz on [0,2], evaluated on the normalized column (H_1 - E - i eta)^{-1} delta_o; integrand difference O_f(1+h^{-4}) min(1,||Delta w||); n=60, K=h^{-4}, beta=1/2; integrated comparison o(h^2); normalization asymptotic to h^2 ell/sqrt3; zero limiting mass above any fixed number in (1,2), so clipping can be removed. Holds with the full lattice and its virtual excursions. At d=2 only.
- Source: REPORT6 §6.3-6.4, eq (12), lines 206-216; summary line 21.
- Label in the report: Derived here (D).
- Depends on: c-endpoint-integration (eq (6)); c-abel-log-law (the §4 steps 2-6 estimates, eq (8), at zero width with U=1; the comparison scheme of §5.1); (ii) REPORT2 §5 (variance comparison on reconstructed eigenpairs, max|v_i| >= |E|-4h), REPORT2 §4 (pure point spectrum at strong disorder), REPORT2 (4); (iii) spectral theorem.
- Referee: Correct as written on the patch (REVIEW6 table line 28; §4 line 84) and on the lattice (table line 29; §4 line 86). Referee: the Lipschitz constant of the clipped test is O_f(h^{-4}/log(1/h)) and with n=60 the interval error is O_f(h^{29/4}); the unclipped logarithm may be taken as +infinity at zero intensity.
- Checks: none recorded.
- Proof length: about 12 lines (patch), 8 lines (lattice).

#### c-mellin-radial-log
- Title: Mellin residue and half-propagator representation of the logarithm
- Kind: formula
- Statement: Within the detuning interval the local Mellin integral is int_0^1 u^{z-1}[rho(E+u)+rho(E-u)] du = 2 rho(E)/z + O_E(1) near z=0; hard edges h, U expose the residue as 2 rho(E) log(U/h). Proper-time representation with soft regulator delta>0: 1/sqrt(p^2+delta^2) = (1/pi) int_0^infty int_0^infty e^{-delta(lambda_+ + lambda_-) - i p(lambda_+ - lambda_-)}/sqrt(lambda_+ lambda_-) dlambda_+ dlambda_- (10), lambda_pm in the blown-up units of (1); averaging the bare p=v-E gives e^{iEd - d^2/2} in d=lambda_+ - lambda_-; at R=(lambda_+ + lambda_-)/2 >> 1 the d-integral (Jacobian one, weight 1/(pi sqrt(R^2-d^2/4))) equals 2 rho(E)/R + O_E(R^{-3}). So the logarithm is int dR/R at the large-radius end of the blow-up, after taking the modulus of a virtual propagator (half a propagator power on each branch). The upper detuning cutoff comes from (7) (see the caveat on the opening summary in c-abel-log-law); dilation identity int_h^U (p d_p f) dp/p = f(U) - f(h). Bare smooth cone tests have neither the half-propagator weight nor this integral. Multiple intermediates (§5.4, labelled P/D): successive depleted pivots p_j = +-h^{t_j}, triangular Jacobian one, product of differentials times shortest coupling h^d/|prod p_j| gives h^d log^{d-1}(1/h) prod dt_j, with the admissible logarithmic domain cut down by endpoint shifts and norms of reconstructed eigenvectors (the bridge-volume coefficient C_d of REPORT2 (13) includes these restrictions); a Cartesian count of independent cone tips gives the wrong coefficient in general. For d=2, (A) gives the shrinking upper detuning limit and the plateau coefficient. C: for d>2 a time-dependent logarithmic domain should also test the combined normalized hopping against eta; a rule replacing every logarithm by the same time logarithm is unproved.
- Source: REPORT6 §5.3-5.4, eq (10), lines 185-193; summary line 21.
- Label in the report: mixed: §5.3 Derived here (D); §5.4 first part P/D (static bridge count from REPORT2 §5.1), last part C (conjecture/unproved).
- Depends on: c-abel-log-law (§4 limits of shift and sea norm in the contributing interval), c-resolution-bound; (ii) REPORT2 §5.1 and (13) (triangular pivot change; static bridge-volume coefficient C_d); (iii) Gamma-function integrals.
- Referee: §5.3 and static bridge domain: Correct as written (REVIEW6 table line 13; §2 line 68; Mellin residue 2 rho(E), both half-Gamma weights necessary, Jacobian absolute value one, error O_E(R^{-3})). Higher-distance time cutoff: Unproved (table line 31; §2 line 68, "remains conjectural").
- Checks: none recorded.
- Proof length: about 10 lines.

#### c-blowup-schur-elimination
- Title: Blow-up fields and exact Schur elimination of the sea
- Kind: formula
- Statement: (1) Multiplying each physical boson, fermion and fermionic dual of REPORT3 (19) by sqrt(sigma) gives fields Y=(z,xi), bar Y; q_i^nu = bar Y_i^nu Y_i^nu, K_nu = bar Y^nu A Y^nu, m_nu = xi_x^nu bar xi_o^nu; flat supermeasure invariant site by site; each physical mark becomes m_nu/sigma and its delta sigma delta(s - sum q_i^nu); the answer is exactly int DY^+ DY^- m_+ m_- prod_{nu=+-} delta(s - sum_i q_i^nu) exp{ i h (K_+ - K_-) - (1/2) sum_i (q_i^+ - q_i^-)^2 }. On a finite patch, constraint mass rules out all q_i = O(1) as s -> infinity. (§1.2) Laplace-transforming the constraints (Re s_nu>0), linearizing the squared difference with one common standard Gaussian v_i per site gives kernels K_nu^op = s_nu + i nu H_{1,D} = i nu (H_{1,D} - z_nu), z_nu = i nu s_nu; vacuum determinants cancel; oriented insertion gives -i nu G_D(z_nu): sea correlations are shared-disorder retarded/advanced Green correlations; no special energy (in particular not zero) is selected. (§1.3) The regulator is essential: for a finite nonempty depleted graph the mean local spectral density is strictly positive at every real energy, so E sum_j |G_ji(E+i eta)|^2 = E Im G_ii/eta diverges as eta down to 0; an unmarked vacuum can be 1 while marked moments diverge; resolvent Taylor series in a hopping increment delta h has the uniform sufficient disk 4|delta h| < min_nu |Im z_nu| (||A|| <= 4); fractional-moment majorant needs h^s c_s mu_SAW < 1, 0<s<1; no identified singularity of the local theory between the certified value 1/17.40 and 1/2.309, nor an established real-axis convergence radius spanning them. (§1.4) Mixed-scale chart on any candidate set C: Y_i^nu = sqrt(s) X_i^nu, L_i^nu = bar X X on C, with hopping split h s bar X A_CC X, h bar Y A_DD Y, h sqrt(s)(bar X A_CD Y + bar Y A_DC X), onsite costs s^2 (Delta L)^2/2 on C and (Delta q)^2/2 on D, constraint s^{-1} delta(1 - sum_C L - sum_D q/s), marks acquiring s^{(1_C(o)+1_C(x))/2}; partition of unity c_i = chi(|z_i^+|^2/b_0) chi(|z_i^-|^2/b_0), chi=1 on [0,1], 0 on [2,infty), 1 = sum_C prod_{i not in C} c_i prod_{i in C}(1-c_i); membership in C only certifies one branch can exceed the cutoff; transition region and unmatched branches stay in the formula. (§1.5) At fixed v_D, z_nu: B = h A_DC, Sigma_nu = B^T G_D(z_nu) B; completing the super-Gaussian square gives endpoint kernel i nu (H_{1,C} - z_nu - Sigma_nu) with unit sea determinant, zero higher-order remainder; multiplier gamma on cross bonds multiplies Sigma by gamma^2; with X_nu = bar Y_C^nu Sigma_nu Y_C^nu, Z = i X_+ - i X_-, log of sea factor has Taylor coefficients gamma^2 E Z + gamma^4 E(Z - EZ)^2/2, mixed term +gamma^4 Cov(X_+,X_-), odd powers vanish, next order O(gamma^6); ||Sigma_nu|| <= 16 h^2/|Im z_nu|; |gamma^2 Z| <= 16|gamma|^2 h^2 sum_nu ||Y_C^nu||^2/|Im z_nu|. With ||Y_C||^2 ~ s, physical cross bonds and shrinking widths this supplies no controlled second-order cumulant truncation.
- Source: REPORT6 §1.1-1.5, eq (1), lines 29-44; summary lines 5-11.
- Label in the report: Derived here (D), including explicitly indicated consequences of proved input (REPORT2, REPORT3).
- Depends on: (ii) REPORT3 (19) (marked superintegral, Taylor prescription for superdeltas), REPORT2 §3 (fractional-moment condition, certified 1/17.40); (iii) supersymmetric resolvent representation (Disertori-Spencer-Zirnbauer type; cited by the arXiv link math-ph/0310021 "Supersymmetric Green functions"), Schur complement.
- Referee: Correct as written for blow-up (1), sea correlations and frequency selection, regulator and hopping analyticity, mixed-scale chart, exact elimination and cumulant statement, and physical-ray non-control of cumulant truncation (REVIEW6 table lines 15-17, 19-21; §3 lines 72-74). Wrong (REVIEW6 table line 18; §3 line 72): the phrase "positive imaginary parts" for the two branch energies in §1.3; the accretive condition in the stated convention is nu Im z_nu > 0 (positive widths, z_+ in the upper half-plane, z_- in the lower half-plane); the Neumann disk uses absolute imaginary parts and is valid for both branches. Referee also (§3 line 74): the mixed covariance has plus sign since (i)(-i)=1; bare mixed vertex on the physical ray is h sqrt(s) and the conditional source bound grows as s/eta.
- Checks: none.
- Proof length: about 35 lines.

#### c-face-stratification-contact
- Title: Faces, contact terms, dilation identity, fixed-a kernel
- Kind: formula
- Statement: (§2.1, P/D) At one matched site the commuting body is a real cone over S^1 x S^1 with both phases collapsing at the tip; radial measure from delta(r_+ - r_-); on a support of size k the equal-time slice is an open (k-1)-simplex of radii and 2k angles, dimension 3(k-1) modulo two global phases; only k-1 normal differences are independent on a shared sliced face. (§2.2, P/D) Induced integration rule on exact supports S, S': f_{S,a}(l) conj(f_{S',a}(l')) e^{-s^2|l-l'|^2/2} dl_S dl'_{S'}, a = Jt, f the restricted cofactor of REPORT3 (1) including its torus average; in a matching layer with k=|S union S'| the leading normal volume is (2 pi)^{(k-1)/2} s^{-(k-1)}/sqrt(k) times the zero-sum Gaussian probability of the allowed sign cone, times the integral of the two face traces; for fixed a the powers are s^{-(k-1+j)}, j>=0, zero coefficients allowed, no logs; k=1 singleton term exact (mass one); the local smooth-test contact is evaluation of the empty body with coefficient one followed by sqrt(pi/2)[B_F(0+)+B_F(0-)]/s. (§2.3, D/P) Group U(1|1)_+ x U(1|1)_- (complex-linear convention); fixed totals break the continuous boost; dilation change-of-variables identity 0 = int [E F + F{ i h (K_+ - K_-) - sum_i (Delta q_i)^2 - sum_{nu,i} s_nu q_i^nu }] dmu with E F = d_u F(e^{u/2}Y, e^{u/2} bar Y)|_{u=0}; no dilation Ward identity sets the action variation to zero; the odd Ward identity (Q z = xi, Q bar xi = -bar z) is separate. (§2.4, P/D) At fixed a, neighbor x: cofactor trace i a J_0(2a sqrt(l(1-l))), neighbor coefficient sqrt(pi) a^2 int_0^1 J_0(2a sqrt(l(1-l)))^2 dl, conservation gives the negative degree times this coefficient at return; unions of size >=3 cost O_a(s^{-2}) in spatial l^1 by REPORT3 (9). The report labels this "(3)" (see the referee's repair). At fixed h constants grow with a=hs; on a clean stationary gap manifold of codimension c, stationary phase gives e^{i t omega} t^{-c/2-j}, j>=0; neither c nor omega is fixed by the number of cone tips; nodal and repeated-level neighborhoods prevent assigning global powers to physical-ray strata. Unproved (stated by the report, line 23): an expansion of the full physical-ray kernel in powers and logarithms indexed by condensed sets (hypothesis H4).
- Source: REPORT6 §2.1-2.4, lines 46-64; summary line 23.
- Label in the report: P/D (proved input of REPORT3 plus derivation here); H4 expansion is stated as unproved.
- Depends on: (ii) REPORT3 §§1-3, 8 (face expansion, cofactor (1), overlap (5), eq (3) first-order kernel, eq (9) spatial word bound, hard-constraint discussion step 4); REPORT3 §§3-4 (stationary manifolds); REVIEW3 §§2,6 (referee qualifications); (iii) stationary phase.
- Referee: Correct as written (REVIEW6 table lines 22-24; §3 lines 76-78) with one repair: the equation reference "(3)" on REPORT6 line 64 must be read as REPORT3 (3) (table line 25; §3 line 78). Full physical-ray expansion (H4): Unproved (table line 32). Referee clarifies that the 1/s contact term refers to fixed smooth tests in the unit-time fields (coefficient of the squared superdifference b=s^2); fixed smooth tests directly in blown-up fields see an onsite factor of order-one width.
- Checks: none.
- Proof length: about 18 lines (largely citations to REPORT3).

#### c-open-calculations
- Title: Proposed next calculations and odds
- Kind: conjecture
- Statement: Judgments and proposals, no theorem. (i) Order-h^2 crossover function for JT of order 1/h after subtracting the leading logarithm, or its difference between two such windows; "about even odds" for the difference, from (6) in the summary (line 25), but the referee says the starting equation is (5): at eta/h^2 fixed subtract (5) at two resolutions; with fixed nonzero p the intermediate carries little norm and |g|/eta stays finite; first calculation integrates the difference of the two endpoint Lorentzians against rho(E+p) and bounds the residual small-p contribution. (ii) Higher-distance windows: axial three-edge path, successive pivot elimination keeping the 2x2 endpoint Gram matrix; at fixed slope log(JT)/log(1/h), area of the two-pivot region with controlled endpoint norms and kappa>eta; test whether piecewise polynomial. (iii) Residence probes at two resolutions: opposite diagonal probes of size s^{-alpha}, 0<alpha<1, in the dimensionless Hamiltonians on one internal site; determine when the shifted intermediate poles stop overlapping, to see where the fixed-resolution intensity law (11) loses uniformity. (iv) At sigma=2.309 J, a useful full-spectrum infinite-volume plateau value from (7b) without a new spatial estimate: below 10% odds. At the benchmark kappa <= 2h/||x-o||_inf for every sea and energy, an explicit plateau bound per landing of order sqrt(log d)/d in (7b), which does not control the sum over a two-dimensional exterior; missing ingredient is a summable tail or a bound on the exterior projection (§7.1); rank counts retained sources, self-energy excursions can span the lattice.
- Source: REPORT6 summary line 25; §7.1-7.4 lines 220-226; §5.4 line 193 (last sentences).
- Label in the report: Conjecture (C), explicitly judgments ("These odds are judgments", line 25); §7.1 labelled D/P (consequences, see c-plateau-bound-7b).
- Depends on: c-endpoint-integration, c-plateau-bound-7b, c-intensity-law-weak-limit, c-mellin-radial-log; (ii) REPORT2 §7 and REPORT3 §8 (existing extreme-energy and energy-cut results remain applicable).
- Referee: Unproved (REVIEW6 table line 31; §4 line 88: "the rest of the section presents proposed calculations"). Repair: the opening reference to subtracting resolutions in (6) is wrong because (6) has zero width; the subtraction is properly based on (5) (table line 25; §4 line 88). §7.1 established consequences: correct with the repair that the plateau rate is O_h(sqrt(log d)/d) (table line 30).
- Checks: none.
- Proof length: none (no proofs).

## 2. Notation

Provisional global notation compared. The report works in units where energies are in units of sigma (H_1=H/sigma), so "energy" quantities (E, eta, z, kappa, p) are dimensionless; times: s = sigma t dimensionless, a = Jt = hs.

| Symbol | Meaning in REPORT6 | Where defined | Units | Clash / deviation |
|---|---|---|---|---|
| h | J/sigma | line 27 | dimensionless | same as global |
| sigma t = s | dimensionless time (also called s); calT = sigma T used for the window | line 27, 183 | dimensionless | s also used as: Laplace parameters s_nu (line 38), fractional exponent s in 0<s<1 (line 40), index s of simple objects; "s" in 4.x as time |
| a | J t = hs (line 55: a=Jt) | line 55 | dimensionless | Global a = J t: same. But a_i = b_i^T G b_i (line 68) is the sea self-energy shift; a_o, a_x in §3-4 clash with time a |
| H_1 | H/sigma = diag(v) - hA | line 27 | units of sigma | global H = -JA + V; here sign convention -hA, v=V/sigma |
| v, v_x, v_o | dimensionless potentials V/sigma | line 27 | units of sigma | not a global symbol (global: g, V_x = sigma g_x). v here equals the global g |
| rho, M | rho(v)=e^{-v^2/2}/sqrt(2 pi), M = ||rho||_inf = 1/sqrt(2 pi) (pi M^2 = 1/2) | line 27, (7) | units of sigma | global M same; global W = M/sigma (physical) is not used; M here is dimensionless |
| E, eta, z | energy, width, z = E + i eta (also G_D(z_nu), z_nu = i nu s_nu) | line 68 | units of sigma | z also denotes boson field z_i^nu and the loop variable z in Mellin (line 185); nu = +-1 |
| G | G = (H_{1,D} - E - i eta)^{-1}, depleted resolvent | line 68 | units of sigma | global G(z) = (H - z)^{-1} is the full resolvent; here G, G_D is of the depleted lattice, G_full for the full one in REVIEW6 |
| g | effective endpoint hopping g = h A_ox + b_o^T G b_x | line 68 | units of sigma | global g = iid N(0,1) disorder variable. Clash. |
| D | depleted set (complement of C); also D(r) = 1+|r|^2+||w_o + r w_x||^2; also D_n (path-count constant); also the report label D (derived) | lines 36, 74, 178, 27 | | four meanings |
| C | candidate set (§1.4) or retained endpoint set {o,x} (§3); also C_h, C_0 = 1+||w_x||^2, C_Lambda, C_d | lines 42, 68, 99, 179 | | several meanings; C_d here in line 193 is the REPORT2 (13) bridge coefficient, consistent with the global C_d |
| W | (w_o, w_x), induced wave matrix | line 68 | | global W = M/sigma. Clash |
| kappa | |g|/sqrt(det(I+W^*W)) | line 11, (7) | units of sigma | not in global notation |
| d | ||x-o||_inf in §3.5-3.6 (global d = sup distance); also d = lambda_+ - lambda_- in (10); d_0 = det(I+W^*W); "d" in "d>=3" graph distance in §4.6; "distance-two" | lines 110, 188, 99 | | multiple meanings |
| R | (§4.2) R = (H_{1,S} - z)^{-1} resolvent on S; (§5.3) R = (lambda_+ + lambda_-)/2 | lines 140, 190 | | global R = d-1 (radius of the escape square). Clash |
| P_1, B_1 | escape outside the centered 3x3 square (global P_R with R=1); B_1 the square; (4) P_eta(x) exponential-window population; P_b Poisson kernel | lines 13, 82, 84 | | global P_R(t) escape from radius-R square: consistent with R=1, "centered 3x3 square" is sup-norm radius 1. P_1 averaged over [0,T]: bar P_1(T) |
| Pi_{xo} | expected Cesaro plateau; pi_{xo}(V) its sample version (REVIEW6) | REVIEW6 line 36; (7b) | | global Pi_{xo} same |
| T, calT | T window length; calT = sigma T (dimensionless) | line 183 | | global tau = log(JT)/ell not used here; the report uses log(min{JT,1/h}) directly |
| ell | ell = log(1/h) in §6.4 only (line 214) | line 214 | | global ell = log(sigma/J) = log(1/h): same value. In §6.4 it is written ell; elsewhere L, "log(1/h)" |
| L, U | U = min(1, h^2/eta), L = log(U/h) | line 134 | | not global; L also appears as sea potentials > 8h in REVIEW6 |
| p, q | p = v_m - E - Re t_mm detuning; q = eta + Im t_mm (§4.2). Also p_t(x) population (line 80 p_{s/sigma}); q_i^nu = bar Y Y radius (§1.1) | lines 141, 31 | | p vs global p_t; q has two meanings |
| t_{ij}, k_i, k_dir | b_{iS}^T R b_{jS}; k_i = h + t_{im}; k_dir = t_ox | lines 141, 149 | | not global |
| r | r = g/(v_x - z - a_x) (§3); radius r_pm=|z_pm|^2 (§2.1) | lines 72, 48 | | two meanings |
| K | energy cutoff K (K=h^{-4}; K>4h) in §3.6, §5.1; also K_nu = bar Y A Y; also K_nu^op | lines 31, 38, 124, 176 | | several |
| l | residence fractions l_i, l_j(i)=|u_j(i)|^2, l_m; also \lambda=s l blow-up variable | lines 36, 197, 206 | | |
| Delta (simplex) | simplex of residence fractions (11) | line 200 | | |
| m | middle site m=(1,0) (§4); also m_nu mark (§1.1) | line 31, 136 | | two meanings |
| S, S' | S = Lambda \ {o,m,x} (§4); exact supports S,S' (§2.2) | lines 136, 50 | | two meanings |
| Lambda | fixed finite square | line 136 | | |
| beta | fractional-moment exponent (3/4 in §4, 1/2 in §5.1); also h^{beta}... | lines 143, 176 | | |
| gamma | multiplier on cross bonds | line 44 | | |
| Sigma_nu | B^T G_D(z_nu) B | line 44 | | not the global sigma |
| B | B = h A_DC (§1.5); B_0 = w_o^* w_x; B_F (REPORT3 overlap) | lines 44, 98 | | |
| A | adjacency | | | same as global; A_0 also used as 1+||w_o||^2 (line 98) |
| o, x | launch and target sites | | | global o; x global; here also m, d |

Deviations from the global list: energies measured in units of sigma (global writes physical energies); v = V/sigma used instead of g; W, g, R, G, d, p, q clash as above; tau not used; Q_d, C_d, k_d, V_d(tau), F(z) not used (C_d only cited from REPORT2 (13)); benchmark sigma = 2.309 J (h=1/2.309) and R = 10 only mentioned as h=1/2.309; the report uses the infinite distance example d=100.

## 3. Definitions

- Blown-up fields Y=(z,xi), bar Y: physical boson, fermion and fermionic dual fields multiplied by sqrt(sigma); equivalently unit-time fields multiplied by sqrt(s). Defined at §1.1 (line 31).
- Residence variable q_i^nu = bar Y_i^nu Y_i^nu = |z_i^nu|^2 + bar xi_i^nu xi_i^nu; bosonic body is the proposed lambda = s l. Line 31, 36.
- Depleted lattice / sea / endpoint kernel: D = complement of the retained set C; the sea is all sites in D; Sigma_nu = B^T G_D(z_nu) B, B = hA_DC. §1.5, line 44; §3.1, line 68.
- Effective hopping g, wave matrix W, normalized hopping kappa = |g|/sqrt(det(I+W^*W)) (line 68, 11, (7)).
- Exponential window: P_eta(x) = 2 eta int_0^infty e^{-2 eta s} p_{s/sigma}(x) ds (line 80), Abel average at rate 2 eta in dimensionless time; relation to ordinary Cesaro average via eta = c/(2 calT) (line 183).
- I_eta(E) = (eta/pi) E_{v_o,v_x} |(H_1 - z)^{-1}_{xo}|^2 (4), conditional on the sea (line 82).
- Detuning p = v_m - E - Re t_mm ("dressed detuning"), width shift q = eta + Im t_mm, U = min(1, h^2/eta), L = log(U/h) (lines 134, 141).
- Intermediate eigenvector intensity l_m and biased ensemble: eigenpairs weighted by |u_j(o)u_j(x)|^2 (line 206); for atoms e, u_e = P_{{e}} delta_o/||P_{{e}} delta_o|| (line 214).
- Good/bad sea events: B = {min_{j in S}|v_j - E| <= h^{1/4}} (line 138).
- Hypotheses H1-H4 are referred to in the report ("H1 identifies the local action correctly and overstates its autonomy", H2 energy-dependent elimination, H3 qualified content on the logarithm, H4 expansion indexed by condensed sets) but are not defined in the file; they come from a prior prompt/report. Mention only.
- Proper-time radial representation (10) with auxiliary soft regulator delta (line 187).
- Face/stratum, dropped simplex coordinates, singleton return, zero-sum Gaussian sign-cone probability (§2.2, lines 50-55); cited conventions from REPORT3.
- Marked super residence-fraction tests exp[-i f.l^+ + i f'.l^-] (line 197).

## 4. Literature cited

| Reference as cited | What is used | Read or from memory/notes |
|---|---|---|
| REPORT2 (project report, §§1,3,4,5, 5.1, 7; eqs (4),(5),(10),(13)) | spatial positive-width comparison, Gaussian energy tail, Cesaro/Abel equality, simple-path expansion, fractional moments, widened-density comparison, pure point at strong disorder (§4), bridge-volume coefficient C_d | internal project result, cited with section numbers; referee uses it with REVIEW2 qualifications |
| REPORT3 (project report, §§1-8; eqs (1),(3),(5),(9),(12),(18),(19)) | blow-up measure (19), cofactor, face overlap, first-order kernel, spatial word bound, intensity law, gap proof, full support, hard-constraint discussion | internal; referee uses REVIEW3 qualifications |
| "Supersymmetric Green functions", arXiv math-ph/0310021 | the ordinary supersymmetric resolvent representation (known) | cited as a link; no text read evident (cited from notes/links); authors not stated in the report |
| Fractional-moment / self-avoiding expansion (Aizenman-Molchanov type), with certified 1/17.40 (REPORT2 §3) | fractional-moment majorant condition h^s c_s mu_SAW < 1 | via REPORT2; not independently read here |
| Standard tools (Plancherel, spectral averaging, Schur complement, coarea, Riemann-Lebesgue, stationary phase, Neumann series) | various | textbook, no citation given |

## 5. Corrections and caveats

Referee corrections and repairs (REVIEW6):
1. Samplewise (deterministic) version of (7b): Wrong. Counterexample: two distant equal wells (v_o=v_x=0) below constant sea L>8h; sample plateau pi_{xo}(V) -> 1/2 (REVIEW6 line 7, §1 line 52). The averaged (7b) is correct.
2. Opening summary, explanation of the upper detuning cutoff: Wrong (REVIEW6 line 14, §2 line 62). The order-one cutoff in the saturated regime (U=1) comes from the finite density of the potential, not from time-resolution; order-one detunings can still be time-resolved (example eta=h^3, p=2).
3. §1.3 "positive imaginary parts" of the two branch energies: Wrong (REVIEW6 line 18, §3 line 72). The accretive condition is nu Im z_nu > 0 (z_+ in the upper, z_- in the lower half-plane); the Neumann-disk statement with absolute imaginary parts is valid for both.
4. §2.4 and the opening crossover paragraph, equation references: Wrong (REVIEW6 line 25). "(3)" on REPORT6 line 64 is REPORT3 (3); the subtraction of two resolutions starts from REPORT6 (5), not (6) (zero width).
5. §7.1: correct with a repairable gap (REVIEW6 line 30): quote the plateau rate as O_h(sqrt(log d)/d) from (7b); the h/d bound is for the conditional density at each energy.
6. Unproved (REVIEW6 lines 31-32): higher-distance windows (§5.4 tail), crossover difference, finer probes (§7.2-7.4), and the full physical-ray expansion H4.

Caveats stated by the report itself:
- (A) "has not been independently refereed" (line 19) in the Results page; REVIEW6 reviews it and finds it Correct as written; resolves only the leading logarithm, not additive O(1) position or shape of the crossover; no pointwise-in-time statement (line 183).
- (7b) is a per-landing average bound; summing over a two-dimensional exterior gives no finite tail bound (lines 126, 220). The benchmark (sigma=2.309 J) statements are bounds on landing plateaus, not a bound on the benchmark population (N-check "estimates no disorder-averaged benchmark population", line 128).
- §3.7 numerical check is a fixed-configuration identity check on a 3x3 patch, not a physical population.
- Sections 4-5 constants depend on the finite square Lambda; §5.1 uses one sufficiently large fixed square (n=40 and n=60) and gives smaller-order spatial error; the argument is explicitly analytic.
- (11) and (12) are finite-patch (and, for (12), lattice with clipping) statements at small h for a distance-two pair; no tests shrinking as 1/s; no identification of signed finite-time contributions as probabilities (line 204).
- Face expansion holds at fixed a=Jt; on the physical ray (a=hs) fixed-a control does not apply (line 64); no global powers assigned to physical-ray strata due to nodal and repeated-level neighborhoods; H4 expansion unproved.
- No special energy (not zero) is selected by (1); the zero-width absolute hopping expansion has no positive uniform disk; there is no identified singularity between the certified 1/17.40 and 1/2.309, nor an established convergence radius spanning them (§1.3, line 40).
- Cumulant truncation uncontrolled on the physical ray (line 44).
- C-labelled judgments (odds: about even for the crossover difference; below 10% for a useful plateau value) are explicitly judgments.
- Inconsistency noted: line 19 says the derivation of (A) is unrefereed while the referee pass exists in REVIEW6 and accepts it; line 25's odds sentence cites "(6)" for the difference but the referee redirects to (5). The report's phrase "the logarithm lives" in the summary (line 21) contains the wrong cutoff explanation. Not a conflict beyond those.

## 6. One paragraph

REPORT6 proves, at small hopping h = J/sigma, that the escape probability from the 3x3 square around the launch site, averaged over any window [0,T], grows like (4/sqrt3) h^2 log(min{JT, 1/h}) along every joint limit. The proof eliminates the two relevant sites exactly, giving a positive formula and a Gram-determinant bound that holds at every disorder strength; the logarithm comes from virtual visits to the middle site at detunings between h and min(1, h^2/eta). It also gives a bound of order sqrt(log d)/d on the plateau per landing at distance d, an eigenvector-intensity law (log intensity of the intermediate site is uniform), and a weak residence-fraction limit; the full physical-ray expansion and higher-distance windows remain open.
