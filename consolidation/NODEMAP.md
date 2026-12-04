# Node map

The final node list. One row per node file `nodes/<id>.tex`. The status column is fixed by the owner
from the referee reports and is not to be changed by a writer. `from` lists the pass-1 inventory blocks
(in `consolidation/inventory/<prefix>.md`) that the node merges.

Groups: A exact expansions of the channel · B localisation certificates at strong disorder ·
C the plateau · D approach to the plateau in time · E the logarithmic time law at strong disorder ·
F fixed disorder: the spatial rate · G numerical evidence and the benchmark · O other models ·
I inputs from the literature.

Sources: e = REPORT.md / REVIEW.md, s = REPORT2 / REVIEW2, f = REPORT3 / REVIEW3, h = REPORT4 / REVIEW4,
l = REPORT5 / REVIEW5, c = REPORT6 / REVIEW6, g = REPORT7 / REVIEW7, k = REPORT8 / REVIEW8,
w = REPORT9 / REVIEW9, b = REPORT10 / REVIEW10, t = REPORT11 / REVIEW11, all in `theory/large_t/`;
x = `theory/REGISTER.md` sections 2 to 6a and `sessions/`; n = `theory/large_t/EXP1.md`; in = literature.

| id | group | kind | status | from |
|---|---|---|---|---|
| e-saddle | A | formula | draft | e-ko-bridge-saddle |
| e-cone | A | formula | accepted | e-cone-disintegration, e-euler-trail-count |
| e-count | B | bound | accepted | e-strong-disorder-l1-bound, e-finite-degree-count |
| e-tree | A | formula | accepted | e-tree-current-resummation |
| e-cesaro | B | theorem | accepted | e-cesaro-plateau-count |
| e-square | D | theorem | draft | e-growing-square-law |
| e-front | D | theorem | draft | e-weak-disorder-front |
| e-gap | D | theorem | draft | e-gap-stationary-phase |
| e-split | A | bound | draft | e-ko-variance-split-bound |
| e-reference | G | numerics | numerics | e-fixed-box-reference |
| e-obstructions | G | obstruction | draft | e-benchmark-obstructions |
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
| x-ch-series | A | formula | draft | x-ch-series |
| x-ch-dilation | A | formula | draft | x-ch-dilation |
| x-ch-laplace | A | formula | draft | x-ch-laplace-gauss |
| x-ch-anylaw | A | formula | draft | x-ch-anylaw |
| x-am-strong | A | theorem | draft | x-am-strong |
| x-pl-planb | A | formula | draft | x-pl-plan-b |
| x-pl-ko | A | formula | draft | x-pl-ko-family |
| x-ic-xxz | O | theorem | draft | x-ic-xxz |
| x-ct-continuum | O | formula | draft | x-ct-continuum |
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
