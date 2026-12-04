# Crosswalk: register rows to nodes

This file records where every row of the working register `theory/REGISTER.md` (CH-1..CH-11, AM-1..AM-12, IC-1..IC-8, CT-1..CT-4, TD-1..TD-6, PL-1..PL-36; 77 rows in all) went in the final node list of `consolidation/NODEMAP.md`. Rows of sections 2 to 6 map to the x- nodes fixed by the owner (x-writer's own files); PL-14 to PL-36 were mapped from the report each row names, using the inventories in `consolidation/inventory/` and the `from` column of NODEMAP. A row with several parts may name several nodes, with the parts given where cheap. `no node` marks a row with no node. Every id used appears in NODEMAP.

| register row | node id(s) | note |
|---|---|---|
| CH-1 | x-ch-series | fixed assignment |
| CH-3 | x-ch-series | fixed assignment |
| CH-4 | x-ch-series | fixed assignment |
| CH-5 | x-ch-series | fixed assignment |
| CH-11 | x-ch-series | fixed assignment |
| CH-2 | x-ch-dilation | fixed assignment |
| CH-8 | x-ch-dilation | fixed assignment |
| CH-10 | x-ch-dilation | fixed assignment |
| CH-7 | x-ch-laplace | fixed assignment |
| CH-9 | x-ch-laplace | fixed assignment |
| CH-6 | x-ch-anylaw | fixed assignment |
| AM-1 | x-am-strong | fixed assignment |
| AM-2 | x-am-strong | fixed assignment |
| AM-3 | x-am-strong | fixed assignment |
| AM-4 | x-am-strong | fixed assignment |
| AM-5 | x-am-strong | fixed assignment |
| AM-6 | x-am-strong | fixed assignment |
| AM-7 | x-am-strong | fixed assignment |
| AM-8 | x-am-strong | fixed assignment |
| AM-9 | x-am-strong | fixed assignment |
| AM-10 | x-am-strong | fixed assignment |
| AM-11 | x-am-strong | fixed assignment |
| AM-12 | x-am-strong | fixed assignment |
| IC-1 | x-ic-xxz | fixed assignment |
| IC-2 | x-ic-xxz | fixed assignment |
| IC-3 | x-ic-xxz | fixed assignment |
| IC-4 | x-ic-xxz | fixed assignment |
| IC-5 | x-ic-xxz | fixed assignment |
| IC-6 | x-ic-xxz | fixed assignment |
| IC-7 | x-ic-xxz | fixed assignment |
| IC-8 | x-ic-xxz | fixed assignment |
| CT-1 | x-ct-continuum | fixed assignment |
| CT-2 | x-ct-continuum | fixed assignment |
| CT-3 | x-ct-continuum | fixed assignment |
| CT-4 | x-ct-continuum | fixed assignment |
| TD-1 | x-td-numerics | fixed assignment |
| TD-2 | x-td-numerics | fixed assignment |
| TD-3 | x-td-numerics | fixed assignment |
| TD-4 | x-td-numerics | fixed assignment |
| TD-5 | x-td-numerics | fixed assignment |
| TD-6 | x-td-numerics | fixed assignment |
| PL-1 | x-pl-small | fixed assignment; dimer, tiny-system work (user objected to tiny-system asymptotics) |
| PL-4 | x-pl-small | fixed assignment; sampled numerics only |
| PL-2 | x-pl-planb | fixed assignment; Plan B sketch |
| PL-3 | x-pl-planb | fixed assignment; Plan B sketch |
| PL-5 | x-pl-planb | fixed assignment; Plan B sketch |
| PL-6 | x-pl-planb | fixed assignment; Plan B sketch |
| PL-7 | x-pl-ko | fixed assignment |
| PL-8 | x-pl-ko | fixed assignment; numerics only |
| PL-9 | x-pl-ko | partly conjecture; superseded by PL-11 (no logarithm in the static diffusion constant); node carries it as such |
| PL-10 | x-pl-ko | fixed assignment |
| PL-11 | x-pl-ko | fixed assignment |
| PL-12 | x-pl-ko | fixed assignment |
| PL-13 | x-pl-ko | fixed assignment |
| PL-14 | e-saddle, e-cone, e-count, e-cesaro, e-obstructions | (i) shifted bridge saddle -> e-saddle; (ii) power counting and (iii) BEST/Euler-trail count with cone moments -> e-cone; (iv) claimed theorem, sigma >= 21J and finite-degree sigma >= 12J version -> e-count; Cesaro statement of REPORT s8.3 -> e-cesaro; failure at sigma = 2.309 and unevaluated limit -> e-obstructions. Refereed (REVIEW.md) for claim (3), finite-degree version and s8.3 only; the e-saddle numerical block was not reviewed (e-saddle is draft) |
| PL-15 | e-tree, e-cesaro | skeleton resummation (trees, Bessel edge currents) -> e-tree; the sigma >= 12J Cesaro/plateau statement without exchange of limits (REPORT s8.3) -> e-cesaro; the missing time-uniform bound over supports is recorded in e-obstructions |
| PL-16 | e-square, e-front, e-gap, e-reference | (a) box far outside the front, F(delta) -> e-square; (b) Airy front, vanishing disorder -> e-front; (c) stationary points of eigenvalue gaps -> e-gap; (d) Gaussian reference data at sigma = 2.309, R = 10 -> e-reference. All four are draft or numerics nodes; no referee statement in the register for PL-16 |
| PL-17 | in-bhk, s-cofactor | BHK identity is the input node in-bhk; its use as cofactor/last-exit-tree form with continuation to imaginary rates -> s-cofactor (REPORT2 s6 relation to local-time work). The tree/BEST reading of the expansion feeds e-cone and e-tree. REPORT3's cofactor measure is PL-21 (f-measure) |
| PL-18 | s-series, s-remainder, s-threshold, s-cesaro, s-cone, s-numerics | Wiener/Moebius series and closed form eq (3) -> s-series; remainder eq (6) -> s-remainder; 17.40 threshold and SAW bound -> s-threshold; corollary eq (15) rate log^{13/2}(sigma T)/(sigma T) -> s-cesaro (and the cone bound eq (16) behind it -> s-cone); tables -> s-numerics. Not in this row: REPORT2 s4 rate bracket (s-rate) is carried by no PL row |
| PL-19 | s-distance, s-coefficient | fixed-distance scaling P_R(infinity) = 4 C_d h^d log^{d-1}(1/h) -> s-distance (with the straight-trimer weight); explicit axial coefficient C_d and the neighbour and return expansions -> s-coefficient. Literature comparison (Cuevas-Kravtsov, Schenker) is cited in the nodes' text, not a separate node |
| PL-20 | s-numerics, s-energy | reference tables and owner 47x47 run -> s-numerics (the owner 47x47 run is recorded in the register row only, not in an inventory block); certified bound Pi_0 > 1.8e-71 from the energy tails, eq (17) -> s-energy. Central band open |
| PL-21 | f-measure, f-superfield | (a) residence-measure formula (cofactor of diag d/dl - B) and (b) p_t formula -> f-measure; (c) superfield form -> f-superfield |
| PL-22 | f-obstructions, in-stz | (a) no autonomous constrained model and (b)-(c) Sabot-Tarres-Zeng map and non-log-concavity -> f-obstructions (STZ change of variables is input in-stz); (d) no lowering of 21J/12J is a non-result and has no node. Row notes that nonexistence of every autonomous model is UNPROVED |
| PL-23 | f-cut, f-target | source-response bound across an energy cut and its consequences -> f-cut; the open part (small gaps on the same side of every cut, eq (23)) -> f-target. The improved Cesaro rate from combining with PL-18 is stated in f-cut / s-cesaro; later improved by PL-32(a) (k-cut) |
| PL-24 | f-expansion, f-density, f-gap, f-stationary | (a) large sigma t at fixed a=Jt, L(a) -> f-expansion (f-finite-patch-shell is merged into it); (b) plateau as positive measure w(l) -> f-density; (c) small-gap time average, E[1/delta_min] < infinity -> f-gap; referee's correction of REPORT3 s4.2 on coincident rays concerns f-stationary. f-intensity (REPORT3 s7, infinite-volume intensity integral) has no PL statement beyond PL-28(d) |
| PL-25 | l-numerics | owner conjecture, derived in PL-26, so it has no node of its own; its 7x7 numerical check -> l-numerics; the proved law -> l-axial, l-volume, l-two |
| PL-26 | l-axial, l-volume, l-two, l-bridge, l-sqrt, l-conjecture, l-numerics | axial landing law (factor two, error l^{-1/8}) -> l-axial; cut volume and spline C_d(t) with tables -> l-volume; distance-two log law and H(a) -> l-two; bridge/rate I(alpha), iterated limit -> l-bridge; sqrt d scaling at xi*l*sqrt(d) -> l-sqrt; joint limit in d and h not proved -> l-conjecture; owner 7x7 check -> l-numerics. Referee's repairable omission (apply the same remainder estimate to farther axial sites for the escape) is a statement-level repair in l-axial |
| PL-27 | l-propagation, l-alltime | sample-wise finite-speed bound U_d(JT) -> l-propagation; all-time bound 1 - Pi_o/2 and benchmark values -> l-alltime |
| PL-28 | c-blowup, c-mellin, c-intensity | (a) blown-up form and Green-function identification and (b) exact Schur elimination -> c-blowup (its face-stratification part is merged there); (c) radial dR/R logarithm -> c-mellin; (d) weak limit on finite patch and (e) uniform intermediate log intensity -> c-intensity. Referee found wrong: upper detuning cut-off explanation, half-plane of advanced energy, two equation references (not carried as results) |
| PL-29 | c-resolution, c-plateau, c-log | I_eta(E) bound and kappa <= 2h/d commutator bound -> c-resolution (incl. c-commutator-kappa-bound); Pi_xo bound (7b), averaged infinite-lattice only, sample-wise version false -> c-plateau; independent derivation of P_1(T) ~ (4/sqrt3) h^2 log min{JT,1/h} -> c-log |
| PL-30 | h-criterion, h-certificate, h-bands, h-spatial, h-return-lower, h-floor, h-return-upper, h-direct, h-time, h-obstruction | (a) lowering 17.40 -> 11.85: criterion -> h-criterion, finite-sum verification at s = 6/7 -> h-certificate, spatial decay remainder -> h-spatial; (b) intervals for P_10 and Pi_0 -> h-return-lower, h-floor, h-return-upper; spectral tails from 3.46 sigma -> h-bands; (c) rate bracket at 21 -> h-direct; (d) explicit T(eps,sigma,R) -> h-time; (e) obstruction at sigma/J = 8 -> h-obstruction |
| PL-31 | g-joint, g-window, g-additivity, g-bounds, g-strip, g-open | (a) joint limit and F(sqrt3 xi/2) -> g-joint, with the uniform window -> g-window; (b) shapes and shortest-path additivity -> g-additivity; (c) first-crossing bounds at fixed h -> g-bounds; (d) strip numerics -> g-strip; unproved s7 conjectures -> g-open. Proof machinery g-marked, g-companion, g-path, g-clt is not stated in the row. The h <= 1/11.85 extension remark is a repair of g-bounds only |
| PL-32 | k-cut, k-fermi-tail, k-fermi-element, k-plateau, k-sumrules, k-moment, k-entropy, k-retention, k-weak-tail, k-corner | (a) cross-cut interference -> k-cut; (b) Fermi twist 1/r tail -> k-fermi-tail, pointwise E|P(x,o)|^2 -> k-fermi-element; (c) Pi_xo O(1/d) -> k-plateau; (d) corrected O1-O4 -> k-sumrules; (e) transport criterion and one-bond estimate -> k-moment; (f) entropy -> k-entropy; (g) shape-free retention -> k-retention; (h) scalar weak-tail obstruction -> k-weak-tail; (i) Hessian identity and corner response -> k-corner. k-two-pivot (conjecture, REPORT8) is not stated in the row |
| PL-33 | n-exp1 | open owner conjecture / target: the fixed-disorder growing-region law has no node of its own (it is the target of w-conjectures, b-conjectures, t-next); the sol sampling experiment named in the row -> n-exp1. First push is PL-34, second push is PL-35 |
| PL-34 | w-window, w-volume, w-congruence, w-upper, w-retained, w-crossing, w-correction, w-brackets, w-gluing, w-conjectures | (a) joint law on wider window -> w-window with its proof pieces w-volume, w-congruence (triangular congruence), w-upper, w-retained (time test), and crossing time -> w-crossing; (b) failure of unmodified plateau equivalent -> w-correction; (c) fixed-h two-sided rate brackets -> w-brackets; (d) gluing implication and fixed-h obstructions -> w-gluing; author's odds / open items -> w-conjectures |
| PL-35 | b-bracket, b-inputs, b-upper, b-shell, b-walk, b-lower, b-soft, b-no-uniform, b-chain, b-criteria, b-conjectures | (a) sharp base theorem -> b-bracket, with inputs b-inputs, upper side b-upper, lower side b-shell, b-walk, b-lower; (b) one-sided polynomial-window equivalent and c_0 >= (log2-gamma)/2 -> b-soft; (c) no uniform A(h) d^-2 lambda^d equivalent -> b-no-uniform; (d) missing estimates (12)-(14) -> b-criteria; isolated chain lemma -> b-chain; odds and open items -> b-conjectures |
| PL-36 | t-rate, t-kernel, t-wall, t-floor, t-chain, t-summation, t-windows, t-next, n-exp1 | owner conjecture, proved for strong disorder in REPORT11: statement -> t-rate; kernel rho(tau) -> t-kernel; wall, floor, chain, summation, windows -> t-wall, t-floor, t-chain, t-summation, t-windows; open items (single rate at fixed disorder, instantaneous lower bound) -> t-next; unrelated EXP1 sampled experiment -> n-exp1. The owner numerical table of kappa (owner_check11) has no node of its own |
