# M18_sdp_bootstrap — time-domain semidefinite ("bootstrap") bounds for the disorder-averaged dynamics

Idea. Certified bounds on time-evolved expectation values from convex relaxations: treat the unknown
averaged correlators as variables, impose (i) the exact linear equations of motion, (ii) positivity
(moment matrices PSD), (iii) normalisation and initial data, and optimise the observable at time t.
References (verify before citing): Lawrence, McPeak & Neill, "Bootstrapping time-evolution in quantum
mechanics", arXiv:2412.08721; Araújo, Garner & Navascués, "First-order optimality conditions for
non-commutative optimization problems" / related SDP bounds on dynamics, arXiv:2408.02572; the
occupation-measure / moment-SOS approach to ODE/PDE reachability (Lasserre, Henrion, Korda);
Fantuzzi–Goluskin auxiliary-function bounds. The literature sweep found NO application to
disorder-averaged quantum dynamics. This is the purpose of this worker: make the first serious attempt.

A natural closed linear hierarchy exists for our problem. With orthonormal polynomials p_a(v_x) of the
single-site distribution (Legendre for uniform), the generalised moments
   C_{alpha}(x, y; t) = E[ p_alpha(v) psi_x(t) conj(psi_y(t)) ],   alpha a multi-index over sites,
obey a LINEAR ODE system: hopping acts on (x, y); the potential term (v_x - v_y) C raises/lowers
alpha_x, alpha_y by the three-term recurrence. This is the augmented-space / polynomial-chaos
hierarchy (M09 truncated it and bounded the truncation by Duhamel). Here instead: keep a finite set
of these variables, DROP the equations that leave the set, and replace truncation by positivity:
for any finite family of test functions f_i(v) |x_i>, the Gram matrix E[ <f_i psi | f_j psi> ] is PSD
and is linear in the C's; likewise 0 <= E[q(v)^2 |psi_x|^2] <= E[q^2] bounds etc. Time can be treated
by (a) occupation measures / polynomial-in-time test functions on [0, T] (moment-SOS), or (b) a
time-stepping relaxation, or (c) Laplace transform (resolvent) at fixed complex frequency, where the
problem becomes a pure SDP feasibility set for averaged resolvent moments. Choose what works; try at
least two.

Tasks
1. Formulate precisely (variables, constraints, why every constraint is exactly valid in infinite
   volume). Prove that the optimum is a rigorous bound. Implement for R = 0 and R = 3, init A.
2. Evaluate the certified interval [lo, hi] for P_esc on the grid as a function of relaxation level.
   Where is it non-trivial? Compare the certified window with M09 (same hierarchy, Duhamel
   certificate), M04 and M17 (read M17's report only if it exists; do not wait for it).
3. Convergence: width vs level at fixed (W, t); the level and SDP size needed for width 1e-3 at
   t = 1, 2, 4, 8 (measured where possible, extrapolated honestly elsewhere).
4. Numerical rigour: an SDP solver returns floating-point answers. Either round the dual solution to a
   verified certificate (interval / rational arithmetic) for a few representative cells, or state
   clearly that the intervals are `a-posteriori-estimate`, not `rigorous`.
5. Verdict: does positivity + equations of motion beat brute-force truncation? Is there any sign that
   the relaxation captures localisation (bounded escape at long t, strong W) at finite level?

Solvers: install what you need into your own venv (e.g. cvxpy + clarabel/scs, or write a small
custom ADMM); keep problem sizes modest (<= 2 GB, <= 10 min per solve). Read first: M09, M04, M11.
