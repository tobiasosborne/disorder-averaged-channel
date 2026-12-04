# Node map

The final node list. One row per node file `nodes/<id>.tex`. The status column is fixed by the owner
from the referee reports and is not to be changed by a writer. `from` lists the pass-1 inventory blocks
(in `consolidation/inventory/<prefix>.md`) that the node merges.

Groups: A exact expansions of the channel · B localisation certificates at strong disorder ·
C the plateau · D approach to the plateau in time · E the logarithmic time law at strong disorder ·
F fixed disorder: the spatial rate · K the chain ℤ at fixed disorder · H the channel in diamond norm ·
G numerical evidence and the benchmark · O other models · I inputs from the literature.

Sources: e = REPORT.md / REVIEW.md, s = REPORT2 / REVIEW2, f = REPORT3 / REVIEW3, h = REPORT4 / REVIEW4,
l = REPORT5 / REVIEW5, c = REPORT6 / REVIEW6, g = REPORT7 / REVIEW7, k = REPORT8 / REVIEW8,
w = REPORT9 / REVIEW9, b = REPORT10 / REVIEW10, t = REPORT11 / REVIEW11, all in `theory/large_t/`;
x = `theory/REGISTER.md` sections 2 to 6a and `sessions/`; n = `theory/large_t/EXP1.md`; in = literature.
Campaign 3: a = REPORT12 / REVIEW12, m = REPORT13, z = REPORT14, p = REPORT15, u = REPORT16, d = REPORT17,
i = REPORT18, y = REPORT19, v = REPORT20, q = REPORT21 (each with its REVIEW), all in `theory/large_t/`. For these the `from` column names
sections of the report directly; there is no pass-1 inventory.

