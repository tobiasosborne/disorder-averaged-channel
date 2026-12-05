# Corrections made by the owner after the ledger passes

Each block names a part of the ledger and a phrase that identifies one row of it (a substring of the
row's first cell; a phrase of the form `A :: B` needs `A` in the first cell and `B` in the second). The row was written against the sentence quoted in it; the owner then changed the
sentence. `present` is the sentence as it now stands, `support` and `status` are the owner's, and no
agent has re-read the present sentence unless the block says so. `tools/ledger.py` reads this file.

## A | one research session
present: "This volume collects what the work of one day, 4 December 2026, established about that channel"
support: dates of the files in `theory/large_t/` and `sessions/`; `paper/sources.tex` ("ran on 4 December 2026")
status: project record

## A | A square is
present: "A square is a statement taken from the literature and not proved here."
support: `dag.md`: the ten results of status `input` are the `in-*` nodes
status: project record

## A | verification holds from
present: "The scalar fractional-moment verification of h-certificate holds from sigma/J = 11.85 and cannot be carried out at 8 with the exponent s = 6/7 (h-obstruction)"
support: `h-certificate` statement; `h-obstruction` statement and its Scope remark ("not a necessity theorem")
status: refereed, recomputed (h-certificate); refereed (h-obstruction)

## A | supersymmetric and convexity
present: "Two devices that work for related models fail in the form tried: the reduction to a normalised superfield with a hard constraint, and log-concavity of the density of the plateau in pinned logarithmic coordinates, which fails at the benchmark on an open square of nine by nine sites (f-obstructions). No general impossibility is claimed."
support: `f-obstructions` Part I; Part II (g), `nodes/f-obstructions.tex:70-71`; Scope remark, `:185-186` ("other coordinates, marginals and adapted inequalities remain open")
status: refereed

## A | Every result is one numbered
present: "Every result is one numbered item with a status mark, a line saying which report it comes from, what the referee said and what was computed, and a statement; a result that is proved also has a proof in numbered steps."
support: the node files; 28 of 132 have no proof environment (ledger part A)
status: project record

## A | region that grows with time
present: "For a region that grows with time and holds the particle with fixed probability, the only refereed bound is the ballistic upper bound on its radius (k-moment); a draft treats a growing square (e-square), and no lower bound on the radius is proved."
support: `k-moment` (b), `nodes/k-moment.tex:17`; `e-square` (draft); "no lower bound is proved" is a statement of absence, checked by search of `dag.md` only
status: refereed (k-moment); draft (e-square); owner's reading (the absence)

## A | have not been read
present: "The results marked as drafts have not been refereed, or were read by the referee only in part. They are ..." (list unchanged)
support: `CLAUDE.md`, definition of `draft`; `dag.md`, row `e-obstructions` ("not refereed (REVIEW line 3 consistent with thresholds)")
status: project record

## B | 17.40 in ... s-rate
present: rail: "the earlier threshold 17.40: s-threshold with the bound of s-rate"
support: `s-threshold` (b) (17.40 suffices for the hypothesis of `s-remainder` (b)); `s-rate` (1), the bound in that range; `s-cesaro` Scope remark ("for instance sigma/J >= 17.40 by s-threshold")
status: refereed, recomputed (s-threshold); refereed (s-rate)

## B | cannot reach
present: rail: "the verification cannot be carried out at sigma/J = 8 with s = 6/7: h-obstruction"
support: `h-obstruction` statement
status: refereed

## B | tau fixed
present: rail: "h -> 0; d and tau fixed; at d = 2 also JT -> infinity with h"
support: `l-axial` (a); `c-log` (f)
status: refereed

## B | closed form evaluated
present: caption of figure 2: "from the top eigenvalue of the height kernel on a grid (computed without disorder; an illustration, not a certified value)"
support: `tools/figdata.py` (power iteration on a midpoint grid); `paper/data/kappa.dat`
status: project record

## B | rate of spatial decay
present: caption of figure 2: "By the sixth statement the lower and upper limits of the rate of spatial decay of the window average at JT = d h^{-tau} are within ell^{-1/64} of -log base + kappa(tau), for ell above the threshold stated there."
support: `t-rate` (a)
status: refereed

## B | first inequality
present: "At d = floor(ell/100) the first term is not small: liminf_{h->0} Q_d(infty)/U_d > 1.0004"
support: `w-correction` statement
status: refereed

## B | rerun by the referee
present: "The certificate is a finite computation in exact arithmetic, which the referee reran (a check recorded in h-certificate); no sampling enters."
support: `h-certificate`, proof and Check remark
status: refereed, recomputed

## B | Pi_xo=O_h(1/d), with the explicit bound
present: "(b) For a site x at distance d = |x-o|_inf from the origin, Pi_xo = O_h(1/d). The explicit bound is in k-plateau; it is proved there under an estimate for the tails of the band, which s-energy supplies at every disorder."
support: `k-plateau` (b), `nodes/k-plateau.tex:13-17`; `s-energy` (c)
status: refereed

## B | "The largest experiment"
present: "The experiment of n-exp1 diagonalised 1,816 independent Gaussian fields ..."
support: `n-exp1` statement (a)
status: sampled

## C | list of references resting
present: the list in the opening paragraph of the Related work now also names `bertolotti2005` and `somoza2007`
support: `paper/references.tex`: every cited key tagged "search result only", "secondary source" or "from memory" is in the list (recomputed by script)
status: project record

## C | pages read
present: unchanged sentence; the bibliography entry now reads "[pages 1 to 8 of 14 read]" and the opening paragraph says so
support: `nodes/in-ko.tex:3` (provenance: pages 1--8 read from the local PDF, pages 9--14 not read)
status: literature (pages 1 to 8 of 14 read)

## C | compared sentence by sentence
present: "... and corrected where it said more than a node says. The corrected prose, and the summary, were then read again by five agents, which wrote the ledger; what they found was corrected in turn."
support: `consolidation/claims/{A,B,C}.md`; `paper/ledger/{A,B,C,C1,D}.md`; `paper/ledger/corrections.md`
status: project record

## D | carried by the eigenvectors
present: R1: "... converges as T -> infinity to a plateau P_R(infty), equal to one minus the weight that the eigenvectors of H give to the sites of the square."
support: `s-series` (a), display (1): P_R(infty) = 1 - sum_{x in B_R} Pi_xo
status: refereed

## D | At distance two
present: R3: "At distance two, whenever h -> 0 and JT -> infinity, the window-averaged escape is asymptotic to (4/sqrt3) h^2 log min{JT, 1/h}."
support: `c-log` (f); `l-two`
status: refereed

## D | R4, "Uniformly
present: R4: "Uniformly for h <= exp(-e^{10000}), 2 <= d <= ell^{1/1000} and 0 <= log(JT)/ell <= d, the half-plane plateau and its window averages agree with explicit expressions up to an error ell^{-1/20} relative to the explicit plateau."
support: `w-window` (1)
status: refereed

## D | R6, "Under a still smaller
present: R6: "Fix 0 < u < v. Under a still smaller threshold on h, which depends on u and v, for every u <= tau <= v the same two limits ... (This tau is log(JT/d)/ell; it differs from the tau of R3 by log d/ell.)"
support: `t-rate` (1), (a)
status: refereed

## D | interference between
present: R7: "the expected absolute value of the interference between the parts of the spectrum below and above a fixed energy, in the window average of a real projection, is at most (w/2T)[2+log(T/w)] for T >= w = M/sigma"
support: `k-cut` (a), display (1)
status: refereed

## D | "The asymptotic results R1 and R3 to R6
present: "R1 and R3 are limits as h -> 0 with no explicit range of h; R4 to R6 hold for h <= exp(-e^{10000}) or smaller, far beyond any disorder that can be simulated."
support: `s-coefficient`, `l-axial` (limits); `w-window`, `b-bracket`, `t-rate` (thresholds)
status: refereed; "far beyond any disorder that can be simulated" is the owner's reading

## D | "R1 and R3 ... hold at disorder
present: see the row above
support: see the row above
status: refereed; owner's reading

## D | decays faster
present: "at the window JT = d h^{-tau} the rate is the same leading term plus an explicit excess kappa(tau) > 0, which decreases as tau grows."
support: `t-rate` (a), (c); `t-kernel` (b) (lambda strictly increasing)
status: refereed

## D | far from sharp
present: "The bounds R7 hold without restriction. They do not narrow the proved interval for the plateau at the benchmark."
support: `k-plateau` Scope remark, `nodes/k-plateau.tex:46` ("no new interval for the benchmark escape plateau")
status: refereed (a remark)

## D | Seven routes
present: "Seven routes are recorded as closed, each with its ground (a refereed result for some; an unrefereed list of obstructions for the first; a rule of the project for the last two): ..."
support: `paper/open.tex`, "Routes that were closed"; `e-obstructions` (draft); `CLAUDE.md` rules 4 and 5
status: project record

## D | "the strong-disorder expansions at the benchmark"
present: see the row "Seven routes"
support: `e-obstructions`
status: draft

## D | LEDGER.md
present: unchanged; the file now exists
support: `paper/LEDGER.md`
status: project record

## D | Fixed disorder. If
present: "If h is fixed and d -> infinity the previous arguments do not apply: the losses of the method grow with d against a fixed gain, and the detours from the straight path multiply."
support: `w-gluing` (b) (i), (iii): limits of the method, not theorems about the model
status: refereed (a statement about the method)

## C1 | obeys a central limit theorem (g-clt)
present: "at energy zero and fixed h the total log-amplitude of its transfer ensemble, before the weight of the path law is applied, obeys a central limit theorem (g-clt)"
support: `g-clt` statement, `nodes/g-clt.tex:5`, `:9`, part (c)
status: refereed

## C1 | they were the starting point" (exactness)
present: "The word expansion, the density of residence times and the resummation into trees are exact; the expansion in powers of 1/(sigma t) holds for fixed words, with a remainder of order (sigma t)^{-2}."
support: `e-cone` (a), (b), (c) display (4); `f-measure`; `e-tree`; `f-expansion`
status: refereed

## C1 | same sentence, "they were the starting point"
present: the clause is deleted
support: none needed
status: project record

## C1 | At strong disorder its leading term is the integral over the pivots
present: "At strong disorder its order is h^d ell^{d-1}, with the four axial landings dominating (s-distance), and its leading coefficient is the integral over the pivots of the straight path described in the introduction (s-coefficient)."
support: `s-distance` statement and `nodes/s-distance.tex:31`; `s-coefficient` (1)
status: refereed

## C1 | Making the statement uniform in d
present: "The statements at fixed distance are not uniform in d. The seventh and ninth reports treat what lies off the straight path."
support: `l-axial` (error O_{d,tau}); provenance lines of the `g-*` nodes (REPORT7) and `w-*` nodes (REPORT9)
status: refereed; project record

## C1 | same (w-crossing)
present: "the plateau and the window average agree with their leading forms up to a relative error ell^{-1/20} (w-window), the time at which a fixed fraction is reached has the limit stated in w-crossing"
support: `w-window` (1); `w-crossing` statement (a limit, no error term)
status: refereed

## C1 | same (t-kernel)
present: dictionary: "The nodes t-rate, t-windows, t-floor, t-chain and t-summation state their window; t-kernel and t-wall are results on the kernel alone."
support: the units lines and statements of the seven `t-*` nodes (ledger part C1)
status: refereed

## C1 | same (t-wall)
present: see the row above
support: see the row above
status: refereed

## C1 | and b-inputs (a)
present: dictionary: "It is the one-site step in the proof of s-remainder (a), with a complex shift. b-inputs (a) uses a one-site bound at real energy with the cruder constant 1+2M/(1-s), and k-weak-tail (a) states one for complex shifts with the constant (2M)^s/(1-s). The bound with the sharp constant c_s is not stated as a separate lemma."
support: `s-remainder` proof of (a); `b-inputs` (a), `nodes/b-inputs.tex:7`; `k-weak-tail` (a)
status: refereed

## C1 | no node states it as a separate lemma
present: see the row above
support: see the row above
status: refereed

## C1 | used without a proof in this project
present: dictionary: "A statement taken from the literature, in the form in which the project uses it. Where a node proves the statement itself, the input says so. Each input says how far its source was checked."
support: Scope remarks of `in-fm` (`nodes/in-fm.tex:21`) and `in-minami` (`:15`)
status: project record

## C1 | a resolvent entry in x-td-numerics
present: dictionary: "an amplitude of the free propagator in x-td-numerics"
support: `nodes/x-td-numerics.tex:7` ("G_y(s) = <y| e^{iJAs} |o>, F = G_o")
status: sampled (the node); project record (the use of the letter)

## C1 | a gap function in the proof of b-bracket
present: dictionary: "a gap function in the remark Check of b-bracket"
support: `nodes/b-bracket.tex:45`
status: project record

## E | rail Not proved: "any rate of convergence
present: rail of the headline on the chain: "Proved in: … rates beyond an explicit onset: cr-abel, cr-ordinary, cr-uniform, cr-scale"; "Not proved: an onset of practical size, a power rate for the profile itself, the first correction: cr-open, cr-conditional, cf-shift; strips and the square lattice: ch-open, u-obstruction"
support: `cr-abel` (a), (b); `cr-ordinary` (a), (b); `cr-uniform`; `cr-scale`; `cr-open`; `cr-conditional` (hypothesis (O) not proved); `cf-shift` (conjecture); `ch-open`; `u-obstruction`
status: refereed; refereed, recomputed (`cr-scale`); open; conjecture

## E | (same sentence) "the second instructed to look for an error"
present: unchanged: "the second instructed to look for an error"
support: `theory/large_t/CAMPAIGN3.md`, entry "REVIEW27b landed (second referee of REPORT27, instructed to look for the error)"; `theory/large_t/REVIEW27b.md` ("A falsification attempt and a grid defect"). The task text given to the referee is in the session record, not in a brief file.
status: project record

## E | and the report confirms every statement of this headline
present: "and the report confirms the statements (a) to (e) of the profile (ch-profile) after these corrections."
support: `theory/large_t/REVIEW_T3.md` item A10; `reviews/ch-profile.md`, section on REVIEW_T3
status: project record

## E | the joining estimate with a loss e^{-C n^alpha} follows from two estimates
present: "the joining estimate with a loss e^{-Cn^α} follows from two estimates under the law weighted by the distant marks, a lower bound for the weighted mass and a bound for a relative entropy on at most three sites together with a logarithmic moment of a local Schur matrix, which are not proved (jc-coupling)"
support: `jc-coupling` (c): the two hypotheses of its display for (4.3) of the report, Z ≥ e^{−𝖠n^α}∫_I q_n^b and 16 D_loc + 3 E_μ log(1+‖K‖) ≤ 𝖡 n^α
status: refereed (a conditional implication; the hypotheses are not proved)

## E | (same sentence) the numbers are "the fractions" compared with limits
present: "give, at the two ordinates where the limits are 0.022 and 0.5, the Abel fractions at the width (h/2)e^{-ξ s_h √d}: 0.29 and 0.79 at d=48, …"
support: `cf-profile` (a) (definition of the Abel fraction A_d(ξ)) and Table 1
status: sampled (deterministic floating point without certificate)

## F | this gives \mu_SAW\alpha_*>1 wit
present: "the constant edge weight α_* is at least 2MhK_0(h²) and, by iterated centred pivots, at least a larger explicit bound (z-obstruction (b)), and at each of σ/J = 2.309, 4, 6, 8, 10, 10.1 the latter gives μ_SAW α_* > 1 with the proved bound μ_SAW ≥ 2.544"
support: `z-obstruction` (b), display (1), and the table in (d): "2.544 · right side of (1) with N = 2048 ≥ 1.988883, 1.649855, 1.353222, 1.152162, 1.007798"; at σ/J = 10.1 at least 1.001636. The sentence as first written attributed the conclusion to the one-step bound, with which the product is below one at σ/J = 10: it was wrong, and the ledger agent found it.
status: refereed

## F | and the density in energy of the Abel average at width
present: "conditionally on all potentials other than those of the two ports, the density in energy of the Abel average at width η of the population at the landing site is π w_z c_z²/√(c_z²+η²) with a weight 0 ≤ w_z ≤ M² (tp-abel)"
support: `tp-abel`, setting ("all statements are conditional on all other potentials") and (a)
status: refereed

## F | capacity, (f) :: a filter on that row
present: "the receiver projects the output onto that row and two clean modes, and after a filter on the reference the hashing protocol gives the rate"
support: `qc-distillable` (b), (d), (e) and the proof step that defines the filter on the reference
status: refereed

## F | The constants are not uniform in the width, except
present: "The constants are not uniform in the width, except for the elementary floor of the plateau, which does not depend on the width at any h > 0 (q-confinement), for the confinement bounds at 0 < h ≤ 20/237, …"
support: `q-confinement` (c), display (4), and the remark Uniformity
status: refereed


## G | The seven groups, and the line of argument through them
present: heading "The nine groups, and the line of argument through them"
support: `dag.md`: the groups A to L of the record, of which the route section names nine with results (the count in the heading was the first edition's)
status: project record

## G | The two groups added by the third campaign
present: "The three groups added by the third campaign, on the chain and strips, on the channel in diamond norm and on every dimension, and its additions to the other groups, are described in the last section of this division"
support: `consolidation/NODEMAP.md`, groups K (chain and strips), H (the channel) and L (every dimension)
status: project record

## G | where it is shown equivalent to the existence of the pla
present: "where it is shown equivalent to the existence of the plateau rate together with its equality to the Abel rate at zero width (y-certified, y-order)"
support: `y-certified` (d4): the three statements (i) to (iii), the last being r_- = r_+ = r_0^A
status: refereed

## G | the hypotheses of b-criteria are verified in that range
present: "the result is m-joint, and the static and the time hypotheses of b-criteria (a), (b) are verified in that range (m-criteria)"
support: `m-criteria` (a1), (a2), (b); the hypothesis (3) of the rate criterion `b-criteria` (c) is not verified (`m-open` (c))
status: refereed

## G | a floor for the escape from the exact second-order expansion
present: "a floor for the escape from a comparison of columns combined with an average over the potential at the root (z-floor)"
support: `z-floor` (d), obtained by signed column substitution and spectral averaging at the root (`in-averaging`). The words "exact second-order expansion" were the owner's and are in neither the node nor REPORT14.
status: refereed

## G | discrimination of two channels (j-discri
present: "and discrimination of two launch sites at the plateau (j-discrimination)"
support: `j-discrimination`, title and statement: two launch sites through the one plateau channel
status: refereed

## G | two-way assisted capacity is positive at every finite time
present: "the two-way assisted capacity is positive at every finite time (qc-row, qc-distillable) and, for σ/J ≥ 11.85, tends to zero (qc-upper; an auxiliary channel in qc-conditioned)"
support: `qc-distillable` (positivity, every J, σ > 0); `qc-upper` (0 < h ≤ 1/11.85); `qc-conditioned` concerns auxiliary conditioned channels and their erasure completions and supports neither half
status: refereed

## G | the coherent information of one use is negative at late times for inputs
present: "the coherent information of one use is negative at late times, from a time that depends on how mixed the input is, for each input that is mixed on a bond, at very strong disorder (qc-mixed)"
support: `qc-mixed`: 0 < h ≤ 2^{-512}, I_c ≤ −r h ℓ/8 for s ≥ s_mix(r); not uniform over inputs
status: refereed

## G | reproduced its fourteen endpoints with an independent pr
present: "The referee replayed the certificate with the author's scripts and reproduced its fourteen endpoints with an independent scalar program, written with exact fractions and integer square roots, which is why the result is recorded as checked"
support: `ft-enclosure`, provenance and remark Check; REVIEW30 says "independent scalar implementation"
status: refereed, recomputed

## H | 4 :: The weakest sufficient estimate found so far
present: "An integrated joining estimate for two and three copies of one length at a common energy, with a loss e^{-C√n}, for ℓ ≥ 10^7, suffices (sr-criterion; a pointwise form, sr-pointwise) … The weakest hypothesis found is a loss e^{-U(n)} whose dyadic sum 𝒟(k) tends to zero, for instance e^{-Cn^α} with α<1 (jc-criterion)"
support: `sr-criterion`; `jc-criterion`, hypothesis (2) with display (1) and part (b); `jc-open` item (1)
status: refereed (conditional implications; the hypotheses are not proved)

## H | 11 :: accepted after repair
present: "was refereed in the third campaign and accepted, all but one after repair (x-ch-anylaw with clarifications only; x-pl-ko after it was split); the record of each says what changed"
support: `reviews/x-ch-anylaw.md`; `consolidation/STATUS_CHANGES.md` (rows of 2026-12-04 for x-pl-ko); `REVIEW_D1.md` to `REVIEW_D3.md`
status: project record

## H | Closed 1 :: a draft
present: "The first report records (e-obstructions) that the bound for its cone expansion needs σ/J ≥ 21, …"
support: `dag.md`, row e-obstructions: accepted (`REVIEW_D3.md`)
status: refereed

## H | ibid. :: Two further referee reports
present: "Five further referee reports concern steps that the transcribers had supplied or that the audits could not settle: REVIEW26b.md for qc, REVIEW_T3.md for ch, sr and cu, REVIEW_T4.md for qa, cw, ft and tp, REVIEW_T5a.md for jc and cr, and REVIEW_T5b.md for cf; the second, third and fourth found four statements that needed correction (ch-leads, ch-shear, qa-rank-one, cr-uniform), which were corrected"
support: the five files in `theory/large_t/`; `consolidation/STATUS_CHANGES.md` (rows for qa-rank-one, tp-criteria, cr-uniform); `reviews/ch-leads.md`, `reviews/ch-shear.md`
status: project record

## H | Table :: qa: REPORT29 / REVIEW29
present: the rows qa, ft, cw, tp of the table now name REVIEW_T4.md; the rows jc, cr name REVIEW_T5a.md; the row cf names REVIEW_T5b.md
support: `theory/large_t/REVIEW_T4.md`, `REVIEW_T5a.md`, `REVIEW_T5b.md`, verdict tables
status: project record

## H | last paragraph :: parts E to H of the ledger
present: "was read against the node files by further agents, which wrote the parts E to I of the ledger"
support: `paper/ledger/E.md` to `paper/ledger/I.md`
status: project record

## H | para 1, last sentence :: No search was made for earlier statements
present: "The reports made no search for earlier statements of their own results; the check described below was made afterwards, and that the results are new is not claimed"
support: `theory/large_t/LIT3_pointwise.md`, `LIT3_chain.md`, `LIT3_channel.md`
status: literature (search outcome)

## I | Version 1, 4 December 2026
present: "Version 2, 5 December 2026"
support: `paper/build-info.tex`
status: project record

## I | R2 holds for sigma/J>=11.249903
present: "On the lattice the bound of R2 holds for σ/J ≥ 11.249903"
support: `z-threshold` (lattice only; the clause of R2 on finite patches is stated at 11.85 in `h-spatial`)
status: refereed

## I | The method cannot reach the benchmark
present: "The method, a scalar criterion with one weight for every edge, cannot reach the benchmark (a test on blocks is not excluded): at σ/J = 2.309, 4, 6, 8, 10 and 10.1 its criterion and a convergent sum over self-avoiding walks cannot hold together, whatever weight is chosen"
support: `z-obstruction` (b), (d) and its remark Scope
status: refereed

## I | reproduced with an independent program in rational arithmetic
present: "by a certificate that the referee replayed and reproduced with an independent program, written with exact fractions and integer square roots"
support: `ft-enclosure`, provenance and remark Check
status: refereed, recomputed

## I | lies between two explicit multiples of sqrt d
present: "log(JT) lies between two explicit multiples of √d, for d beyond an onset that is astronomically large"
support: `ch-crossing`, statement and the remark on the onset d_0(h,f)
status: refereed

## I | asymptotic to an explicit constant times
present: "the plateau is asymptotic to a positive constant, given by a formula that is not evaluated in closed form, times β^{d-1}d^{-2}"
support: `ch-plateau` (6) and the remark that none of the ingredients of c_h is evaluated in closed form
status: refereed

## I | equals the long-clock limit of the rate of R10
present: "equals the long-clock limit of the strip's own rate on the Abel clock (the quantity of R10, for the strip)"
support: `q-rate` (d); the equality with the lattice rate is open (`q-open`)
status: refereed

## I | is reduced to two estimates that are not proved
present: "a matching lower bound on strips of width two or more would follow from any one of several estimates, none of which is proved"
support: `q-reduction` (43); `tp-criteria` (3) or its Abel-excess alternative (5)
status: refereed (conditional implications)

## I | the 4 is replaced by Delta_max
present: "On a graph of largest degree Δ_max the distance is √π Δ_max h + o(h), for h below a threshold that depends on the degree; the mixture is proved on Z^D, with 2D matchings"
support: `cu-diamond` (a) for 0 < h ≤ (16b)^{-128}, b = max(2, Δ_max); (d) for Z^D
status: refereed

## I | the classical capacity of the plateau is log n minus
present: "for σ/J ≥ 2^{64} the classical capacity of the plateau is log n minus an explicit term of order h log(1/h), up to o(h)"
support: `j-plateau`, setting 0 < h ≤ 2^{-64} and display for C
status: refereed

## I | R14, "and tends to zero"
present: "and for σ/J ≥ 11.85 it tends to zero"
support: `qc-upper` (0 < h ≤ 1/11.85)
status: refereed

## I | every compression of the output to a finite rectangle
present: "for two neighbouring input sites and σ/J ≥ 2^{64}, the output compressed to a finite rectangle and one flag gives a channel with zero capacity from an explicit time on, which grows with the rectangle"
support: `qa-rectangle` (0 < h ≤ 2^{-64}; the compression 𝒵_m; the time s_m)
status: refereed

## I | the question is equivalent to one inequality that is not proved
present: "whether the channel of the two sites is antidegradable from a finite time on, which would give zero capacity, is equivalent to one inequality that is not proved"
support: `qa-criterion` (b)
status: refereed

## I | Each result above was written by one AI model
present: "Each theorem or bound above was written by one AI model and accepted by a different one acting as referee … The computed values without certificate (R12) and the input from the literature (R15) are marked where they appear"
support: `dag.md` (statuses); `cf-profile` is numerics and `in-saw3` an input
status: project record

## I | also reproduced by an independent exact computation
present: "also reproduced by an exact or closed-form computation (for some of them by the referee running the author's program again)"
support: `CLAUDE.md`, definition of checked; the provenance lines of `h-certificate`, `c-endpoint`
status: project record

## I | The audits corrected 31 passages
present: "The audits corrected 32 passages that differed from their sources in the mathematics"
support: the Counts sections of `consolidation/audit/*.md`: 9 in the first edition, 22 in the audits of the twenty-four later reports, 1 in `consolidation/audit/n.md`
status: project record

## I | small compared with a power of ell
present: "This is proved only when the distance is at most a small constant multiple of ℓ (ℓ/100 on the square lattice)"
support: `m-joint` (A) (c), 2 ≤ d ≤ ℓ/100; `cw-window` on Z^D
status: refereed

## A | No human mathematician has checked any of it
present: the sentence was removed on 5 December 2026 at the request of the project's owner; the Authorship note now reads "The proofs were written by AI models and refereed by a different AI model; the node files printed here were transcribed from the refereed reports by a third. The status printed beside each result says exactly how far it has been checked."
support: `CLAUDE.md`, Statuses and "Who does what"
status: project record

## B | None has been checked by a human
present: the sentence was removed on 5 December 2026 at the request of the project's owner
support: none needed
status: project record

## D | No human mathematician has checked any proof
present: the sentence was removed on 5 December 2026 at the request of the project's owner
support: none needed
status: project record

## I | No human mathematician has checked any proof
present: the sentence was removed on 5 December 2026 at the request of the project's owner
support: none needed
status: project record

## H | 1 :: the curve is enclosed to within 0.01 only for Jt <= 4.629085
present: "The curve is enclosed to within 0.01 only for Jt <= 4.700, and to within 0.199 for Jt <= 6 (fc-curve; the earlier enclosures reached Jt = 4.629085, ft-enclosure, and Jt = 4.25, z-finite-time)."
support: `fc-curve` (a), table (1): U(4.700) = 0.009961368, U(6) = 0.198652972; (b): "The last row of the table whose width is below 0.01 is T = 4.700"; `fc-open`
status: refereed, recomputed (fc-curve, `checked`, REVIEW38). "only" is read as "in this volume".

## H | 11. Unrefereed results
present: "No result is a draft. The four claims about the interpolation family of the stochastic-integral series that the referee of the third campaign found not established were each decided in the fourth (ko-inner, ko-walk, ko-plateau, ko-bridge): three are false as they were stated and one holds for the two-hop bond walk only. x-pl-ko-open keeps the claims in their original form, with the status open, and ko-open says what is undecided."
support: `dag.md` (no row of status draft); `consolidation/STATUS_CHANGES.md`, row of 2026-12-05 for x-pl-ko-open (REVIEW40: (a), (c), (d) false as stated, (b) proved for the two-hop bond walk only)
status: project record

## I | R9, "at finite times the escape probability is enclosed to within 0.01 for Jt<=4.629085"
present: "at finite times the escape probability is enclosed to within 0.01 for Jt <= 4.700, is at most 0.024268878 for Jt <= 5 and at most 0.198652972 for Jt <= 6, by a certificate that the referee replayed, with the table of endpoints reproduced by an independent program in exact fractions."
support: `fc-curve` (a), table (1), and its review record (REVIEW38: the largest replay rebuilt all 17 forward and 17 backward cells on 13,681,815 active orbits; an independent rational postprocessor reproduced all 26 endpoint rows)
status: refereed, recomputed

## I | At that point the proved interval for the plateau is
present: "At that point the proved interval for the plateau is [7.376e-13, 0.999889596108], and the curve is enclosed to within 0.01 only for Jt <= 4.700 (z-table, fc-curve)"
support: `z-table` row 2.309; `fc-curve` (a), (b)
status: refereed; refereed, recomputed

## K | so moment methods for positive measures do not apply in that variable
present: "neither a positive Laplace nor a positive Stieltjes representation near zero; other kernels, signed measures and transformations are not excluded (fc-hankel)."
support: `fc-hankel` statement (nodes/fc-hankel.tex:5): only a positive Laplace and a positive Stieltjes representation are excluded; it "says nothing about other kernels, signed measures, transformations"
status: refereed

## K | being the coupling across the cut
present: "Γ being the coupling of the last revealed shell to the next; a coupling C_0 across the cut multiplies the bound by ‖C_0‖² (cp-balls)."
support: `cp-balls` (nodes/cp-balls.tex:16, :29)
status: refereed

## K | These are statements about the fields that were drawn
present: "These are statements about the fields that were drawn. The same node gives A_10(0.03J) <= 0.818338148 for the average over the disorder."
support: `cp-certificate` (e), (f) (the listed fields) and its deterministic corollary for the disorder average (nodes/cp-certificate.tex:38, :48)
status: refereed, recomputed

## K | cannot give a ceiling below 0.014545770 at 6 from the stop 17/8
present: "cannot bound the tail of one coordinate below 0.007272885 at 6 from the stop 17/8, so that a ceiling for P_10 obtained from it by doubling cannot be below 0.014545770"
support: `fc-relaxation` (b), (c) (nodes/fc-relaxation.tex:21, :23)
status: refereed

## K | at equal size in all 27 comparisons
present: "less accurate than plain sampling at equal charged cost in all 27 comparisons (fm-numerics)"
support: `fm-numerics` (nodes/fm-numerics.tex:20, :35): equal charged cost, counted in requested resolvent-column solves
status: sampled

## K | no algorithm that reads finitely many values of the field reproduces the plateau weight of a finite set
present: "if a finite set has positive mean plateau weight, no algorithm that reads finitely many exact values of an already drawn field reproduces its plateau weight almost surely (cp-plateau)"
support: `cp-plateau` (c) (nodes/cp-plateau.tex:11)
status: refereed

## K | with the corners the only exceptions
present: "with the axis sites, the clipped wall and the seam as the exceptions (rp-contraction)"
support: `rp-contraction` (nodes/rp-contraction.tex:19)
status: refereed

## K | costs at most 1/512
present: "a cutoff of the total oscillator degree at 331, 532, 937 costs at most a further 1/1024, so that the two cuts together give a vector error of at most 1/512"
support: `tt-ranks` (nodes/tt-ranks.tex:7): 1/1024 for each cut, 1/512 together
status: refereed

## J | The four unqualified claims kept in x-pl-ko-open were each decided
present: "Of the four unqualified claims kept in x-pl-ko-open, three were shown false as stated and the fourth is proved only for the two-hop bond walk."
support: `dag.md` row x-pl-ko-open; `ko-inner`, `ko-plateau`, `ko-bridge` (false as stated); `ko-walk` (e): not proved for the microscopic model
status: refereed

## J | Three ways of proving it are closed
present: "Three inferences towards it are refuted: ..."
support: `js-cap`, `js-entropy`, `js-quarter`, each with its Scope remark (specific inferences, not routes on the lattice)
status: refereed

## J | an estimate that uses only an exponential cap of the density cannot give it for the constructed tilt
present: "an exponential cap on the density, the ordinary Wegner tail and zero entropy of the fresh sites together do not imply a sublinear logarithmic moment (a remark of js-cap)"
support: `js-cap`, remark
status: refereed (a remark of the node, and the sentence says so)

## J | an entropy bound on the fresh sites alone does not
present: "no bound on the entropy of the capped mark by a function of the norm of the block operator alone holds uniformly over the exteriors, by a local counterexample (js-entropy)"
support: `js-entropy` statement (the six-site counterexample)
status: refereed

## J | Whether the quantum capacity of the plateau vanishes at intermediate disorder stays open
present: "Whether the unassisted quantum capacity of the bond channel of the plane vanishes from some finite time on, and whether that channel is antidegradable from some time on, stays open for 0 < h <= 2^-64."
support: `qm-open` (U1), (U2)
status: open

## J | New are a criterion in terms of the tangent cone of the free reference face
present: "an exact description of the closed tangent cone of the free reference face at the plateau, which gives no step size (qm-tangent)"
support: `qm-tangent` statement; `qm-open` (U3)(i)
status: refereed

## J | The local dimension that an adapted basis needs grows linearly in sigma t for the evolved state
present: "A local dimension linear in sigma t suffices for the evolved state in a displaced and squeezed frame"
support: `tn-bases` (f): an upper bound
status: refereed

## J | A bounded grid of the conserved coordinate gives the escape probability at the benchmark within 0.001
present: "reproduces the escape probability of the open patch at the benchmark within 0.001 through JT = 7, 70, 700, 7000 with 45, 357, 3755, 40515 levels per site; the comparison with the infinite lattice costs a separate 0.000257"
support: `tn-grid` statement
status: refereed

## J | and from Abel averages at positive widths only with an amplification of input errors
present: "from Abel averages at positive widths by an inversion formula whose worst-case amplification of input errors grows geometrically in the number of widths"
support: `tn-time` (d): the amplification of the inversion (3) is at least 8^m/(2m+1) for m+1 widths
status: refereed

## J | informative at the clock rate J only
present: "narrow at the clock rate J only (upper endpoint 0.0023235; at 0.1J, 0.01J, 0.001J the upper endpoints are 0.515, 0.935, 0.993)"
support: `tn-endpoints` statement
status: refereed

## J | without it the specified dense contraction is far out of reach
present: "without it the dense contraction specified in tn-open is far out of reach by that node's floating-point planning estimate, which is not a bound on any method"
support: `tn-open` (a floating-point planning estimate)
status: open

## J | the future weight depends on the past only through the two positions and the difference of the two dwell-time profiles
present: "For a pair of timed, labelled histories and futures with unrestricted hopping the future weight depends on the past only through the two positions and the difference of the two dwell-time profiles, and nothing less suffices (mm-register)"
support: `mm-register` (d)
status: refereed

## J | Across a cut in space at one energy the memory is the boundary Green matrix
present: "Across a cut in space at one energy the data are the boundary Green matrix of one half and its marked source vector, whose joint law is a finite positive matrix-valued measure (a probability law when unmarked)"
support: `mm-spatial` (c), (d)
status: refereed

## J | its law is a probability measure
present: (merged into the sentence above) "whose joint law is a finite positive matrix-valued measure (a probability law when unmarked)"
support: `mm-spatial` (c): mass at most b^-2
status: refereed

## L | against 18.5 s and 207 s for the dense computation of the paragraph before last
present: "against 18.5 s and 207 s for the computation of the paragraph before last, measured on different runs (dg-numerics, cp-numerics)"
support: `dg-numerics` (nodes/dg-numerics.tex:45: the solver of REPORT51 is not dense); `cp-numerics` (nodes/cp-numerics.tex:26-27: the two timings)
status: sampled

## L | the fibres are not a semigroup in t
present: "the fibres are not a semigroup in t (fb-coherent)"
support: `fb-coherent` (g) (nodes/fb-coherent.tex:51-55)
status: refereed

## L | is below 0.01, for every momentum, on 71/32
present: "below 0.01, for every momentum, on the interval 71/32 <= J|t| <= 27/8; its enclosure reaches 7/2 and no longer stays below 0.01 there (fb-enclosure)"
support: `fb-enclosure` (nodes/fb-enclosure.tex:52, :103)
status: refereed, recomputed

## L | is forgotten at the rate log(1+b/(8J)) per shell
present: "the images of the exterior of a diamond after n shells have diameter at most 4‖Γ‖² b⁻³ (1+b/(8J))^{-2(n-1)}, for every field (cp-balls, dg-halfplane)"
support: `cp-balls` (3); `dg-halfplane` (d)
status: refereed; refereed, recomputed

## L | Fourier modes: whether sup_k
present: "stays below 0.01 after J|t| = 27/8, beyond which its enclosure, which ends at 7/2, no longer shows it, and whether it decays at all (fb-open)"
support: `fb-enclosure` (nodes/fb-enclosure.tex:52, :103); `fb-open`
status: open

## L | A certificate ... cannot give a ceiling below 0.014545770
present: "A certificate that uses only shell masses, conservation, absolute bounds on currents and the moment budget, and doubles a bound for one coordinate, cannot give a ceiling below 0.014545770 at J|t| = 6 from the exact shell masses at J|t| = 17/8"
support: `fc-relaxation` (b), (c) (nodes/fc-relaxation.tex:21, :23)
status: refereed

## L | exponential decay uniform in k is proved for sigma/J>5.01
present: "exponential decay uniform in k is proved for σ/J > 4√(π/2) ≈ 5.0133"
support: `fb-strong` statement (nodes/fb-strong.tex:5-13)
status: refereed
