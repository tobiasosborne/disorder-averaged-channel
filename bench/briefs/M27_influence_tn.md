# M27_influence_tn — time-direction compression of the averaged influence functional (TEMPO / process tensor)

Context. The disorder average can be done EXACTLY at the level of the real-time path integral: for a
forward path x^+(.) and a backward path x^-(.) the averaged weight is
    prod_y  phi( tau_y^+ - tau_y^- ),   phi(s) = E[e^{-i s v}] = sin(W s / 2) / (W s / 2)  (uniform),
where tau_y^± is the time the ± path spends on site y (local times). M15 sampled this by Monte Carlo
and hit a sign problem (read `bench/methods/M15_path_mc/REPORT.md`). M20 compresses along disorder /
space cuts. Nobody compressed along the TIME direction, as tensor-network influence-functional
methods do for baths with memory: TEMPO (Strathearn, Kirton, Kilda, Keeling & Lovett, Nat. Commun. 9,
3322 (2018)), process-tensor MPOs (Pollock et al. 2018; Jørgensen & Pollock 2019; Cygorek et al.,
"ACE", Nat. Phys. 2022), influence-matrix approach (Lerose, Sonner & Abanin, PRX 11, 021040 (2021);
Sonner, Lerose & Abanin 2021 on temporal entanglement), and the quasi-static-bath limit. Verify refs.
Static disorder = a bath with INFINITE memory and zero frequency: each site's influence functional
depends only on the accumulated local-time difference s_y = tau_y^+ - tau_y^-, i.e. the "bath state"
of site y is a single real number s_y (a classical counter). That is a very special structure.

Tasks
1. Formulate the discrete-time (Trotter step dt) process tensor: system = particle position (forward
   and backward copies), each site y carries a counter s_y in dt * Z updated when the paths sit on y.
   Show how the single-site influence functional is an MPO in time with bond dimension = number of
   reachable counter values (~ 2 t/dt + 1 before compression), and how compressing it (SVD of the
   kernel phi(s - s'), or a Fourier/quadrature representation phi(s) = int dv p(v) e^{-isv}, which
   turns the bond index into a quadrature over v — i.e. back to sampling/collocation in v!) relates
   TEMPO to M09/M10. State this equivalence precisely: what is the minimal bond dimension for
   accuracy eps at time t and width W (number of resolvable frequencies ~ W t / eps-dependent)?
2. Compute the temporal entanglement / required bond dimension of the single-site influence MPO vs
   t for W in {1, 4, 16} numerically. Then the hard part: the lattice has many sites; the particle
   visits each for a short time. Implement a working scheme for R = 0 (and R = 3 if possible) —
   e.g. influence-matrix with a finite set of "active" sites and light-cone growth — and compute
   P_esc as far in t as the budget allows, with Trotter and truncation errors quantified
   (rigorous where truncation discards known weight; otherwise a-posteriori).
3. Compare against M09 (same information, different compression axis), M15 (same path integral,
   stochastic), and the reference: at equal cost which reaches longer t at 1e-3?
4. Verdict: does time-direction compression buy anything for a static bath, and why / why not? Is
   there a regime (strong disorder, where few sites are visited) in which it wins?

Read first: M15 (essential), M09, M08.