| id | group | kind | status | from |
|---|---|---|---|---|
| e-saddle | A | formula | accepted | e-ko-bridge-saddle |
| e-cone | A | formula | accepted | e-cone-disintegration, e-euler-trail-count |
| e-count | B | bound | accepted | e-strong-disorder-l1-bound, e-finite-degree-count |
| e-tree | A | formula | accepted | e-tree-current-resummation |
| e-cesaro | B | theorem | accepted | e-cesaro-plateau-count |
| e-square | D | theorem | accepted | e-growing-square-law |
| e-front | D | theorem | accepted | e-weak-disorder-front |
| e-gap | D | theorem | accepted | e-gap-stationary-phase |
| e-split | A | bound | accepted | e-ko-variance-split-bound |
| e-reference | G | numerics | numerics | e-fixed-box-reference |
| e-obstructions | G | obstruction | accepted | e-benchmark-obstructions |
| s-series | C | theorem | accepted | s-plateau-identity, s-graph-integral-formula |
| s-remainder | B | bound | accepted | s-spatial-remainder |
| s-threshold | B | bound | checked | s-saw-threshold |
| s-rate | B | theorem | accepted | s-spatial-rate-bracket, s-relative-rate-asymptotics |
| s-distance | C | theorem | accepted | s-fixed-distance-scaling, s-straight-trimer |
| s-coefficient | C | theorem | accepted | s-axial-coefficient |
| s-cesaro | D | bound | accepted | s-cesaro-rate |
| s-cone | D | bound | accepted | s-simplex-cone-bound, s-cone-corollary |
| s-cofactor | A | formula | accepted | s-bhk-cofactor-and-parts |
| s-energy | B | theorem | accepted | s-energy-resolved-certificate, s-benchmark-atom-bound |
| s-numerics | G | numerics | numerics | s-numerics-finite-square-tables, s-ci-at-21 |
| f-measure | A | formula | accepted | f-cofactor-measure |
| f-expansion | A | theorem | accepted | f-fixed-a-expansion, f-finite-patch-shell |
| f-stationary | A | theorem | accepted | f-stationary-points |
| f-density | C | formula | accepted | f-plateau-density |
| f-gap | D | theorem | accepted | f-small-gap-time-average |
| f-intensity | C | formula | accepted | f-intensity-integral-infinite-volume |
| f-superfield | A | formula | accepted | f-grassmann-superfield |
| f-obstructions | A | obstruction | accepted | f-hard-constraint-obstruction, f-stz-curvature-obstruction |
| f-cut | D | bound | accepted | f-energy-cut-source-response |
| f-target | D | open | open | f-same-band-gap-conjecture |
| h-criterion | B | criterion | accepted | h-signed-fm-criterion |
| h-certificate | B | theorem | checked | h-pivot-certificate |
| h-spatial | B | bound | accepted | h-spatial-decay-pure-point |
| h-bands | B | criterion | accepted | h-tail-band-criterion |
| h-return-lower | C | bound | accepted | h-return-lower-bounds |
| h-floor | C | bound | accepted | h-escape-lower-floor |
| h-return-upper | C | bound | checked | h-return-upper-bounds |
| h-direct | B | bound | accepted | h-direct-spatial-21, h-inverse-rate-bracket |
| h-time | D | bound | accepted | h-time-to-plateau |
| h-obstruction | B | obstruction | accepted | h-obstruction-disorder-8 |
| l-axial | E | theorem | accepted | l-axial-landing-law |
| l-volume | E | formula | accepted | l-cut-volume-identification, l-cut-spline-finite-sum |
| l-two | E | theorem | accepted | l-distance-two-resummed-log, l-distance-two-intermediate-range |
| l-bridge | E | theorem | accepted | l-bridge-probability-rate, l-requested-rate-iterated-limit |
| l-sqrt | E | theorem | accepted | l-sqrt-d-scaling |
| l-conjecture | E | conjecture | conjecture | l-joint-limit-conjecture |
| l-propagation | D | bound | accepted | l-spatial-propagation-bound |
| l-alltime | C | bound | accepted | l-alltime-atomic-bound, l-benchmark-band-certificate, l-energy-cut-and-spatial-certificate |
| l-numerics | G | numerics | numerics | l-owner-check-7x7 |
| c-endpoint | C | formula | checked | c-endpoint-integration, c-numerical-check-3x3 |
| c-resolution | C | bound | accepted | c-resolution-bound, c-commutator-kappa-bound |
| c-plateau | C | bound | accepted | c-plateau-bound-7b, c-samplewise-7b-false |
| c-log | E | theorem | accepted | c-abel-log-law, c-ordinary-window-law |
| c-intensity | E | theorem | accepted | c-intensity-law-weak-limit, c-intermediate-log-intensity-uniform |
| c-mellin | A | formula | accepted | c-mellin-radial-log |
| c-blowup | A | formula | accepted | c-blowup-schur-elimination, c-face-stratification-contact |
| c-open | E | conjecture | conjecture | c-open-calculations |
| g-marked | E | formula | accepted | g-marked-law-identity |
| g-companion | E | criterion | accepted | g-companion-reduction |
| g-path | E | bound | accepted | g-path-plateau-rate |
| g-clt | E | theorem | accepted | g-path-clt-diffusivity |
| g-window | E | theorem | accepted | g-axial-uniform-window |
| g-joint | E | theorem | accepted | g-joint-limit-ratio |
| g-additivity | E | theorem | accepted | g-shortest-path-additivity |
| g-bounds | F | bound | accepted | g-fixed-disorder-bounds |
| g-strip | G | numerics | numerics | g-strip-numerics |
| g-open | E | conjecture | conjecture | g-open-conjectures |
| k-fermi-tail | C | bound | accepted | k-fermi-sea-twist |
| k-fermi-element | C | bound | accepted | k-fermi-element-bound |
| k-plateau | C | bound | accepted | k-atomic-interval-bound, k-plateau-one-over-d |
| k-cut | D | bound | accepted | k-cut-interference-bound, k-cut-interference-rank |
| k-sumrules | D | formula | accepted | k-spectral-identities |
| k-moment | D | criterion | accepted | k-current-moment-law, k-bond-small-gap |
| k-entropy | D | bound | accepted | k-entropy-bounds |
| k-retention | C | bound | accepted | k-shapefree-retention |
| k-weak-tail | B | obstruction | accepted | k-weak-tail-obstruction |
| k-corner | C | formula | accepted | k-corner-response |
| k-two-pivot | B | conjecture | conjecture | k-two-pivot-conjecture |
| w-window | E | theorem | accepted | w-window-theorem |
| w-volume | E | formula | accepted | w-pivot-volume-identity |
| w-congruence | E | lemma | checked | w-congruence-marked-energy |
| w-upper | E | bound | accepted | w-positive-path-upper |
| w-retained | E | theorem | accepted | w-retained-mass-time-test |
| w-crossing | E | theorem | accepted | w-first-crossing |
| w-correction | E | theorem | accepted | w-strict-correction-log-distance |
| w-brackets | F | bound | accepted | w-fixed-disorder-rate-brackets |
| w-gluing | F | criterion | accepted | w-gluing-implication, w-fixed-h-obstructions |
| w-conjectures | F | conjecture | conjecture | w-conjecture-rate-existence, w-conjecture-fixed-h-time-law |
| b-bracket | F | theorem | accepted | b-fixed-disorder-bracket |
| b-inputs | F | lemma | accepted | b-input-lattice-to-patch |
| b-upper | F | bound | accepted | b-box-contraction-upper |
| b-shell | F | lemma | accepted | b-shell-deletion-lower |
| b-walk | F | lemma | checked | b-signed-walk-determinant |
| b-lower | F | bound | accepted | b-lower-assembly |
| b-soft | F | theorem | accepted | b-soft-width-lower-bound, b-c0-necessary-condition |
| b-no-uniform | F | obstruction | accepted | b-fixed-distance-obstruction |
| b-chain | F | formula | accepted | b-isolated-chain-input |
| b-criteria | F | criterion | accepted | b-static-criterion, b-time-criterion, b-rate-existence-criterion |
| b-conjectures | F | conjecture | conjecture | b-conj-static-equivalent, b-conj-rate-exists, b-conj-bridge-time-profile |
| t-rate | F | theorem | accepted | REPORT11 one page, display (2); REVIEW11 rows 1 and G |
| t-kernel | F | theorem | accepted | REPORT11 section 1; REVIEW11 row A |
| t-wall | F | theorem | accepted | REPORT11 section 2, display (3); REVIEW11 row B |
| t-floor | F | bound | accepted | REPORT11 section 3; REVIEW11 row C |
| t-chain | F | bound | accepted | REPORT11 sections 4 and 5; REVIEW11 row D |
| t-summation | F | bound | accepted | REPORT11 section 6; REVIEW11 row E |
| t-windows | F | theorem | accepted | REPORT11 section 7; REVIEW11 rows F |
| t-next | F | conjecture | conjecture | REPORT11 last section "Next theorem and odds" |
| x-ch-series | A | formula | accepted | x-ch-series |
| x-ch-dilation | A | formula | accepted | x-ch-dilation |
| x-ch-laplace | A | formula | accepted | x-ch-laplace-gauss |
| x-ch-anylaw | A | formula | accepted | x-ch-anylaw |
| x-am-strong | A | theorem | accepted | x-am-strong |
| x-pl-planb | A | formula | accepted | x-pl-plan-b |
| x-pl-ko | A | formula | accepted | x-pl-ko-family |
| x-pl-ko-open | A | formula | draft | x-pl-ko-family |
| x-ic-xxz | O | theorem | accepted | x-ic-xxz |
| x-ct-continuum | O | formula | accepted | x-ct-continuum |
| x-td-numerics | G | numerics | numerics | x-td-numerics |
| x-pl-small | G | numerics | numerics | x-pl-small |
| x-bench | G | numerics | numerics | bench.md |
| n-exp1 | G | numerics | numerics | EXP1.md |
| in-ko | I | input | input | Kurecic and Osborne, arXiv:1809.04341: stochastic-integral series for the averaged channel |
| in-fm | I | input | input | fractional-moment method: Aizenman and Molchanov; finite-volume criteria of Aizenman, Schenker, Friedrich, Hundertmark |
| in-averaging | I | input | input | spectral averaging for rank-one perturbations (Simon and Wolff; Kotani) |
| in-wegner | I | input | input | Wegner estimate |
| in-minami | I | input | input | Minami estimate |
| in-rage | I | input | input | Wiener's theorem and the RAGE theorem: time averages and the point spectrum |
| in-bhk | I | input | input | Brydges, van der Hofstad and Koenig: joint density of local times, cofactor form |
| in-range | I | input | input | distribution of the range of the Brownian bridge (Kuiper statistic) and the excursion local limit used with it |
| in-layercake | I | input | input | Stottmeister, arXiv:2609.39814: layer-cake and hockey-stick commutator bounds |
| in-stz | I | input | input | Sabot, Tarres and Zeng: the change of variables used in f-obstructions |

