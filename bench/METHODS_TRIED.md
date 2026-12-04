# What the benchmark actually tried (for the coverage audit)

Benchmark problem: 2D Anderson model on Z^2 (single particle, nearest-neighbour hopping, iid uniform
on-site disorder of width W), disorder-averaged probability P_esc(t) that a particle started on the
centre site is outside a box of half-width R at time t. Grid W in {1,2,4,8,16}, R in {0,3,10},
t from 0.25 to 256 and t = infinity. Each line is one dedicated calculation ("worker").

| id | method family | what was actually computed (sub-methods covered) |
|---|---|---|
| M01 | reference Monte Carlo | exact-locality Chebyshev propagation per disorder sample (no finite-volume error), plain MC average with Hoeffding / empirical-Bernstein confidence intervals; antithetic v -> -v symmetry |
| M02 | exact diagonalisation | full ED of finite boxes (L = 8…24, periodic and Dirichlet), all times and t = infinity via the diagonal ensemble / eigenfunction correlator, finite-size and boundary-condition study, IPR |
| M03 | propagators and spectral route | Chebyshev, Lanczos/Krylov, split-operator (Trotter), Crank–Nicolson/Cayley, RK4; kernel polynomial method (Jackson kernel); Haydock recursion / continued fraction with terminators; Green-function (resolvent) contour route with absorbing/hard-wall boundaries |
| M04 | exact time series | exact disorder-averaged Taylor series in t to order 22–34 by walk enumeration; hopping (locator) expansion to 16–28 hops with exact site integrals; Padé; moment-Chebyshev rearrangement; certified remainders |
| M05 | bare disorder perturbation theory | Dyson/Born series in the potential, orders W^2 and W^4, exact free propagators, rigorous remainder; resummation attempts (cumulant, Padé) |
| M06 | CPA + ladder + Cooperon | single-site coherent potential approximation, conserving ladder (diffuson) vertex, maximally-crossed (Cooperon / weak-localisation) correction, Bethe–Salpeter in (q, omega) -> time; also = exact solution of the free-probability (Neu–Speicher / Wegner N-orbital N->inf) model |
| M07 | kinetic theory | weak-coupling Boltzmann / linear transport equation (van Hove / kinetic limit), Monte-Carlo flights, diffusion approximation, first-passage / box-exit by diffusion |
| M08 | master equations | time-convolutionless (TCL2), Nakajima–Zwanzig (NZ2), cumulant expansions for the averaged channel, diamond-norm truncation bound, positivity violations |
| M09 | augmented space / polynomial chaos | Mookerjee augmented-space formalism = stochastic Galerkin (Legendre chaos) in the disorder variables = ancilla purification (Paredes–Verstraete–Cirac); truncation by degree and distance with rigorous Duhamel certificate; Bernoulli (binary alloy) variant |
| M10 | uncertainty-quantification sampling | plain MC, randomised quasi-MC (Sobol', rank-1 lattice), multilevel MC in box size, control variates, stratification on resonances, Smolyak sparse grids / stochastic collocation, Sobol' sensitivity indices (effective dimension) |
| M11 | rigorous bounds | Lieb–Robinson / path-counting short-time bounds; dynamical localisation via the fractional-moment (Aizenman–Molchanov) method with explicit constants; eigenfunction-correlator bounds; Cesàro/time-averaged lower bounds; Jensen bounds; survey of what multiscale analysis / kinetic-limit theorems give (no explicit constants) |
| M12 | self-consistent theory + scaling | Vollhardt–Wölfle self-consistent theory of localisation (frequency-dependent diffusion coefficient), one-parameter scaling / beta function, transfer-matrix (MacKinnon–Kramer) localisation lengths and finite-size scaling as calibration |
| M13 | supersymmetry / sigma model | exact superintegral for one site, SCBA saddle point, diffusive nonlinear sigma model (unitary/orthogonal class), one-loop weak-localisation correction, renormalisation-group flow of g; (replica and Keldysh sigma models are the same saddle + gradient expansion) |
| M14 | strong-disorder expansions | locator / resonant-pair (Mott) theory, exact dimer, numerical linked-cluster expansion to 4 sites, nested finite squares, forward-scattering-type leading orders, dephased (t = infinity) cluster values |
| M15 | real-time path-integral Monte Carlo | exact disorder-averaged influence functional of local times (forward/backward Feynman–Kac path pair), stochastic sampling of paths, sign problem scaling, reweighting |
| M16 | cavity / Bethe-lattice / typical medium | recursive cavity equations (Abou-Chacra–Anderson–Thouless) on tree and cactus approximants, population dynamics, statistical DMFT, typical-medium theory (TMT) |
| M17 | moment-problem bounds (wave 2) | Chebyshev–Markov–Krein / Gordon bounds on the Fourier transform of the positive gap measure from exact moments; positivity / positive-definiteness constraints; bimeasure SDP for R > 0 |
| M18 | SDP bootstrap (wave 2) | time-domain semidefinite relaxations: equations of motion of the averaged polynomial-chaos hierarchy + positivity (moment-SOS / occupation measures / resolvent form) |
| M19 | extrapolation in time (wave 2) | transfer-tensor method, numerically extracted memory kernels, linear prediction, Padé / Borel–conformal resummation of the exact series, harmonic inversion / matrix pencil / dynamic-mode decomposition |
| M20 | tensor networks / low rank (wave 2) | tensor-train/MPS, tree networks and low-rank / reduced-basis compression of the disorder-enlarged (ancilla) state; entanglement growth across disorder/space cuts |
| M21 | cluster effective medium (wave 2) | molecular CPA, dynamical cluster approximation (DCA), typical-medium DCA, cluster two-particle vertex |
| M22 | infinite-time limit (wave 3) | approach to t = infinity: finite-size scaling of the diagonal ensemble, Mott-resonance asymptotics of the long-time tail, scaling-theory extrapolation |
| M23 | finite-volume localisation criteria (wave 3) | computer-assisted evaluation of the Aizenman–Schenker–Friedrich–Hundertmark fractional-moment criterion at W = 8, 16 for an all-time bound |
| M24 | convex bounds at t = infinity (wave 3) | rigorous Cesàro-averaged (dephased) escape bounds; stationary semidefinite relaxations for the invariant averaged state (steady-state bootstrap, auxiliary-function method); Krein-extension envelopes of the return amplitude |
| M25 | constructive strong disorder (wave 3) | Imbrie-type multiscale Jacobi rotations / flow-equation style per-sample diagonalisation with residual bounds; high-order rooted linked-cluster expansion with series acceleration; forward-scattering approximation |
| M26 | sampling II (wave 3) | betting / e-process confidence intervals, importance and large-deviation sampling of disorder, Rao–Blackwell conditional averaging, landscape-function control variates, compact-domain long-time sampling |
| M27 | influence-functional tensor network (wave 3) | time-direction compression (TEMPO / process tensor / influence matrix) of the exact averaged local-time influence functional; temporal entanglement |
| M28 | series / projection variants (wave 3) | diagrammatic Monte Carlo of the averaged series; renormalised Duhamel expansion with certified stopping rule; correlated projection superoperators; two-time Kadanoff–Baym and GKBA |
| M29 | stochastic-integral representation (wave 3) | Kurečić–Osborne exact Itô-integral representation of the averaged dynamics: completely positive leading approximation, fluctuation corrections, sampled and extended variants, aimed at the hard regime |

Not simulated, analysis only: quantum algorithms (Hamiltonian simulation + amplitude estimation) —
cannot be run at advantage on classical hardware; recorded as "analysed, not simulated".
