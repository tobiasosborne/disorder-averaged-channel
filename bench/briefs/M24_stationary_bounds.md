# M24_stationary_bounds — convex bounds on the infinite-time (dephased) escape probability

Context. Two convex-relaxation workers are finished — read their reports first:
* M17 (`methods/M17_moment_bounds`): exact moment-problem bounds; certified to t ~ 2, vacuous by t = 4–8;
  shows this is an information limit (n moments resolve times ~ n / bandwidth); gives rigorous LOWER
  bounds on the dephased (time-averaged) escape at R = 0: 0.7526 (W = 1), 0.3706 (W = 16).
* M18 (`methods/M18_sdp_bootstrap`): time-domain SDP with equations of motion + positivity in the
  augmented (polynomial-chaos) space; certified to t ~ 1–4; at strong disorder and late time the
  relaxation itself admits both 0 and 1 — "norm positivity and retained equations carry no
  localisation information". Its open idea: resolvent / spectral-projector constraints with exact
  disorder averaging.
Nobody has attacked t = INFINITY directly as a convex problem. The coverage audit lists three
untried relatives: stationary-state bootstrap (Robichon–Tilloy; Mortimer et al. on certified steady
states), auxiliary-function bounds on infinite-time averages (Chernyshenko–Goluskin–Huang–Papachristodoulou;
Tobasco–Goluskin–Doering; Fantuzzi–Goluskin), and Krein / Nevanlinna positive-definite extension
(the averaged return amplitude is certified on [-T, T] by M04 — what does positive-definiteness
alone force at later times?). Verify references before citing.

The target quantity is the Cesàro limit  P_esc^inf(W, R) = lim_T (1/T) int_0^T P_esc(t) dt
(= the diagonal-ensemble value). Reference estimates (uncertified): W = 16: 0.72 (R = 0), 0.15 (R = 3),
0.008 (R = 10); W = 8: 0.95, 0.66, 0.30 (still drifting with box size).

Tasks
1. Stationary formulation. In the disorder-enlarged space the time average of |Psi(t)><Psi(t)| is the
   pinching of the initial state onto the spectral decomposition of the enlarged Hamiltonian H_aug.
   Formulate convex outer approximations of that pinched state: (i) commutes with H_aug (linear
   equations on a truncated moment matrix), (ii) positive semidefinite, (iii) has the same
   "energy data" as the initial state: Tr[rho_inf f(H_aug) A] = <Psi_0| f(H_aug) A |Psi_0> for all
   polynomials f and all A commuting with H_aug — in particular all moments <Psi_0|H_aug^k|Psi_0>
   (exactly known, M04/M17) — and (iv) rho_inf <= pinching inequalities (rho_inf is majorised by
   rho_0; purity Tr rho_inf^2 = sum of squared spectral weights). Maximise / minimise the box
   weight. Derive what is exactly valid in infinite volume; implement for R = 0 and R = 3.
2. Auxiliary-function version: for the linear ODE system of the augmented hierarchy, find a
   quadratic (or higher) storage function V with d/dt V + (observable - bound) of definite sign
   modulo truncation, giving bounds on the infinite-time average. Compare with 1.
3. Evaluate the certified interval for P_esc^inf on W in {4, 8, 16, 32, 64}, R in {0, 3} as a function
   of relaxation level. Is the UPPER bound ever below 1? (A non-trivial upper bound is a statement
   of localisation and would be a first at these W. M11's theorem needs W >~ 250 at R = 0.) Compare
   lower bounds with M11 / M17.
4. Diagnose the obstruction honestly. H_aug is translation invariant in the enlarged space; does the
   truncated relaxation admit delocalised "invariant states" with the right energy moments? What
   extra exactly-valid constraint would exclude them (fractional-moment / Wegner-type inequalities
   for the averaged resolvent; rank-one perturbation identities; spectral averaging)? Add any such
   constraint you can make rigorous and report what it buys.
5. Krein extension (R = 0): given the averaged return probability exactly on [0, T] (T ~ 1 from M04)
   and positive-definiteness, compute the envelope of all positive-definite extensions at t in
   {2, 4, 8} (discretised Carathéodory–Toeplitz / SDP). Compare with M17's moment bounds.
6. Verdict: can convex relaxation reach t = infinity at intermediate disorder, and if not, exactly
   which missing inequality stands in the way?

Any interval labelled `rigorous` needs a verified dual certificate (interval / rational arithmetic),
as in M17 and M18. Reuse M09 / M18 code for the augmented graph by reading it (copy what you need
into your own directory).