Notes.
- `c-numerical-check-3x3` is an exact identity check and is recorded in the Checks field of `c-endpoint`.
- The register rows PL-14 to PL-17 are the content of the e- and s- nodes; the crosswalk
  `consolidation/CROSSWALK.md` records where every register row went.
- Literature cited only once is cited in the text of the node by author and year; it has no input node.
| a-slab | F | lemma | accepted | REPORT12 section 3 steps ⟨1⟩1 to ⟨1⟩3, displays (4) to (7); REVIEW12 section 1 |
| a-abel-rate | F | theorem | accepted | REPORT12 section 3 (remaining steps), displays (1), (8) to (9a); REVIEW12 section 1 and accepted statement 1 |
| a-width | F | theorem | accepted | REPORT12 section 4, displays (2), (10) to (12); REVIEW12 section 2 and accepted statement 2 |
| a-bracket | F | theorem | accepted | REPORT12 section 5, displays (3), (13) to (15); REVIEW12 section 3 and accepted statement 3 |
| a-obstruction | F | obstruction | accepted | REPORT12 section 7 (the abstract counterexample); REVIEW12 section 4 and accepted statement 4 |
| a-conjecture | F | conjecture | conjecture | REPORT12 summary item 5 and section 8; REVIEW12 section 4 (not proved) |
| p-gap-measure | D | theorem | accepted | REPORT15 result 1, first part (the two-potential spectral averaging; the averaged signed gap measure of a landing is its plateau mass at zero plus an L¹ density); REVIEW15 result 1 with its repairs, accepted statement 1 |
| p-pointwise | D | theorem | accepted | REPORT15 result 1, second part (pointwise convergence of each site population and of the escape from a fixed square, at every disorder); REVIEW15 result 1 with its repairs, accepted statement 1 |
| p-rate | D | theorem | accepted | REPORT15 result 2, displays (6) to (10); REVIEW15 result 2, accepted statement 2 |
| p-window | D | bound | accepted | REPORT15 result 3 (window error, absolute small-gap pair weight, the global L^p bound); REVIEW15 result 3, accepted statement 3 |
| p-single-time | E | theorem | accepted | REPORT15 result 4, display (12); REVIEW15 result 4, accepted statement 4 |
| p-moments | D | criterion | accepted | REPORT15 result 5 in the conditional form the referee accepts (moments (15) determine the measure; under the density hypothesis (13) the stated corrections); REVIEW15 result 5, accepted statement 5 |
| p-open | D | conjecture | conjecture | REPORT15 result 5 as claimed and its section on next steps: the lattice density decomposition (13) and its coefficient; the benchmark small-gap estimate; REVIEW15: not proved |
| u-transfer | K | lemma | accepted | REPORT16 section 3 (the uniform finite-chain transfer bound: marked formula, the operators, the all-energy envelope); REVIEW16 section 1, parts on §3 |
| u-rate | K | theorem | accepted | REPORT16 section 4, displays (1) to (3) and (7): at every fixed h the site, half-line and absolute-correlator rate on ℤ is −log[2Mhλ_max(Γ)]; the small-h expansion; REVIEW16 section 1 with its repairs, eligible statement 1 |
| u-separation | K | theorem | accepted | REPORT16 section 9 item 2 (strict separation of the plateau rate from the Lyapunov exponent); REVIEW16 section 1, part "§9, item 2", eligible statement 1 |
| u-late | K | theorem | accepted | REPORT16 sections 5, 6 (steps 1 to 5) and 6.1: the plateau fraction tends to one above log h + 30 K_h √(d log(d+1)); REVIEW16 section 2 with its repairs, eligible statement 2 |
| u-early | K | theorem | accepted | REPORT16 section 6.2: the plateau fraction tends to zero below c'_h √(d/log(d+1)), with the polynomial floor (16); REVIEW16 section 2, part on §6.2, with its repairs, eligible statement 2 |
| u-crossing | K | theorem | accepted | REPORT16 summary result 2: log(JT_f(d)) = d^{1/2+o(1)} for every fixed fraction, from u-late and u-early; REVIEW16 eligible statement 2 |
| u-riccati | K | formula | accepted | REPORT16 section 7 steps 1 to 4, displays (21), (22): the exact positive Riccati identity and the sufficiency of the moving-width limit; REVIEW16 section 3, eligible statement 3 |
| u-strong | K | theorem | accepted | REPORT16 section 8, display (23): the strong-disorder window on the chain, plateau prefactor, the directional factor of two, the Brownian-bridge profile in the joint window; REVIEW16 section 4 with its repairs, eligible statement 4 |
| u-obstruction | K | obstruction | accepted | REPORT16 section 10 and summary result 5: the square-lattice Schur complement changes links along the segment; the conditional late-time criterion; REVIEW16 section 5, eligible statement 5 |
| u-profile | K | conjecture | conjecture | REPORT16 summary result 3, second part, and section 11: the Brownian-bridge profile on ℤ at fixed disorder, which the referee found NOT PROVED; what is missing |
| u-numerics | G | numerics | numerics | REPORT16 section 9: the sampled crossings on the chain (sampled; reproduced by the referee, REVIEW16 section 5) |
| d-structure | H | theorem | accepted | REPORT17 sections 2 and 3 (norm; existence; the atomic plateau as an entanglement-breaking operation; trace preservation and pure point spectrum; antidegradability, failure of degradability, Kraus rank, fixed observables for σ/J ≥ 11.85; the Choi decay as a bound on the expected sum); REVIEW17 sections 1 and 2 with the repair, accepted statement on the structure |
| d-four-site | H | lemma | accepted | REPORT17 section 4, the uniform four-site estimate; REVIEW17 section 3 |
| d-plateau | H | theorem | accepted | REPORT17 section 4, the plateau in diamond norm: for 0 < h ≤ 2^{−64} within D(h) = o(h) of the mixture of site dephasing and four bond pinchings; leading distance 4√π h on the lattice and √π h max deg on a patch; the bond-coherence law; REVIEW17 section 3, first accepted statement |
| d-windows | H | theorem | accepted | REPORT17 section 5: ordinary windows on growing time scales; convergence in diamond norm at fixed σ/J ≥ 11.85 with (9a); REVIEW17 section 4, second accepted statement |
| d-hopping | H | theorem | accepted | REPORT17 section 6, the fixed-hopping-time channel expansions with coherences and the shrinking-window crossover; REVIEW17 sections 4 and 5, third accepted statement |
| d-constants | H | formula | accepted | REPORT17 section 7: the scalar formula and variational norm for the fixed-hopping-time constants, the finite-torus enclosure, the finite test for strict reference advantage; REVIEW17 section 5, third accepted statement |
| d-composition | H | theorem | accepted | REPORT17 section 6, the composition estimates (microscopic and fixed hopping time), and the plateau idempotence defect within 3D(h) + 64p² of 4√π h; REVIEW17 sections 4 and 6, last accepted statement |
| d-memory | H | theorem | accepted | REPORT17 section 8: the static memory, its dilation and minimality, the first-order convolution equations; REVIEW17 section 6, last accepted statement |
| d-obstructions | H | obstruction | accepted | REPORT17 sections 3.3 and 10: on the clean infinite lattice the windows have zero matrix-element limit and no trace-norm limit; the first-order coefficient of a trace-preserving expansion is trace-annihilating; REVIEW17 section 6, accepted statement on the clean lattice |
| i-multiplet | O | lemma | accepted | REPORT18 sections 2 to 4: the two ways to keep a resonant multiplet, the bounds for the disorder integrals, the unconditional one-sided plateau bounds; REVIEW18 sections 1 and 2 with the repaired localization scope |
| i-pair | O | theorem | accepted | REPORT18 section 5: translation of an adjacent hard-core (XXZ) pair, plateau h²ℓ/√3, window fraction min(1, max(0, τ)), the factor e^{−u²/3} at fixed U/σ; REVIEW18 section 3 with its repair, accepted statement 1 |
| i-hop | O | theorem | accepted | REPORT18 section 6, display (9): the specified hard-core hop, crossover and plateau coefficient; REVIEW18 section 3 with its repair, accepted statement 2 |
| i-boson | O | theorem | accepted | REPORT18 section 6, displays (10), (11): bosonic redistribution, the spectator extension, positivity at order h, failure of a law in the hop distance alone; REVIEW18 section 3 with its repair (the infinite-volume onsite plateau stays conditional), accepted statement 3 |
| i-resonance | O | theorem | accepted | REPORT18 section 7, display (12): the delayed pair resonance at U = σ; REVIEW18 section 3, accepted statement 4 |
| i-memory | O | theorem | accepted | REPORT18 section 8, display (13): positive-density occupation memory (the mean operator-norm bound); REVIEW18 section 4, accepted statement 5, first part (the bulk autocorrelation uses the channel estimates and is in i-channel) |
| i-channel | O | theorem | accepted | REPORT18 section 9, displays (14) to (18): the one-site reduced channel with volume-uniform diamond error o(h), and the bulk autocorrelation 1 − √π h + o(h); REVIEW18 section 4, accepted statements 6 and 5 (second part) |
| i-disjoint | O | theorem | accepted | REPORT18 sections 10 and 11, displays (20), (21): two disjoint hops, the distance-two shell 4h²ℓ/√3, the escape law under localization; REVIEW18 section 3 with its repair, accepted statement 7 |
| m-soft | E | bound | accepted | REPORT13 section 3: the soft reference and the energy-integrated bare upper bound; REVIEW13 section 1 |
| m-geometry | E | lemma | accepted | REPORT13 section 4: two near extrema and the single-companion geometry; REVIEW13 section 2 |
| m-marks | E | theorem | accepted | REPORT13 section 5: from the bare upper bound to actual lattice marks, with the control of small endpoint products; REVIEW13 section 2 with its repair (the contribution of exceptional rows with large endpoint products restored) |
| m-joint | E | theorem | accepted | REPORT13 sections 2 and 6, displays (1) to (3): the joint half-plane law for h → 0, d → ∞, d ≤ ℓ/100 (plateau, bridge-range law, first crossing, the ratio to the hard-step plateau at d = ⌊ℓ/100⌋) with its effective bounds; REVIEW13 section 3, accepted statement 1 |
| m-criteria | E | theorem | accepted | REPORT13 section 6 and summary item 2: the hypotheses of b-criteria verified (isolated-path estimate and restricted bare-integral hypothesis through ℓ^{3/2}; complement mass, bridge coupling and mean absolute companion defect through ℓ/100 on the patch of radius 100(d+1)); REVIEW13 section 3, accepted statement 2 |
| m-fixed | F | bound | accepted | REPORT13 section 7, first part, and summary item 3: at fixed h the fraction is exponentially small through JT = d e^{uℓ}; the two bounds on the half-time; REVIEW13 section 4, accepted statement 3 |
| m-width | F | criterion | accepted | REPORT13 section 7, second part: the column-resolvent identity for the Abel population and the positive-width reduction (convergence of normalised Abel populations at integer multiples of the width implies convergence of the ordinary fraction); REVIEW13 section 4, accepted statement 4 |
| m-numerics | G | numerics | numerics | REPORT13 section 8 and summary item 4: the analytic diagnostics at σ/J = 6 and 2.309 (exact, reproduced by the referee) and the sampled cells (sampled); REVIEW13 section 5 |
| m-open | E | open | open | REPORT13 summary item 2, last sentence, and sections 9 and 10: at distances beyond ℓ/100 the first estimate of b-criteria (a) and the coupling in (b); a fixed-h limiting exponent |
| y-upper | F | bound | accepted | REPORT19 section 3, display (4): the upper bound on the plateau with rate error 20x/(m+2), by products along simple paths in the eliminated part of the box; REVIEW19 section 1 |
| y-abel-lower | F | bound | accepted | REPORT19 section 4, display (8): the Abel lower bound at width η = ½ exp(−10ℓ^{3/2}) with rate error 12x/ℓ; REVIEW19 section 2 |
| y-comparison | F | theorem | accepted | REPORT19 summary item 1, displays (1), (10): the plateau-to-Abel comparison (*) at strong disorder for every ε > E(h), d ≥ d_0; the enclosure of width O((log ℓ)²/ℓ); REVIEW19 sections 1 and 2, accepted statement 1 |
| y-certified | F | theorem | accepted | REPORT19 section 5, displays (11), (12): for 0 < h ≤ 20/237 the coarse comparison; the bound on the half-plane mass at every time by the plateau; equivalence of the all-tolerance Abel comparison, the all-tolerance ordinary-window comparison with horizon linear in d, and r_− = r_+ = r^A_0; REVIEW19 section 3, accepted statement 2 |
| y-order | F | theorem | accepted | REPORT19 sections 5 (last step) and 8: at every h the ordinary-window spatial inverse-rate envelopes tend to r^A_0 when the spatial limit is taken first and the time per step then tends to infinity; REVIEW19 section 3, accepted statement 3 |
| y-isolation | F | obstruction | accepted | REPORT19 section 6, displays (13), (14): the plateau mass carried by levels at least η from every other level decays faster than every spatial exponential; stability of the crowding estimate; REVIEW19 section 4, accepted statement 4 |
| y-quadrature | F | criterion | accepted | REPORT19 section 7, displays (16), (17): the positive quadrature identity and compensated pole and zero lower bound; in the certified range the box expectation test is equivalent to the full comparison, and the lower-tail estimate (17) would suffice; REVIEW19 section 5, accepted statement 5 (a conditional reduction) |
| y-conjecture | F | conjecture | conjecture | REPORT19 summary item 5 and sections 10, 11: the comparison (*) at fixed h for every tolerance, and the lower-tail estimate (17), both NOT PROVED (REVIEW19 results 4 and 5) |
