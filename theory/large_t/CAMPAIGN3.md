# Campaign 3 (started 2026-12-04, owner away; full Codex and Claude quota authorised, no quota reset)

Briefs: `theory/large_t/briefs/`. Nothing here is a result until it has a referee report and a row in `dag.md`.
New mathematics is committed locally and not pushed to the public repository until the owner says so.

Task-id prefix: `node:delegated-task:command%3Amcp%3Afa314bbb-c9d6-4dd9-a581-e3d78d7098bf%3Adelegate-task%3A<suffix>`

| item | brief | author | task suffix | report | referee | state |
|---|---|---|---|---|---|---|
| R12 existence of the spatial rate | BRIEF12 | astra xhigh | e5d111e7-18b2-4af5-b98d-050aac10d042 | REPORT12.md | | running |
| R13 time law beyond the window | BRIEF13 | astra xhigh | 4c122dd2-d628-47e6-ae80-5d837bc44eea | REPORT13.md | | running |
| R14 benchmark point, threshold | BRIEF14 | astra xhigh | 399ebb32-ef5d-4aea-acf0-bb8924ab90e6 | REPORT14.md | | running |
| R15 pointwise in time | BRIEF15 | astra xhigh | 5a4cccce-0464-44f3-9bfe-1112dfb51bf9 | REPORT15.md | | running |
| R16 the chain at fixed disorder | BRIEF16 | astra xhigh | d4c9796d-b233-40a7-a523-d58f8f09beb3 | REPORT16.md | | running |
| R17 the channel in norm | BRIEF17 | astra xhigh | 8f99f62d-9c05-4770-865e-b685f26bb72e | REPORT17.md | | running |
| R18 interacting particles | BRIEF18 | astra xhigh | 2b42c616-67d5-4b87-961d-c3fc9a44ad59 | REPORT18.md | | running |
| D1 referee x-ch-*, x-ct-continuum | REFEREE_DRAFTS | sol xhigh | 41765ac0-d83e-4036-b86a-d3ddcab81ddd | REVIEW_D1.md | (is the referee) | running |
| D2 referee x-am, x-pl, x-ic | REFEREE_DRAFTS | sol xhigh | 87936cea-cafd-425b-abe0-59a938572e4a | REVIEW_D2.md | (is the referee) | running |
| D3 referee e-* | REFEREE_DRAFTS | sol xhigh | ebf99a95-bf46-411e-95fb-f9c49629bd3a | REVIEW_D3.md | (is the referee) | running |
| EXP2 time scale at fixed disorder (sampled) | EXP2 | sol xhigh | 0a590f79-3972-4f04-abac-b6f0cf8ff19c | EXP2.md | | running |
| Film: dynamics in 1, 2, 3 dimensions | (owner's side request) | owner model | | film/ | | in work |

## Log
- 2026-12-04: eleven delegates launched.
- REVIEW_D1 (5 drafts: 1 accept, 4 accept after repair), REVIEW_D3 (6 drafts: all accept after repair),
  REVIEW_D2 (3 accept after repair; x-pl-ko PARTIAL, split into x-pl-ko and x-pl-ko-open). Repairs transcribed
  by Sonnet agents under `consolidation/REPAIR_BRIEF.md`. Statuses to be raised by the owner after dag check.
- REPORT12 landed and REVIEW12: items 1 to 4 CORRECT (Abel rate exists at every h, η; variational formula;
  width monotone and concave; bracket of width O((log ℓ)²/√ℓ); abstract obstruction). Plateau rate still open.
  Transcription: prefix `a` (a-slab, a-abel-rate, a-width, a-bracket, a-obstruction, a-conjecture).
- BRIEF19 / R19 launched (astra): the comparison Q_d(∞) ≤ e^{εd} Q_d^A(η) that would give the plateau rate.
  Task suffix e333e20c-4a73-458c-8688-37c1ffac4f30.
- REPORT15 landed (pointwise convergence at every disorder claimed); referee task suffix
  26e72867-abc5-49b6-9e3b-54280dc97fb7. Prefix reserved: `p`.
- Prefixes reserved: a=12, m=13, z=14, p=15, u=16, d=17, i=18, y=19.
- Film: `film/` (sim.py with compiled Chebyshev kernels; production runs by `film/run_all.sh`).
- REPORT16 landed (chain: rate at every h; time exponent 1/2 up to logs), REPORT17 (channel in diamond norm:
  4√π h), REPORT18 (interacting particles). Referees launched: REVIEW16 (c68a67e0-6748-4955-a806-4543e1dc3246),
  REVIEW17 (587a7771-c59f-48c6-9230-9b9594b1793b), REVIEW18 (launched after this line).
- Follow-ups launched (astra): R20 chain sharp scale and profile (BRIEF20, 3171e96e-4c88-4132-af07-1679a629f091,
  prefix `v`), R21 strips (BRIEF21, b60b127b-52ff-452d-b527-555cc7dff37e, prefix `q`).
- Referee reports landed: REVIEW15 (pointwise convergence at every disorder: CORRECT AFTER REPAIR; rate for
  σ/J ≥ 11.85, window bounds, single-time law: CORRECT; moments statement accepted as conditional),
  REVIEW16 (chain: rate at every h and time exponent 1/2 up to logarithms: CORRECT AFTER REPAIR; Riccati
  identity CORRECT; fixed-disorder bridge profile NOT PROVED), REVIEW17 (diamond norm: all six items CORRECT,
  item 4 after repair), REVIEW18 (interacting particles: all seven items CORRECT, four after repairs of scope),
  REVIEW13 (joint half-plane law through d ≤ ℓ/100: CORRECT AFTER REPAIR; criteria; fixed-h suppression),
  REVIEW19 (comparison at strong disorder and coarse comparison at certified disorder: CORRECT; isolation
  obstruction CORRECT; quadrature CORRECT as a conditional reduction; all-tolerance comparison NOT PROVED).
- Transcriptions (Sonnet, NODE_BRIEF + NODE_BRIEF3): a (done, audited: `consolidation/audit/a.md`), p (done,
  audit running), u, d, i, m, y (running).
- The fifteen first-session drafts: refereed (REVIEW_D1 to D3), repaired, audited (`consolidation/audit/drafts.md`),
  raised to accepted (`consolidation/STATUS_CHANGES.md`); `x-pl-ko-open` (draft) holds what was not established.
- Follow-ups launched (astra): R22 existence of the plateau spatial rate at fixed disorder (BRIEF22,
  cab02530-eb75-45bb-aef6-b7adde7bb491, prefix `r`); R23 capacities of the channel (BRIEF23,
  5736a8b4-b763-4c7b-b290-8d5066c99382, prefix `j`); R24 the four unproved claims about the interpolation
  family of the stochastic-integral series (BRIEF24, fde6660f-c5b0-4c78-b7c3-fffe1fdb4780, prefix `o`).
- REPORT24 landed (the four claims about the interpolation family: inner limit proved at every disorder with its missing mass; variance replacement O(1/t); all-order expansion for the two-hop bond walk; domain of the plateau inverse; mode truncation error of order ab/N with matching lower bound; all as the author's labels). Referee launched (sol): 2dc16805-30ad-4945-8202-bc7a455d8ebf.
- Transcriptions done: i, u, d (audits launched). REPORT23 landed (capacities: closed forms at zero hopping; quantum capacity positive at every finite time but tending to zero with explicit rates at σ/J ≥ 11.85; plateau classical and entanglement-assisted capacities through order h; discrimination error √π h/2; as the author's labels). Referee launched (sol): 29145358-d6cf-473e-bf81-03b2ae94f32c.
- REVIEW24: all five results CORRECT; transcription launched (prefix o). REPORT20 landed (chain: log(JT_f(d)) = Θ(√d) for 0 < h ≤ 1/16 claimed; bridge-range law conditional on one estimate); referee launched (sol): 09b31a86-d74a-4b1a-9f3e-85da1f407745.
- REPORT22 landed (plateau–Abel comparison at every ε > 20492 log ℓ/ℓ for 0 < h ≤ 20/237 and an enclosure of
  width O(log ℓ/ℓ) for h ≤ e^{−1024} claimed; two routes to the existence of the rate refuted; existence
  conditional on an annealed joining estimate; as the author's labels). Referee launched (sol):
  a87588c9-42cb-4c3a-838d-1b596888a4e2.
- REVIEW23: all six items CORRECT (item 2 after a repair that fixes the capacity definitions for an
  infinite-dimensional output). Rows `j-*` written (ten, group H); transcription launched.
- Audit of prefix i done (`consolidation/audit/i.md`: 3 A, 1 B, 22 C corrected by the auditor; scope table of
  what is unconditional and what is under the literature hypothesis (L)). Owner decision: (L) stays a
  hypothesis named in each statement, not an `input` node, because the form used (uniform in |U|/σ ≤ u_max)
  is the referee's reading of the literature proof.
- Audit of prefix d done (`consolidation/audit/d.md`: 2 A, 0 B, 17 C; the A corrections restore the sources in
  `d-hopping` (f) and `d-obstructions` (a)).
- Follow-ups launched (astra): R25 the cubic lattice and general dimension (BRIEF25,
  bdffd9c8-e55e-48e9-ad50-3ef73c0123f8, prefix `cu`); R26 whether the quantum
  capacity dies at a finite time on the plane (BRIEF26, 234861a8-17f1-4a12-9c80-90bb607a82d1, prefix `qc`).
  All single letters are in use; the new prefixes have two letters, as `in` does.
- Audit of prefix u done (`consolidation/audit/u.md`: 4 A, 0 B, 12 C; the A corrections are in proof steps and
  in the conjecture `u-profile`, from which a sentence about T_f(d) that neither source states was removed).
- REPORT14 landed (threshold for uniform-in-time confinement 11.249903 claimed, computer assisted; the scalar
  signed-pivot criterion shown to fail at σ/J ≤ 10 for every exponent; at the benchmark the escape plateau in
  [7.376e−13, .999889596108], P_10(t) ≤ .999944565749 for all t, enclosure of width < .01 through Jt = 4.25; as the
  author's labels). Referee launched (sol), with instructions to classify every computed number as exact,
  interval or uncontrolled floating point: d562c20e-869a-4c59-ac4d-33aa4527a0dd.
- Audit of prefix y done (`consolidation/audit/y.md`: 0 A, 0 B, 6 C).
- Audit of prefix m done (`consolidation/audit/m.md`: 0 A, 1 B, 22 C). Owner: `b-criteria` no longer says its
  hypotheses are "not proved anywhere in the project" (a remark records what `m-criteria` verifies; note in
  `consolidation/audit/b.md`); NODEMAP rows `m-fixed`, `m-width` renumbered to the referee's statements 4 and 5.
- REVIEW22: all four items CORRECT. Rows `r-*` written (nine, group F).
- REVIEW20: first-crossing bounds CORRECT (log(JT_f(d)) = Θ(√d) on the chain for 0 < h ≤ 1/16); squared-mark
  bounds CORRECT AFTER REPAIR; the fixed-disorder bridge profile NOT PROVED; the auxiliary pinned bridge and the
  curvature formula CORRECT; numerical values of s_h without interval certification. Rows `v-*` written (seven,
  group K).
- Transcription of prefix o done. Owner: the literature inputs used by accepted nodes now have input nodes
  (`in-ads` for the invariance principle used in `o-walk`; `in-aw` for hypothesis (L) of `i-multiplet`,
  replacing the earlier decision to leave (L) out of the graph: the closure table should show it).
- Transcriptions launched (Sonnet): prefix v (REPORT20), prefix r (REPORT22). Audit of prefix o launched.
- Follow-up launched (astra): R27 the chain at every disorder, the sharp plateau asymptotics and the profile
  (BRIEF27, prefix `ch`).
- REPORT21 landed (strips of width W: a positive plateau rate at every W and h with a transfer-operator formula,
  equal to the strip Abel rate; log(JT_f(d)) = O(√(d log d)); a strip of explicit linear width approximates the
  lattice plateau fraction at σ/J ≥ 11.85; as the author's labels). Referee launched (sol).
- REPORT26 landed (eventual antidegradability on the plane left open; the Choi state has a negative partial
  transpose at every finite time, witnessed on a distant row, and the two-way capacity is claimed positive at
  every finite time; a reduction of antidegradability to one inequality; improved late-time bounds; as the
  author's labels). Referee launched (sol).
- REVIEW14: threshold 11.249903 CORRECT; obstruction, plateau intervals and the recursion/witness items CORRECT
  AFTER REPAIR (endpoints stand); finite-time enclosures CORRECT. The referee reran the certificates,
  reproduced the walk count (83,779,155) and the commutator bound independently, and classified every script
  (exact / interval / floating point; no endpoint rests on floating point). Rows `z-*` written (nine; three
  `checked`); transcription launched.
- Transcription of prefix j done (ten nodes); input node `in-coding` added by the owner for the literature
  statements of the capacity nodes; audit of prefix j launched.
- Audit of prefix o done (`consolidation/audit/o.md`: 0 A, 2 B, 17 C; the Resolution remark of `x-pl-ko-open`
  rewritten so that it claims no more than REVIEW24). NODEMAP row `o-open` corrected (no "summary item 9").
- EXP2 landed (sampled: 16,720 fields, σ/J = 2.309 to 24; half-times; only the logarithmic law for the median
  survives on the paired benchmark window; the bridge profile fails on the tested windows; no asymptotic claim).
  Row `n-exp2` (numerics); transcription launched.
- REPORT25 landed (ℤ^D: convergence without time average in every dimension; on ℤ³ confinement for
  σ/J ≥ 26.644219, computer assisted; diamond distance √π Δ_max h + o(h) on bounded-degree graphs; fixed-distance
  coefficients and the rate envelopes in every dimension; as the author's labels). Referee launched (sol), with
  the instruction to open every reused step and decide whether it uses the dimension.
- REVIEW26: distant-row coherence CORRECT; distillability and positive two-way assisted capacity at every finite
  time CORRECT AFTER REPAIR; the necessary test CORRECT AFTER REPAIR (needs two input sites); the reduction of
  eventual antidegradability to inequality (9) CORRECT (its validity open); improved upper bounds for Q, P and
  the two-way capacity CORRECT; one-use obstruction for mixed bond inputs CORRECT. Rows `qc-*` written (eight,
  group H); transcription launched.
- Transcriptions done: v (REPORT20; audit launched), r (REPORT22; audit launched), n-exp2 (the writer could not
  reconcile the report's "4,736 additional fields" with the run commands; quoted as the report states it).
- REVIEW21: plateau and Abel rates on strips CORRECT AFTER REPAIR (continuity and simplicity of the leading
  eigenvalue supplied); confinement, gap law, crossing upper bound, strip–lattice comparison, obstructions
  CORRECT; matching lower crossing exponent NOT PROVED. Rows `q-*` written (ten, group K, renamed "The chain and
  strips at fixed disorder"); input node `in-strip` (Macera–Sodin and what it restates; Oseledets).
- Audit of prefix j done (`consolidation/audit/j.md`: 0 A, 1 B, 13 C; the auditor opened every cited step of the
  earlier nodes). Owner: `in-coding` (b) completed with the isometry bound; a sentence says that the use of (a),
  (b) with a separable system is the referee's reduction, not literature.
- REPORT27 landed (the chain at every h > 0: Θ(√d) time scale; sharp plateau equivalent 𝔠_h β^{d−1} d^{−2}; the
  Brownian-bridge profile and log(JT_f(d))/(s_h√d) → F^{−1}(f) claimed proved; as the author's labels). This is
  the statement REVIEW20 marked NOT PROVED. Referee launched (sol) with the four obstacles of REVIEW20 named.
- Transcription z (REPORT14) landed: nine nodes, compiled; audit launched (every number digit for digit, kind of
  arithmetic, logical form of the obstruction). Audit v: 0 A, 2 B (v-bridge k-bound printed as the referee's;
  v-marks (c) range |E| ≤ K restored), 7 C; display (17) asserted nowhere. Audit of n-exp2 launched.
- Audit r: 1 A (r-seam (b) printed two lower bounds; only the accepted (n+1)^{-12} kept in the statement), 6 B, 15 C;
  nothing the referee left open is asserted. Unresolved, kept: the earlier proofs reused at new parameters in
  r-upper and r-floor are read by REVIEW22 only "at the explicitly checked sizes" (the nodes say so).
- Film: the single-potential shot said the particle "stops"; the data (mean square displacement still growing
  at Jt = 1000 at σ/J = 2.309 in two dimensions) do not show that. Caption changed to "more and more slowly".
- Paper: hl:abel now carries the enclosure of r-enclosure (ℓ ≥ 1024, width < 20492 log ℓ/ℓ) and the closed routes;
  hl:chain the bounds without logarithms for h ≤ 1/16; new hl:benchmark (threshold 11.249903, the benchmark
  intervals, the obstruction to the method).
- REVIEW25 landed (the hypercubic lattice and bounded-degree graphs): items 1 to 8 CORRECT, 9 CORRECT AFTER
  REPAIR, 10 CORRECT for the cutoff obstruction and PROVED MODULO two estimates for the growing-window law.
  New group L ("Every dimension"); thirteen rows cu-* (the growing-window law as a conjecture, cu-window; the
  referee's own far-landing estimate as cu-far). The cubic threshold σ/J ≥ 26.644219 rests on the published
  bound μ_SAW(ℤ³) < 4.7114, read at the level of the abstract by the author, the referee and the owner
  (the owner read the publisher's abstract page on 2026-12-05): input node in-saw3 written, which says that the
  bound does not follow from the published counts by submultiplicativity. Transcription launched (Sonnet).
- Audit of n-exp2: 1 A (a sentence on the estimators that the report does not make, replaced by what the data
  file shows), 13 B (qualifications restored); the count of additional fields is reconciled (4,736 = 1,408
  ordinary + 3,328 endpoint-only; the run commands give counts per stratum), and the owner's remark rewritten.
- Launched (astra, xhigh): REPORT28 (existence of the spatial rate on ℤ²: the annealed joining estimate at fixed
  energy; strips of growing width), REPORT29 (decide inequality (9) of REPORT26: eventual antidegradability, and
  the sign of the unassisted quantum capacity at late times), REPORT30 (the north star at finite times: a
  certified enclosure of P_10(t) at the benchmark beyond Jt = 4.44 using the Gaussian law). Briefs 28 to 30.
- Paper: new headline hl:strips (from the accepted statements of REVIEW21; node ids q-*); hl:capacity extended by
  items (f), (g) (two-way assisted capacity positive at every finite time and tending to zero; the open
  question reduced to one inequality; from REVIEW26; node ids qc-*). To be compared with the node files by
  the claims check once the transcriptions are audited.
- Noted: eleven tracked files of theory/large_t/scratch14/ (intermediate searches of the author of REPORT14:
  sharp_*, tight_*, pivot_sharp14.py, pivot_tight14.py, walk_long14.cpp, mean_11300_13.out) were removed by the
  author when the report was finished. None is cited by REPORT14, REVIEW14 or a z node. Left as the author left
  them; they remain in the history at commit def65be.
- Dictionary: entries added for the chain constants v_h, s_h, strips, the certificate row, capacities, the sample
  population matrix Π_V, and the nodes in every dimension.
- Audit z: 0 A, 2 B (an added hypothesis r ≥ 1 removed from z-retention (e); z-open rewritten so that it asserts
  nothing), about 24 C (five dependency lists; reserved letters; the referee's sentence on floating point
  restored with its scope). Owner decisions: z-threshold lowered from checked to accepted (the loss comparison
  was not recomputed by a second program; STATUS_CHANGES); owner's remark in z-obstruction that the conditional
  clause at 11.02 needs μ_SAW ≥ 2.683138, which z-walk itself all but excludes. Kept as the report has it: the
  use of h-spatial and s-rate at s = 12/13 (a Scope remark says so).
- REVIEW27 landed: all four items CORRECT, including the fixed-disorder Brownian-bridge profile on the chain,
  display (17) of REPORT20, which REVIEW20 had marked NOT PROVED; the referee's table says, for each of the four
  obstacles of REVIEW20, which step removes it and that the conclusion is convergence in law, not a comparison.
  The numerical check of 𝔠_h at σ/J = 2.309 is floating point and certifies no digit (the referee says so).
  Rows ch-* written (eight, group K). Because this is the claim on which a wrong acceptance would cost most, a
  second referee round on items 3 and 4 is commissioned (the rules allow two rounds), with the instruction to
  look for the error; the status stays as the first referee gave it unless the second finds a gap.
- Transcription qc (REPORT26) landed: eight nodes, compiled. Literature cited in words inside two proofs (the
  hashing yield of Bennett et al.; Uhlmann's characterisation on separable spaces, Hou and Qi): input node
  in-assisted written by the owner; the auditor is told to cite it from the two steps. Audit launched (which
  capacity each statement concerns; the three repairs; the writer's four flags).
- REPORT28 landed (existence of the spatial rate on ℤ²). The author's own labels, not yet refereed: the rate
  exists PROVED MODULO an estimate (8) (joining of two and three equal lengths at cost e^{C√n} after energy
  integration, for ℓ ≥ 10^7); PROVED: energy window [−2, 2], one-bond fixed-energy supermultiplicativity with
  factor (2h/5)e^{−17h²/8}, a quarter-moment Green-function rate at every energy for h < 1/64, the strip rates
  in the lattice enclosure for ℓ ≥ 1024 uniformly in the width; REFUTED: a sample-uniform floor for the seam
  coupling, and the exchange of the limits of width and distance from the enclosure and monotonicity alone.
  Referee launched (sol, xhigh) with seven report-specific points.
- Transcription q (REPORT21) landed: ten nodes, compiled (66 pages). Two deviations from the row plan, both to
  avoid a cycle (displays (29)–(31) and the two-port identities (18)–(20) are proved in q-rate). One repair, the
  referee's. q-reduction is accepted as an implication only; its hypothesis (43) is not proved. Audit launched.
- Paper: the section "The third campaign" now has paragraphs for the second part (certified range and benchmark;
  the series; the spatial rate continued; chain at strong disorder and strips; capacities; every dimension; the
  second experiment), each written against the dag rows and node statements; `paper/open.tex` brought up to date
  (north star intervals from z-table, the rate enclosure from r-enclosure, capacity at late times, dimension
  three, the one remaining draft; three closed routes added). The chain at every disorder (ch-*) is not yet in
  the prose: it waits for the second referee.
- Commissioned REPORT31 (astra, xhigh; BRIEF31): the two finite-patch estimates (ii), (iii) of REVIEW25 section 6
  that separate cu-window from a theorem, i.e. the bridge-range law on ℤ^D for D ≥ 3.
- REVIEW27b landed (second referee of REPORT27, instructed to look for the error): CORRECT on items 2, 3, 4, no
  disagreement with REVIEW27, nothing to be lowered. Two qualifications made explicit: the conditional-bridge
  uniformity is essential (full product measure at the integrated endpoints), and the shear bound uses the joint
  density under the stochastic transfer with the physical weight bounded before the shear is integrated. Its
  deterministic check (floating point, no certificate) found a defect of the zero-width grid of the earlier
  evaluator (the central cell; the d = 48 plateau was inflated by a factor 21.82) and, after correcting it,
  fractions at d = 12, 24, 48 that are still far from the limit (.477, .371, .272 against .0217 at ξ = .8;
  .820, .798, .770 against .5 at the median): "the observed approach falls far short of a quantitative validation
  of the limit". Recorded: the ch statuses stay accepted; the transcriber is told to record the second verdict,
  the two qualifications and the table; owner's remarks added to u-profile and v-profile (the conjecture is
  proved in ch-profile; their statements and statuses unchanged); hl:chain, the summary (R12), paper/open.tex and
  the section on the third campaign state the profile with the caveat that no rate is proved and that the
  computed values at d ≤ 48 are far from the limit.
- Literature checks commissioned (three Sonnet agents; notes LIT3_pointwise.md, LIT3_chain.md, LIT3_channel.md):
  what is in the literature nearest to the convergence without time average, to the chain's rate, d^{-2}
  prefactor and √d time law, and to the averaged evolution as a channel with its capacities. The agents report
  what they find and at which level each source was read; they do not judge novelty.
- REVIEW28 landed: items 1, 3 to 9 CORRECT, item 2 CORRECT AFTER REPAIR (4n² bins). The rate on ℤ² is not
  proved; it is reduced to the integrated equal-length joining estimate (8), or to its pointwise form. Ten rows
  sr-* written (group F); transcription launched.
- Audit qc: 0 A, 3 B, about 32 C. Unresolved: a finite-Kraus-rank step and three elementary steps supplied by the
  transcriber, and three standard facts used without an input node. Sent to the referee model as a separate
  task (REVIEW26b), as was done for b-inputs.
- REPORT29 landed (eventual antidegradability). The author's own labels, not yet refereed: the question itself
  stays OPEN; fixed receiver rectangles become antidegradable at h ≤ 2^{-64}; every fixed bounded witness passes
  eventually; rank-one witnesses pass uniformly at h ≤ 2^{-512}; a core/tail/blank channel has a late-time
  broadcast extension; the finite-time Choi kernel is exactly the antisymmetric bond line; REFUTED: proximity to
  the plateau plus the kernel cannot certify antidegradability; the rest PROVED MODULO an estimate (11) on
  growing rectangles. Referee launched (sol, xhigh) with eight report-specific points.
- Audit q: 0 A, 1 B (an intermediate bound of the report omitted from q-crossing; left, the statement is not
  stronger for it), 23 C. Owner decisions: q-confinement removed from the dependencies of q-gap and a-width from
  those of q-lattice (neither is cited in statement or proof). Nothing uses the conclusion of q-reduction.
- Literature checks landed (LIT3_pointwise.md, LIT3_chain.md, LIT3_channel.md; mostly abstracts). No prior
  statement of the convergence without time average, of the √d time law or of the channel results was found, and
  no conflict. Nearest: a remark of Duerinckx and Shirley (absolutely continuous spectrum on the product of space
  and probability space); the weak-disorder law r^{-3/2}e^{-r/4} for the fixed-energy correlator (Ivanov et al.),
  which has the same power as the fixed-energy factor in ch-plateau; Macera, arXiv:2307.07626 (annealed rate
  strictly below the Lyapunov exponent for bounded potentials at large disorder), now cited in an owner's remark
  of u-separation; Kropf, Gneiting and Buchleitner; Klausen and Warzel; Hamza, Sims and Stolz. A paragraph in
  paper/related.tex with fourteen new references, each with its level of reading. One point flagged by the chain
  note for comparison, not a contradiction: a Mott length linear in log(1/ω) for the correlator of local
  densities of states of two levels, a different object from the signed pair sum of the population.
- REPORT31 landed. The author's own labels, not yet refereed: both missing axial estimates (ii), (iii) proved for
  every fixed D ≥ 3 in the window 2 ≤ d ≤ ℓ^{1/(1000D)}, log ℓ ≥ 10^4(2D+1)², giving the bridge-range law on ℤ^D
  for the half-space and the cube with error ℓ^{-1/20} and the same fraction F(√3ξ/2); and an extension through
  d ≤ ℓ/(1000H_0²), H_0 = 100(2D+1), log ℓ ≥ 10^{320}H_0^4. Referee launched (sol, xhigh) with eight
  report-specific points; the proportional window is to be judged separately from the first window.
- Commissioned REPORT32 (sol, xhigh; BRIEF32): a deterministic test of the chain profile at distances up to
  10^3 or 10^4, with the correction predicted from the proof; the task is told that a demonstrated contradiction
  with the twice-refereed theorem is the most valuable outcome. Reason: the only computed values (d ≤ 48) are
  far from the limit, which is also what a wrong theorem would look like.
- Commissioned REPORT33 (astra, xhigh; BRIEF33): on strips of width W ≥ 2, the lower bound of order √d on the
  time scale (now only an implication from the unproved (43), q-reduction), the removal of the logarithm from the
  upper bound, and the limit profile.
- REVIEW26b landed (the steps of the qc nodes that no referee had read): the finite-Kraus-rank step, the
  monotonicity of the row bounds, the two elementary steps of qc-distillable and the standard facts are CORRECT;
  wording repairs in qc-reduction, qc-upper, qc-vacuum; one statement changes: qc-reduction (f) counts the grid
  points with multiplicity in γ², as j-box does. A Sonnet agent applies the repairs under REPAIR_BRIEF.
- REVIEW26b applied to the qc nodes (seven nodes and their review records; qc-reduction (f) restated with
  multiplicity; compiled, 44 pages); the audit file has a section "After REVIEW26b": none of its seven
  unresolved items remains.
- Transcription cu (REPORT25) landed: thirteen nodes, compiled (58 pages); no accepted node depends on an
  unaccepted one. Audit launched, with the instruction to compare every reused step of an earlier proof with the
  referee's table Free / Change / Unchecked.
- REVIEW29 landed: items 1 to 6 and 8 to 10 CORRECT (item 9 a verified refutation, item 10 as a criterion
  only), item 7 CORRECT AFTER REPAIR. The question stays open: whether the bond channel on the plane is
  antidegradable from some finite time on, and the sign of its unassisted capacity at late times. Eleven rows
  qa-* written (group H); transcription launched.
- Transcription ch (REPORT27) landed: eight nodes, compiled (52 pages), with the REVIEW27b additions (second
  referee's verdicts, the two qualifications, the finite-distance table, the caveat in ch-open). The transcriber
  lists as its own readings, not refereed: the arithmetic of 𝖢_tr, part (f) of ch-leads, the replaced estimates
  of ch-crossing written out at all h, the use of u-riccati (c) at a moving scale, the Gaussian factors of
  ch-shear quoted from REPORT20. Audit launched with these five listed for exact location and for whether report
  or referees cover them. Dictionary entry "The chain at every disorder" added.
- REVIEW31 landed (sol): items 1, 2, 4 CORRECT, item 3 CORRECT AFTER REPAIR (the repair, REVIEW31 section 5.4, is
  the referee's own: steps larger than 2ℓ charged in the exceptional small-product estimate, the two-rank and
  time-error bounds written out). The two finite-patch estimates (ii), (iii) of cu-window are proved in every
  fixed D ≥ 3 for 2 ≤ d ≤ ℓ^{1/(1000D)}, log ℓ ≥ 10^4(2D+1)², and with them the ordinary-window bridge-range law
  on ℤ^D (half-space and cube, error ℓ^{-1/20}, fraction F(√3ξ/2), crossing coefficient 2F^{-1}(f)/√3); and the
  proportional window d ≤ ℓ/(1000H_0²), H_0 = 100(2D+1), log ℓ ≥ 10^{320}H_0^4. Five rows cw-* written (group L):
  cw-patch, cw-window, cw-chart, cw-proportional accepted, cw-open open. cu-window keeps its statement and its
  status (conjecture) and gets an owner's remark after the cu audit. Transcription launched (Sonnet).
  Because the repair and several arguments are the referee's own and the result is a headline, a second,
  adversarial referee (sol, fresh thread, REVIEW31b) was commissioned with eight points of attack (the repair;
  the "free" planar steps and their ranges; the D-dimensional sea; the rank N; the truncation and the parameters
  of cu-diamond/cu-confinement; the arithmetic of the onsets; the limits; consistency at D = 1, 2). If it finds a
  gap the cw rows are lowered at once.
- Film: plate II rendered and encoded (392 frames).
- Transcription sr (REPORT28) landed: ten nodes, compiled (34 pages); hypotheses (8), the pointwise bound and
  (16) displayed as not proved. Audit launched.
- Audit cu (REPORT25) landed: A 0, B 1 (a placeholder in cu-fixed-distance step 7 in place of two sentences of
  the report), C 19; every constant on the owner's list recomputed and found as printed. Owner's decisions
  recorded at the end of consolidation/audit/cu.md: cu-diamond (e) kept (verified by the referee at three
  places); two Reading remarks (cu-rate (c), cu-confinement step 5); one clause deleted from the statement of
  cu-structure; cu-far gets the derivation of the ratio 1/2 from REVIEW31; cu-window and cu-open get "Later
  result" remarks. Compiled.
- REPORT30 landed (astra): the author claims a computer-assisted exact-arithmetic certificate that at the
  benchmark the enclosure of P_10(t) has width ≤ 0.009999983 for 0 ≤ J|t| ≤ 4.629085 (accepted horizon: 4.25),
  width ≤ 0.019650379 through 4.85, upper endpoints 0.030186561 (through 5), 0.102032213 (5.5), 0.244507900 (6);
  a refutation of positive gap-measure bracketing for the escape. Width 0.01 through Jt = 6 and at the plateau
  stays open. Not refereed. Referee launched (sol, xhigh) with eight report-specific points (the reduction from
  the infinite lattice, the backward test, the current budget, replay of the arithmetic, the table, consistency
  with z-finite-time (d), the refutation, what remains).
- Audit sr (REPORT28) landed: A 0, B 0, C 5 corrected, 5 notes. The hypotheses (8), pointwise, (16) appear as
  facts nowhere. One note needs a referee: sr-quarter uses the single-site cost c_{1/2} < 2 at real energy, while
  the cited b-inputs (a) states the weaker 1 + 2M/(1-s) (the exact constant is in s-remainder (a), at complex
  energy). Owner's remark added; the step goes into a collected referee task (REVIEW_T3) with the other steps
  that no referee has read (cu-rate (c) formula, cu-confinement step 5, the items the ch audit will list).
- Audit ch (REPORT27) landed: A 0, B 8 corrected (three misattributions between report and referees, the
  18-step condition moved into the statement of ch-local (b), one phrase that is in no source deleted from
  ch-shear), C 14. Nine unresolved items are passages of accepted ch nodes that are in neither report nor
  referee reports (transcriber's glosses and expansions, uses of earlier nodes outside their stated range).
  None changes a constant or a limit, by the auditor's reading. All nine, with four items of the sr audit and
  three of the cu audit, were sent to a referee (sol, xhigh): REVIEW_T3, with a tenth point on the uniformity
  claims of ch-profile (c), (d) and a full check of the passage from Abel to ordinary averages.
- Paper: the results of REPORT28 written into hl:abel, hl:strips, the open problem on the rate and a paragraph of
  the section on the third campaign, against the audited node statements.
- REVIEW31b landed (second, adversarial referee of REPORT31): items 1, 2, 4 CORRECT; item 3 CORRECT AFTER REPAIR;
  the first referee's own repair is CORRECT AFTER REPAIR: one sentence of it is false (the qualifying indicator
  in the block count is not local to a run; a counterexample is given) and is replaced by a dominating run-local
  indicator with the same constant. No statement of REVIEW31 section 8 is withdrawn or weakened. Five
  clarifications (the pair count; the good-sea condition is per fixed energy while the rank bound is per sample;
  the coefficient 2(D-1) is at unit detuning only; the time range; the ranges of the planar inputs). Onset
  arithmetic verified in interval arithmetic at D = 3, 4, 10, 100, 10^6, 10^12 and proved for all D. The
  transcriber of cw was sent the additions; the NODEMAP rows carry the second verdicts. The cw rows stay
  accepted.
- Paper: headline hl:dimension written (cu and cw results, with the statement that nothing is proved at fixed
  disorder and the account of the two referees); the open problem "Dimension three and more" and the campaign
  section updated. To be verified against the cw node files after their audit.
- REPORT33 landed (astra): partial results on strips of width W ≥ 2 at every h (a two-port current with two-sided
  bounds under the squared-mark law; an exact positive-width Abel density; a real shear estimate; a bridge law
  for an auxiliary scalar quotient walk; two implications from unproved energy-cell estimates (13), (14)); the
  physical lower bound on the crossing time and the removal of the logarithm stay open, by the author's own
  account. Not refereed. Referee launched (sol, xhigh), eight report-specific points.
- Transcription qa (REPORT29) landed: eleven nodes, compiled (48 pages); the main question kept open; the
  referee's repair of qa-kernel applied. Audit launched (nine points; the transcriber's own sentence in qa-open
  is to be listed, not deleted).
- Commissioned REPORT34 (astra, xhigh; BRIEF34): a rate of convergence for the chain profile, the leading
  finite-distance correction (a shift of the scaling variable of order log d/√d is the hypothesis to test), a
  statement uniform in h that contains both ch-profile and u-strong, certified digits of s_h or 𝔠_h.
- Commissioned REPORT35 (astra, xhigh; BRIEF35): the integrated equal-length joining estimate (8) of sr-criterion,
  i.e. the existence of the spatial rate on ℤ² at fixed disorder; five suggested lines (averaging over the port
  with anti-concentration of the coupling; a fresh column as joining layer; energy-resolved joining; strips of
  growing width; the strongest partial statement).
- Transcription cw (REPORT31) landed with the REVIEW31b additions: five nodes, compiled (39 pages); tools/dag.py
  check passes (304 nodes: 242 accepted, 8 checked, 1 draft, 15 conjecture, 11 open, 11 numerics, 16 input).
  Audit launched (ten points). Dictionary entries added for cw, sr, qa. Paper build started as a test.
- REVIEW30 landed (sol): items 1, 2 CORRECT; items 3, 4 CORRECT AFTER REPAIR (the closed-generator and domain
  argument for the evolution on the product-Gaussian space; an integer range bound for the terminal norm of the
  backward trial; the cubature arithmetic and the scope of the algorithmic bounds). The referee replayed the
  whole computation (byte-for-byte agreement of the residual file and of all fourteen endpoints) and matched all
  fourteen endpoints with an independent rational implementation. The certified enclosure of P_10(t) at the
  benchmark with width ≤ 0.01 now reaches J|t| = 4.629085 (was 4.25); width ≤ 0.0197 through 4.85; ≤ 0.2446
  through 6. Width 0.01 through Jt = 6, 16 and at the plateau: open. Five rows ft-* written (group D):
  ft-certificate accepted, ft-enclosure checked (the referee's independent exact reproduction), ft-positivity
  accepted (obstruction), ft-costs accepted (bounds for stated algorithms only), ft-open open. Transcription
  launched (Sonnet).

- 2026-12-05. REVIEW_T3 (sol; supplemental, on transcriber-supplied and unresolved steps of ch, sr, cu): two
  statements false as written, corrected (ch-leads (f): range atomless only for landings n ≥ 2; ch-shear (d):
  the discard cost is a bound for the weighted integral, not a probability); proof repairs in ch-crossing,
  ch-local, ch-profile, sr-quarter; all other items correct; statuses retained on the referee's word. Repairs
  applied by a Sonnet agent under REPAIR_BRIEF; logged in STATUS_CHANGES; audits ch, sr, cu have an
  "After REVIEW_T3" section. Still unresolved after it: audit cu items 4, 5, 8, 9, 10 and sr item 5 (notation).
- 2026-12-05. REVIEW33 (sol): all five items of REPORT33 correct in stated scopes; hypotheses (13), (14) not
  proved. Eight rows tp-* (group K): tp-current, tp-abel, tp-ladder (obstruction), tp-shear, tp-bridge,
  tp-energy, tp-criteria (criterion), tp-open. Transcription launched (Sonnet).
- 2026-12-05. REPORT32 (sol; chain profile computed to d = 1000, deterministic floating point without
  certificate; three items marked PROVED; a conjecture on the first correction): fractions at d = 1000 are
  .0655 and .6153 at the benchmark against the limits .0217 and .5; no contradiction with ch-profile claimed.
  Sent to an astra referee (REVIEW32) with instructions to reimplement independently at d = 48 and 192.
- 2026-12-05. Audit qa: A2 B3 C15, 8 unresolved; owner's decisions written (the transcriber's observation in
  qa-open deleted; items 3, 4, 5, 6, 8 to go to a second supplemental referee task). Prose written for
  reports 29, 30, 33 in paper.tex, results3.tex (hl:capacity, hl:benchmark, hl:strips, hl:chain), open.tex,
  summary (R9, R10, R12, R14, new R16), sources.tex.
- 2026-12-05. Film: all seven shots rendered and encoded; sound added; first cut film/out/film.mp4 (86 s).
  Fresh-eyes critique (Sonnet) found: a caption on plate III that says the 3D run at strong disorder "has
  stopped" while its curve rises; a label collision; a stale header; small type; unlabelled axes. Being fixed.
- 2026-12-05. Film: critique acted on (truthful caption for the 3D run at σ = 8 J, labels, header, type sizes,
  axis titles); second cut is film/film.mp4 (86 s, 1920 × 1080, with sound); film/README.md says what is
  sampled, on which patches, and what the film does not say.
- 2026-12-05. REVIEW32 (astra): three statements accepted (cf-band, cf-leads, cf-boundary), the first-correction
  formula NOT PROVED (cf-shift, conjecture), the tables recorded as numerics (cf-profile, cf-coefficient).
  The referee's independent program gives .2919 and .7921 at d = 48 where REVIEW27b had .27183 and .76996; the
  paper, the summary and the README quoted the older pair and now quote the later ones (.29, .79), with d = 192
  and d = 1000. Transcribed and audited (A3 B3 C12; the three A are weakenings to the sources).
- 2026-12-05. Audit ft: A2 B0 C11. Owner's decisions: a sentence of the owner's own remark in ft-enclosure was
  wrong (the current constants do enter the endpoints) and is corrected. Audit tp: A0 B1 C18; a finite test
  composed by the transcriber moved out of the statement of tp-criteria.
- 2026-12-05. REVIEW35 (sol) on REPORT35 (astra): the enclosure of the spatial rate narrowed to less than
  232 log ℓ/ℓ for ℓ ≥ 10^7 (jc-enclosure); joining with any loss e^{−Cn^α}, α < 1, would give the rate
  (jc-criterion), the loss proved is linear (jc-window); small-ball bound for the coupling and a conditional
  implication (jc-coupling); a conditional floor refuted (jc-rectangle); exact column formula and an auxiliary
  chain of squares (jc-column); square-root-loss joining NOT PROVED (jc-open). Transcribed, audited (A1 B3 C17).
- 2026-12-05. REVIEW34 (sol) on REPORT34 (astra): first rates of convergence on the chain, beyond the onset
  d_1 = 2 + ⌈H^{10^{12}}⌉ + d_0: (d−1)^{−1/20000} for the plateau and the Abel profile (cr-abel), 100 N^{−1/4}
  with N = ⌊log L_d/(8 log 3)⌋ for the ordinary profile and the crossing times (cr-ordinary), locally uniform in
  h (cr-uniform); s_h at the benchmark certified, 1.308636 < s_h < 1.308644, reproduced independently by the
  referee (cr-scale, checked); a power bound conditional on (O) (cr-conditional); the first correction NOT
  PROVED (cr-open). The report found on its own the two faults that REVIEW_T3 had repaired (cr-discard).
  Transcribed, audited (A2 B3 C9; one A in a proof step of cr-ordinary, a moment bound better by a factor k+1
  than the sources; weakened).
- 2026-12-05. REVIEW_T4 (sol; supplemental, fourteen items of qa, cw, ft, tp): ten correct; proofs repaired in
  cw-chart and cw-window; statement of qa-rank-one (c), (d) corrected (a support function used on a domain
  where it is undefined); the finite Abel test of tp-criteria accepted and restored; the A_2 denominator of
  REVIEW30 is a misprint and the fourteen endpoints of ft-enclosure were replayed byte for byte. Repairs
  applied by a Sonnet agent; STATUS_CHANGES has the entry.
- 2026-12-05. REVIEW_T5a (sol: jc, cr) and REVIEW_T5b (astra: cf) commissioned on the passages that the audits
  of the three newest prefixes left open (brief: briefs/REFEREE_T5.md). Ledger parts E to I (third-campaign
  prose) commissioned from five Sonnet agents. dag: 337 nodes, 266 accepted, 10 checked, 1 draft, 16
  conjecture, 15 open, 13 numerics, 16 input; no refereed node rests on an unrefereed one (CLOSURE.md).
- 2026-12-05. REVIEW_T5a (sol; eight items of jc, cr): J1 to J4, R1, R3, R4, R6 correct, among them display (A)
  of cr-abel compared with REPORT34 term by term; statement of cr-uniform (a) corrected (the uniformity of
  cr-abel (d) needs the constants D_comp, s_- and the onset 1+(2|log u|/(p s_-))^2); step <1>5 of cr-discard
  repaired. REVIEW_T5b (astra; five items of cf): F1, F2, F4, F5 correct; the conjecture cf-shift reworded to
  display (11) of REPORT32 and nothing more. Repairs applied; STATUS_CHANGES has the entry for cr-uniform. No
  status changed.
- 2026-12-05. Ledger parts E to I written by five Sonnet agents (results3.tex; the continuation of the route
  section of paper.tex; open.tex, sources.tex, audit-note.tex, related.tex; the summary): 859 rows, of which 42
  were not supported as written (E 5, F 4, G 9, H 7, I 17). All 42 sentences were changed and each has a block
  in paper/ledger/corrections.md. The ones that mattered: the benchmark headline attributed mu_SAW alpha_* > 1
  to the one-step bound, with which the product is 0.958 at sigma/J = 10 (it follows from the iterated bound
  of z-obstruction (b)); "the two-way capacity tends to zero" without its range sigma/J >= 11.85; "equivalent
  to the existence of the plateau rate" without the equality with the Abel rate (y-certified (d4)); "the
  hypotheses of b-criteria are verified" where only (a), (b) are; the summary's "every compression has zero
  capacity" without the flag, the range h <= 2^-64 and the growth of the time with the rectangle; the
  summary's chain crossing bounds without their onset. With the first edition the ledger has 1439 rows: 1314
  supported, 21 supported by another node than the one named, 16 owner's readings, 88 corrected.
  tools/ledger.py: a key "A :: B" matches the first two cells; pipes inside quoted rows are escaped.
