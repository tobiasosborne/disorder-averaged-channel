# Campaign 4 (started 2026-12-05, on the owner's "please resume")

Briefs: `theory/large_t/briefs/COMMON4.md`, `BRIEF36.md` to `BRIEF42.md`. Nothing here is a result until it has a
referee report and a row in `dag.md`. New mathematics is committed locally and not pushed until the owner says so.

Task-id prefix: `node:delegated-task:command%3Amcp%3Adc0e7534-88d7-45d6-af90-f5baabd3329e%3Adelegate-task%3A<suffix>`

| item | brief | author | task suffix | report | referee | state |
|---|---|---|---|---|---|---|
| R36 lattice rate: joining with sublinear loss | BRIEF36 | astra xhigh | 88061056-d717-45a7-8d33-5becc3cca588 | REPORT36.md | sol, 161237d5-b5fc-4280-a06e-5d02572d828e (prefix 43cd9d03) | report landed; referee running |
| R37 chain: first correction, power rate, onset | BRIEF37 | sol xhigh | 91057987-744f-4392-bd40-1f0f0382f9a6 | REPORT37.md | (astra) | running |
| R38 benchmark: certified curve beyond Jt = 4.63 | BRIEF38 | astra xhigh | b1fd680e-1d3d-43e3-8991-b2f4c5170c01 | REPORT38.md | (sol) | running |
| R39 capacity: the moving-rectangle inequality | BRIEF39 | sol xhigh | 7affa85a-9f14-4c40-a270-186e04f217af | REPORT39.md | (astra) | running |
| R40 stochastic-integral series: the four claims of x-pl-ko-open | BRIEF40 | astra xhigh | febfc450-3119-4083-8e48-39fb9854d3e5 | REPORT40.md | sol, 05774cea-1a2a-411d-88a4-5006890d47ec (prefix 43cd9d03) | report landed; referee running |
| R41 strips: lower bound for the crossing time | BRIEF41 | astra xhigh | f220c661-11e4-4de2-b874-b5ba9f21f97c | REPORT41.md | sol (launched after this line) | report landed; referee running |
| R42 confinement below 11.25: block criterion | BRIEF42 | sol xhigh | e7e0504b-8b0b-43ac-9b3c-f214020d48fd | REPORT42.md | (astra) | running |
| R43 the averaged dynamics as a tensor network | BRIEF43 | astra xhigh | dea0359c-851b-46c8-ab3d-64a9ed4afeda (prefix 43cd9d03) | REPORT43.md | (sol) | running |
| EXP3 bond dimension at the benchmark (sampled, discovery) | BRIEF44 | sol xhigh | 4761760a-800c-4421-9569-b7e181da78ac (prefix 43cd9d03) | EXP3.md | none (numerics) | running |
| LIT4 tensor networks and disorder averages | (prompt in this log) | Sonnet | | LIT4_tensor.md | | running |

Prefixes reserved: js=36, cx=37, fc=38, qm=39, ko=40, ts=41, zb=42.

## Log
- 2026-12-05. Owner's instruction: the sentence "No human mathematician has checked any proof" and its variants
  removed from README, paper, summary, dictionary, dag header, ledger head and CLAUDE.md; four ledger rows have
  correction blocks.
- 2026-12-05. Seven authors launched.
- 2026-12-05. Owner's rule: no third referee round; on a second round accept if only minor or fixable (CLAUDE.md rule 7).
- 2026-12-05. REPORT40 landed (astra): the four claims of x-pl-ko-open: inner limit proved (weakly on Z^2 at every
  disorder; population compression E[Pi e^{-nu(1-Pi)}]); the static self-energy finite with a z log(1/z) tail;
  the whole-space plateau inverse REFUTED (zero in the essential spectrum), true in finite volume; the uniform
  hopping rescaling REFUTED, a time-integrated version proved with error O(b(1+log N)/N^2). Referee: sol.
- 2026-12-05. REPORT36 landed (astra): enclosure narrowed to 50 log l / l; sublinear joining reduced to one
  exterior integral (5.5), open; three mechanisms refuted, among them: the worst quarter-moment rate cannot
  equal the plateau rate. The lattice rate is still open. Referee: sol.
- 2026-12-05. REPORT41 landed (astra): claims the first unconditional lower bound for the crossing time on strips
  of width >= 2, log(JT_f) > 2H_-, H_- of order sqrt(d/log d), hence log log(JT_f)/log d -> 1/2. Referee: sol.
- 2026-12-05. The owner (in conversation): the benchmark is a data-structure problem; a tensor-network method
  (PEPS / MERA). BRIEF43 (structure, truncation theorem; astra), BRIEF44 (measure the bond: EXP3; sol), LIT4
  (Sonnet) launched. Task-id prefix for launches from here: command%3Amcp%3A43cd9d03-4a96-424c-8107-8bdccc3d41dc.
- 2026-12-05. REPORT42 (sol), REPORT39 (sol), REPORT37 (sol) landed; referees astra (022842bb, c02b5fbc, 71c094e2;
  prefix 43cd9d03). REPORT42: thresholds 11.110 / 11.135 resting on published walk bounds; the block test cannot
  contract at the benchmark for radius <= 19 (sampled estimate: radius 450 to 520 would be needed).
- 2026-12-05. LIT4_tensor.md (Sonnet; abstracts and snippets, no full text): ancilla purification of disorder with
  MPS/iPEPS is known (Paredes-Verstraete-Cirac 2005; Andraschko-Enss-Sirker 2014; Hubig-Cirac 2019;
  Kshetrimayum-Goihl-Eisert 2020, 2D, interacting, discrete disorder, short times); DMRG on the 1D superspin
  chain (Marston-Tsai 1999); exact-average influence matrices (Sonner-Lerose-Abanin). Not found: the 2D
  single-particle average by a tensor network; continuous Gaussian ancillas; an MPS law of the boundary Green
  matrix; a 2D contraction of the supersymmetric/replica theory; a certificate. About 20 entries are snippet
  level and need checking before any of them is cited in the paper.
- 2026-12-05. The owner (in conversation): adapt the basis of the Gaussian site variable (Hermite, or adapted as
  time passes); can the pair path sum be done by stationary phase. ADDENDUM43_44 sent to the authors of 43 and 44;
  BRIEF45 (stationary phase; localised saddle; saddle as frame for the network) launched (astra, f9f99e1a).
- 2026-12-05. Referee reports, one round each, all accepted with the repairs written out by the referee:
  REVIEW36 (sol; item 6 after repair), REVIEW41 (sol; items 4, 5 after repair; the sharp sqrt(d) NOT PROVED),
  REVIEW39 (astra; item 3 after repair; the capacity question stays open), REVIEW42 (astra; the signed-pivot
  computation reproduced by an independent program), REVIEW40 (sol; (a) after repair and false as a full-channel
  identity; (b) for the two-hop bond walk only; (c) false as a whole-space inverse; (d) false as a per-hop rule),
  REVIEW37 (astra; the power rate 30 (d-1)^{-1/20000} for ordinary windows and the revised onset CORRECT; item 2
  after repair; the constant shift NOT PROVED).
- 2026-12-05. NODEMAP rows and Sonnet transcriptions: js (8 rows), ts (7), qm (8), zb (8), ko (5), cx (9). Input
  node in-saw2 (Couronne 2025, published; Tomar 2026, preprint; Jensen 2004) written by the owner for zb.
  Still writing: REPORT38 (astra), REPORT43 (astra), EXP3 (sol), REPORT45 (astra).
- 2026-12-05. REPORT43 landed (astra): the dilation as a local circuit and the two-energy average as a graded
  2D tensor integral; an observable certificate for truncations; levels per site for a 0.001 discretisation
  error (45, 357, 3755, 40515 at JT = 7, 70, 700, 7000); linear growth of the adapted local dimension;
  A_10(J) <= 0.002323478 at the benchmark from the finite-time certificates; the dense fallback costs about
  10^4214 operations (estimate); bounded row rank at positive height is a CONJECTURE (author's odds 1 in 2).
  Referee: sol (f2b96ea3).
- 2026-12-05. The owner (in conversation): the pair walk as an online learning problem; what data structure
  holds exactly what must be remembered. BRIEF46 (minimal sufficient statistic in time and in space; Hankel
  rank; what may be forgotten) launched (sol, 6641fad8). The owner model's sketch S1 to S5 in the brief is
  unrefereed.
- 2026-12-05. EXP3 landed (sol; numerics, no referee): sampled Schmidt spectra at the benchmark; anchored entropy
  flat in the cut length to W = 41, growing as the height narrows (0.09 to 6.2 bits for eta/J = 1 to 0.01) and
  slowly in time; high-accuracy ranks at the sample cap; the exterior depends on fields far along the seam;
  local basis 20778 fixed Hermite / 624 squeezed / 120 empirical levels at Jt = 64; a product-dictionary
  contraction on B_12 within 0.0011 of sampled diagonalisation. Row n-exp3; Sonnet transcription launched.
- 2026-12-05. REPORT45 landed (astra): stationary phase. Only the trivial stationary point on the physical
  contour at positive width; matched paths have a continuum of dwell profiles with zero modes; the independent
  one-hop rate REFUTED (factor 2/sqrt 3 at two hops); a localised profile at energy -8J on a 43^2 patch; the bare
  saddle overpredicts at eta = J; mean-dwell frame lowers the ancilla occupation (32.5 to 18.8, sampled), the
  localised frame raises it (328.1). Referee: sol (b456637c).
- 2026-12-05. Audits js, ko done (no difference of a constant or hypothesis; js-cap: one sentence moved out of
  the statement; ko: twelve wording corrections). x-pl-ko-open: draft -> open after REVIEW40 (STATUS_CHANGES).
- 2026-12-05. REVIEW43 (sol, one round): items 1, 3, 5 to 8 CORRECT; 2 and 4 CORRECT AFTER REPAIR (a uniform
  finite-dimensional estimate for arbitrary superpositions of dwell vectors is false; the squeezed bound is for
  the evolved state); 9 correct as an estimate; 10 NOT PROVED. The referee reproduced the four Abel endpoints
  and the four grid counts in exact rational arithmetic. Rows tn-* (11); Sonnet transcription launched.
- 2026-12-05. REVIEW45 (sol, one round): all ten items correct, 3, 4, 9 after repair (uniqueness of the
  stationary body is on the original contour only; a localised one-loop escape prediction NOT PROVED; the
  Hölder hypothesis of the gap law NOT PROVED). Rows sp-* (12); Sonnet transcription launched.
- 2026-12-05. REPORT46 landed (sol): the minimal state of the pair walk is (x, x', D) (proved, set level); the
  owner model's bit count corrected; exact closure only when the future imbalance vanishes; the boundary
  matrix as the spatial statistic with equal-energy positivity; sufficient patch radii 28, 167, 1456 at
  JT = 7, 70, 700 (estimate). Referee: astra (11a3d229).
- 2026-12-05. The owner (in conversation): a fast-multipole analogue; moment representations for larger times;
  different quadrature rules per level. BRIEF47 launched (astra, e8b570f4). The sketch F1 to F5 in the brief
  is the owner model's and is unrefereed.
- 2026-12-05. Transcriptions cx, zb, qm, ts, n-exp3 landed; audits zb, qm, ts, n-exp3 done (no difference of a
  constant or hypothesis in zb, qm, ts; n-exp3: two class-A corrections, a misread rank and one sentence of a
  derivation that was stronger than the report). dag check: 384 nodes, 0 errors before the tn and sp rows.
  Supplied passages collected for one supplemental referee pass (REVIEW_T6) once cx, tn, sp are audited.
- 2026-12-05. Audit cx done (no difference of a constant or hypothesis). REVIEW46 (astra, one round): all
  seven items correct, 4 to 6 after repair; the set-level minimality does not give the linear dimension (a
  linear null relation for the summed output); the owner model's bit count corrected to 160, 769, 1985 bits at
  t = 6, 64, 1000 (coarse mesh, no accuracy guarantee). Rows mm-* (8); Sonnet transcription launched.
- 2026-12-05. REPORT38 landed (astra): certified width 0.01 through J|t| = 4.700 (from 4.629085); upper bounds
  0.0243 through 5, 0.0999 through 5.5915, 0.1987 through 6; exact Taylor coefficients through degree 38;
  positive Laplace and Stieltjes representations in squared time excluded after removing the leading zero;
  a positive column-conditioning recursion (0.00985 through 3.734); width 0.01 at six remains open.
  Referee: sol (06becce9). The author of REPORT47 was told of items 7 and 8.
- 2026-12-05. REPORT47 landed (astra): the fast-multipole analogue. The tree merge is an identity with an
  error-propagation bound (proved). Tested on a 16^2 patch (R = 1; sampled): plain sampling beat all three
  recombination rules in all 27 comparisons. The raw reflection series has no uniform rate; moment spaces of
  10^70 to 10^228 dimensions; Gauss and Gauss–Radau bounds for the Abel return from exact moments are wide at
  small rates; the ladder of widths works forward and its inversion to instantaneous values is unstable. No
  new benchmark horizon. Referee: sol (92cabb97).
- 2026-12-05. Transcriptions mm (8 nodes), tn (11), sp (12) landed; dag check 415 nodes, 0 errors. Sonnet
  audits mm, tn, sp launched; each tabulates the passages supplied in transcription. NODEMAP rows mm-forgetting,
  mm-cutoffs, tn-grid corrected (item numbers). Dictionary: entry "Abel average of the escape at a clock rate"
  added, with the warning that the nodes tn, sp, mm write eta for the clock rate and b for the height
  (eta = 2b).
- 2026-12-05. Supplemental referee pass T6 (brief REFEREE_T6.md; one pass, no second round). Part a (astra,
  ce60ed80): the passages supplied in transcription for js, ko, qm, ts, zb, cx. Part b (tn, sp, mm) follows
  their audits.
- 2026-12-05. paper/campaign4.tex drafted (the section "The fourth campaign"); not yet input by paper.tex, and
  no ledger part yet.
- 2026-12-05. BRIEF48 launched (sol, 98ec4b2a): a tensor-train evolution of the dilated state in time with an
  a posteriori residual error, proposed in REPORT43 and REPORT46 and not yet run. In the time domain the
  dilation is unitary, so truncation errors add without amplification; the question is whether the bond
  grows more slowly in time than the orbit basis of the certified curve. The sketch T1 to T4 in the brief is
  the owner model's and is unrefereed.
- 2026-12-05. REVIEW_T6a (astra; one pass): fifteen of sixteen items correct, one correct after repair. Three
  statements changed on the referee's word (js-cap (b): k = |N_1| ≤ 3 fresh sites, not three; ts-crossing (c):
  the upper half of the bound for the early scale added; qm-early: the scope sentence); cx-tilt: an
  intermediate identity that omitted (1/2) log 2 replaced, statement unchanged. STATUS_CHANGES row.
- 2026-12-05. Audits mm (3 A, 5 B, 23 C), tn (0 A, 7 B, 15 C), sp (11 small corrections) done; owner's decisions
  appended. sp-escape: accepted -> checked on REVIEW45 section 1 step 2 (STATUS_CHANGES). Dictionary: known
  departures of the tn and sp nodes listed. Supplemental passes T6b (sol, 0c79f164: tn, sp) and T6c (astra, 199b216b: mm)
  launched; one pass each.
- 2026-12-05. REVIEW38 (sol, one round): all ten items correct, item 10 after repair; all four benchmark
  ceilings checked (the largest replay rebuilt all cells on 13,681,815 active Hermite orbits byte for byte; an
  independent rational postprocessor reproduced all 26 endpoint rows). Width 0.01 through J|t| = 4.700; 0.0243
  through 5; 0.0999 through 5.5915; 0.1987 through 6. Rows fc-* (9); Sonnet transcription launched.
- 2026-12-05. REVIEW47 (sol, one round): items 1, 2, 4, 5, 7 correct, 3 after repair, 6 numerics reproduced;
  the referee sharpened A_10(0.3J) to ≤ 0.142633454. Rows fm-* (9); Sonnet transcription launched.
- 2026-12-05. The owner (in conversation): "what happened to the peps/mera approach"; then: "i dont like
  snakes, might work for a bit, but is wrong shape. The true 2d tensor network approach I could imagine
  working: build a PEPS with bond dimension varying as a function of distance from the initial particle
  location: we need larger bond dim near origin, product should work far outside the particle location.
  Contraction scheme is radial (diamond) outward from initial particle location, so boundary MPO gets bigger
  and bigger, but bond dim drops". BRIEF49 (astra, 317f8a7e: the two-dimensional network contracted; a tree
  with truncation chosen by its environment) and BRIEF50 (sol, 39371179: collective Gaussian modes of the
  field as disentanglers) launched; ADDENDUM48_49.md (the radial network; the owner model's reading R1 to R7,
  unrefereed) sent to the authors of REPORT48 and REPORT49 as a change of direction.
- 2026-12-05. The owner (in conversation): "I want to investigate coupling from the past exact sampling
  approaches. It would be amazing if we could get coupling from the past exact sampling working. Both for the
  disorder realisation and for the pair walk." BRIEF51 launched (astra, 5de45ab6); the sketch C1 to C5 in the
  brief (the infinite exterior as the past; nested Weyl discs as the bounding set; retrospective sampling;
  Abel averaging as regeneration under resets; the sign structure of the averaged pair walk and the tilted
  field law) is the owner model's and is unrefereed. Sonnet literature sweep launched (LIT_cftp.md).
- 2026-12-05. REVIEW_T6c (astra; one pass; mm): MM1 correct after repair (mm-spatial (c)(iii) gains the field
  pullback; (a): the insulated resolvents are complex symmetric), MM2 correct (a proof step corrected), MM3
  correct after repair (a parenthesis), MM4 to MM6 correct. A Sonnet agent applies the repairs.
- 2026-12-05. REVIEW_T6c repairs applied to mm-spatial (statement completed; q-abel becomes a dependency), mm-spectrum, mm-cutoffs, mm-forgetting; STATUS_CHANGES row.
- 2026-12-05. LIT_cftp.md (Sonnet sweep; thin: six abstracts opened): no prior use of coupling from the past,
  perfect simulation, retrospective sampling or randomised truncation for random Schrödinger operators found;
  no explicit hyperbolic contraction rate for the lattice Schur map found. The author of REPORT51 was sent
  the note and asked for a minorisation (multigamma coupling) for true coalescence.
- 2026-12-05. REVIEW_T6b (sol; one pass; tn, sp): all items correct, five after repair. Statements that
  change: tn-bases (a) (the Chebyshev bound is for s > 0), sp-stationary (f) (a connected finite patch; the
  counting-density claim fails on disconnected patches; a remark's claim false at N = 1), sp-words (b), (d)
  (the Gaussian cost named). The exact replay confirmed all four cubic witnesses at b = 8 − iγ. A Sonnet
  agent applies the repairs.
- 2026-12-05. REVIEW_T6b repairs applied (tn-graded, tn-bases, tn-grid, sp-stationary, sp-cubic, sp-words); tn-bases gains the dependency s-rate; STATUS_CHANGES row. The supplemental pass T6 is complete (parts a, b, c).
- 2026-12-05. REPORT48 landed (sol): the tensor-train evolution in time, organised by diamond shells. PROVED
  (unrefereed): the residual certificate with coefficient defects and jumps; patch radii 15, 17, 18 through
  Jt = 6, 7, 8 at probability error 10^{-3}; a factorial bound for the weight beyond the first Schmidt term
  across a diamond cut (rank-one exterior at r = 30, 37, 48 through Jt = 4.7, 6, 8); FALSE: the exterior vacuum
  is not in general an exact Schmidt vector. NUMERICS: the implementation lost error control at the first
  mesh point of the full-patch run (vacuous bound at Jt = 6); the only reliable spectra are at Jt = 0.5 and 1
  on B_7 (ring ranks 6, 16, 18, 13 at squared discard 10^{-3} for rings 0 to 3 at Jt = 1; more than 128 terms
  at 10^{-9} on ring 1). Growth against the orbit basis unresolved. Note of the owner model: a ring cut crosses
  8r + 4 bonds, so a ring rank χ only forces a bond dimension D ≥ χ^{1/(8r+4)}, which is below 2 for every
  measured value; the shell-ordered train is not the owner's PEPS (the author says the same), and REPORT49 is
  the test of that. Referee: astra (b32606bd).
- 2026-12-05. Transcription fc (9 nodes, REPORT38) landed; NODEMAP rows fc-curve, fc-budget corrected (26 rows in the checker's table, 18 printed; the count of sinc pairs). Sonnet audit launched.
- 2026-12-05. REPORT50 landed (sol): collective Gaussian modes. PROVED (unrefereed): by the bipartite symmetry
  the dwell Gram matrix is real and the anomalous matrix is its negative; after the mean displacement the
  uniform field mode is exactly in its vacuum; the optimal Gaussian occupation (sqrt(1+4n) − 1)/2 needs no
  near-Gaussian assumption; on a connected finite patch, freezing two or more modes leaves a mean occupation
  that grows at least linearly, even in a moving Gaussian frame (an obstruction). NUMERICS: at Jt = 4.7 (2,000
  fields) 62, 152, 251 squeezed modes for 90%, 99%, 99.9% of the trace; shell harmonics ordered from the launch
  site capture 93.1% at rank 64 against 93.8% for the optimal modes; late-time ranks sensitive to the volume.
  No Gaussian basis tested extends the certified curve. Referee: astra (fb592e97).
- 2026-12-05. REPORT51 landed (astra): coupling from the past. PROVED (unrefereed): at height b > 0 the
  backward shell elimination converges and the revealed shells give nested operator balls (rectangular
  diamond couplings included) of diameter at most 4c²b⁻³(1 + b/(8J))^{−2(n−1)} after n layers, valid for every
  continuation of the field; a retrospective sampler outputs the escape indicator and the landing site of the
  infinite plane with the exact Abel-averaged law at any positive clock rate (one Poisson age, the factorial
  cut bound); a random-level estimator is unbiased with finite second moment; at the plateau no algorithm that
  queries finitely many values of the iid field can output a site with its prescribed nonzero quenched plateau
  weight (obstruction, also modulo Gaussian-null sets); a returning pair cylinder of negative weight excludes
  a positive law on labelled pair histories; the tilted field law at fixed height admits exact rejection
  sampling and, on a finite connected patch, a two-sweep heat-bath coupling from the past (constants depend on
  the volume). FALSE: a positive one-shell minorisation, already on a chain (factor ‖T‖²/(b² + ‖T‖²)); two
  scalar steps have an explicit common component; several matrix layers open. NUMERICS (σ/J = 2.309, R = 10):
  width-10⁻³ per-field enclosures first reached at diamond radii 11–16, 30–42, 66–74, 130 at λ/J = 1, 0.3, 0.1,
  0.03 (32, 12, 4, 2 fields); sampled infinite-plane escape 0.00001897(157), 0.002533(393), 0.02888(480),
  0.1015(122); on four matched fields at 0.1J the open radius-11 patch underestimates the escape by between
  0.01020 and 0.01090 (enclosed on those fields); 18.5 s and 207 s per field at 0.1J and 0.03J. Sketch
  corrections: the ball encloses more than the physical exterior laws; continuous states can coalesce under
  another coupling; debiasing gives an estimator, not a landing sample. Referee: sol (d631c02e).
- 2026-12-05. Audits fc and fm landed (Sonnet). fc: no error of substance (0 A, 1 B, 6 C); all 18 rows of the
  table, the nine Taylor fractions and the Hankel numbers match the referee's files digit for digit. fm: 2 A
  (fm-tree (g) lacked the disorder average; fm-open asserted an equivalence no source states), 3 B, 14 C, all
  corrected from the sources. Neither audit found new mathematics among the supplied passages; no supplemental
  referee pass for fc or fm. Owner's decisions appended to both audit files; dictionary departures extended.
- 2026-12-05. REVIEW48 (astra; one round): items 2, 3 correct; item 1 correct after repair (the split residual
  needs coefficients supported by the cell projection); item 4: the vacuum is not a Schmidt vector (cubic entry
  iwz³/6), the refutation correct; item 5 numerics after repair (REPORT48 attributed the 4.700 witness to the
  wrong orbit list: it has 13,681,815 active orbits propagated to 17/8); item 6 not proved. No new enclosure.
  Prefix `tt`, seven rows (tt-patch, tt-diamond, tt-ranks, tt-vacuum checked: the factorial comparisons and the
  cubic entry reproduced exactly). Sonnet transcription launched.
- 2026-12-05. REVIEW50 (astra; one round): items 1, 2, 3, 5 correct; 4 and 6 correct after repair (wording of
  the sampled ranks; the exact zero mode in the counts). Matched fields show that the difference between the
  triples at 4.7 is sampling, and that the late spectra depend on the volume (408/590/621 against 505/942/1065
  at Jt = 64 on sides 25 and 33). No new certificate. Prefix `cg`, eight rows. Sonnet transcription launched.
- 2026-12-05. Owner's question: has the Möbius/Weyl-disc structure been observed before for the 2D model?
  Preliminary answer from memory given (classical in 1D, strips, trees; radial shells: Sadel); Sonnet sweep
  LIT_moebius.md launched to check it.
- 2026-12-05. Owner: "The key unlock about diamonds: look at each edge at large r: if we contract along a
  diagonal we have a full regular transfer operator ... I assume the moebius interp still holds for the diagonal
  transfer operator acting from down-left to up-right?" Answer given: yes; on diagonal layers the inter-layer
  hopping is −J(1 + S) at every step, no bond lies inside a layer, the boundary Green operator obeys
  G_r = (σV_r − z − J²(1+S)G_{r+1}(1+S)*)^{-1} on the fixed space ℓ²(ℤ); 1 + S is not boundedly invertible, so
  there is no transfer matrix but the Möbius map needs none; the diamond is four such edges and four corners.
  BRIEF52 written and launched (author sol, 2bcc2e27): the half-plane map, the corners with an explicit bound,
  compressibility of the boundary operator (off-diagonal block ranks), a fast compressed certified sweep at
  λ = 0.1J, 0.03J, 0.01J, the cylinder at 45 degrees. The author of REPORT49 was told of the regular edge
  operator (steer); the sweep LIT_moebius was extended (diagonal layers, Richter–Werner, compressed Schur
  complements).
- 2026-12-05. paper/open.tex (items 1 and 11) and summary/summary.tex (R9 and "What is not achieved") updated
  to the horizon 4.700 of fc-curve and to "no result is a draft"; four entries in paper/ledger/corrections.md.
  paper/campaign4.tex: paragraphs for fc and fm.
- 2026-12-05. LIT_moebius.md landed (Sonnet; first part). The Schur/Möbius map on boundary Green matrices for
  a graph cut into spheres, rectangular blocks included, with a Finsler contraction and backward convergence,
  is Froese–Hasler–Spitzer 2006 (Theorem 3.6, read through their review arXiv:1004.4843); Sadel
  arXiv:1903.10114 has the diamond shells of ℤ^d with nested scalar Weyl discs. Not found: an explicit
  per-shell operator rate, a per-realisation enclosure with a stopping rule, exact sampling. Corrections to
  the owner model's recollections recorded in the note and relayed to the owner (in particular: Im G → 0
  excludes only absolutely continuous spectrum; pure point needs Im G = O(b)). The referee of REPORT51 and the
  author of REPORT52 were pointed to the note. The diagonal-layer part of the sweep is still running.
- 2026-12-05. REPORT49 landed (astra): the owner's radial PEPS, implemented (site PEPS with D falling with the
  shell, local gates, double layer contracted outward on angular MPS rings), and the tree with
  environment-chosen truncation. NUMERICS (open 25², σ/J = 2.309, R = 10, against 4,096 diagonalised fields):
  some tested profile within 0.001 of the reference at every integer Jt from 1 to 8 (at 8: D = 4, 3, 2 on
  3, 4, 6 shells, χ = 16, 9, 4; 0.0069824 against 0.0064631(607); 152 field equivalents), none at 10, 12, 16;
  0.01 at 16 at 720 field equivalents. The author's own controls: the agreement at 8 partly cancels a
  discretisation error against a truncation error (squared norm 0.039; P_1 0.880 against 0.712); two of 70
  cells beat a plain sample of equal cost; a Chebyshev sampler is five times cheaper than the diagonalisation
  billed. Edge and corner ranks measured separately (equal maxima); reusing the edge wiring is exact, tying
  the edge tensors worsened Jt = 16. Tree: improved 25 of REPORT47's 27 errors; beat matched sampling in
  5/27 (16²) and 2/27 (32²); on fresh designs 6.10 and 6.82 times the plain RMS error. PROVED (unrefereed): a
  factorial bound for the diamond Schmidt tail; the root error of the tree as an exact sum of local residuals
  on mixed-environment tests. No repeatable advantage over sampling. Referee: sol (e215c7dd).
- 2026-12-05. REVIEW51 (sol; one round): items 3, 4 correct; 1, 2, 6 correct after repair (the energy integral
  with a corrected full-width budget; the finite-bit proof of the sampler accounts for clock and comparison
  precision; the arithmetic of the certificate replaced by a verified-residual prescription with directed
  rounding); 5 correct (one-step uniform minorisation false, as the report says); 7 an estimate. The referee's
  own directed-rounding implementation verified all 50 archived stop intervals for the frozen inputs and every
  continuation, and the bracket [0.0102037712, 0.0108913304] for the mean patch deficit on the four matched
  fields at 0.1J. New deterministic corollary: A_10(0.03J) ≤ 0.818338148. The structure is attributed to
  Froese–Hasler–Spitzer and Sadel; the explicit ball diameter, the stopping enclosure and the exact sampler
  are the additions. Prefix `cp`, eleven rows (cp-certificate checked). Sonnet transcription launched.
- 2026-12-05. Transcription tt landed (seven nodes); NODEMAP row tt-numerics corrected (the snake run misses
  the test from its first mesh point; its bound becomes vacuous later). Sonnet audit launched. An error of
  the owner model: the follow-up for the literature sweep (diagonal layers) was sent to the transcriber of tt
  instead, which wrote a thin section 7 over LIT_moebius.md; the sweep's sections 1 to 6 were lost from disk.
  The thin draft is kept as LIT_moebius_section7_draft.md and the sweep agent was resumed to restore its note
  from its own record and to do the diagonal part properly. Until it lands, LIT_moebius.md holds section 7
  only; the referee of REPORT51 read the primary preprints itself (REVIEW51 section 9).
- 2026-12-05. LIT_moebius.md restored in full by the sweep agent (435 lines), with a proper section 7. Section 7:
  no Anderson or tight-binding work found with transfer matrices or recursive Green functions on (1,1)
  layers in the Green-operator form (not found is not proof of absence); Schulz-Baldes arXiv:2211.05029
  allows non-invertible blocks and infinite fibres but needs closed ranges, which fail for 1 + S; Sadel and
  Froese–Hasler–Spitzer need finite shells; Richter–Werner (J. Stat. Phys. 82 (1996)) mention the
  two-dimensional construction in one sentence and refer to Richter's thesis, which is not online; ranks of
  hierarchical compressions of Schur complements: bounded for the 2D Laplacian, "poorly understood" for
  wave problems (Gatto–Hesthaven), nothing on disordered lattices.
- 2026-12-05. Transcription cg landed (eight nodes; test and check clean for cg). Sonnet audit launched with
  the writer's flagged passages (four supplied passages in cg-obstruction; the plane trace-class reading
  in cg-gram). Audit tt landed: nine corrections (0 A, 1 B, 8 C); owner's decisions appended to
  consolidation/audit/tt.md (no dependency added to tt-certificate; tt-ranks Setting names the truncated
  evolution; tt-vacuum stays checked); no supplemental pass.
- 2026-12-05. REVIEW49 (sol; one round) on REPORT49: item 1 correct (the 6^r constant follows; REVIEW48's
  bound is stronger); 2, 3, 4 correct after repair; 5 not proved. Record: the profiles that passed 0.001 at
  each integer time through 8 were selected per time against the reference (C/8, C/8, C/4, C/4, C/8, F/16,
  C/16, C/16); no single profile passed all eight; the sampler is 5.47 times cheaper per field than the
  diagonalisation billed; the claim that zero residual on all current-sibling tests suffices is FALSE
  (two Gaussians, root error (1 − 1/√2)²). Prefix `rp`, eight rows (rp-diamond and rp-propagation checked).
  Sonnet transcription launched.
- 2026-12-05. REPORT52 (sol) landed: the diagonal half-plane Möbius map on the fixed space with hopping
  −J(1 + S): nested balls, diameter ≤ 16J²b⁻³e^{−2κ(n−1)}, κ = log(1 + b/(8J)); unique shift-covariant
  stationary law; clean surface symbol −2/(z + √(z² − 4c_q²)), c_q = 2J|cos(q/2)|. FALSE: a one-layer
  operator-norm contraction at all heights (derivative norm 4J²/b²); a bounded inverse-hopping transfer
  matrix. Diamond = four edge incidences and four three-bond corner rows; distance m from the corners costs
  ≤ 8Jb⁻²e^{−κ(4m+1)}. Off-diagonal ranks ≤ ⌈log(2/(bε))/(2κ)⌉ uniformly in length and fields; sampled
  diamond ranks do not fall with radius (against the owner's expectation). Banded sweep reproduces
  REPORT51's stopping radii at λ/J = 0.1, 0.03 in 3.07 s and 33.36 s per field (against 18.5 s and 207 s);
  one field at 0.01 stopped at radius 202 in 538 s. All unrefereed. Referee: astra (12cbc568).
- 2026-12-05. The owner's question: "what do we know about the action of the averaged channel on fourier
  modes?" Answered from the record (translation covariance only in remarks; d-hopping, d-plateau give the
  blocks at strong disorder; k-moment and fc-budget give small q; p-pointwise gives the limit; cp-sampler
  gives Abel averages by sampling) with the owner model's sketch: blocks at fixed momentum transfer; the
  density transfer function F(q,t); the decomposition Φ_t = M_t·M_t* + (completely positive), M_t = E e^{−itH}
  a Fourier multiplier (the object of in-ko), which decays in time. BRIEF53 (astra, 2b4dddf9: blocks,
  multiplier, momentum kernel, all-time enclosure of the multiplier if reachable) and BRIEF54 (sol,
  1c4b80a6: F(q,t), certified table at finite times, all-time statements, Abel averages by the exact
  sampler). Sonnet sweep LIT_fourier.md launched (kinetic limit, analyticity of the averaged Green function,
  backscattering and forward peaks, Haken–Strobl, covariant channels).
- 2026-12-05. Audit cg landed: twelve corrections (3 A, 1 B, 8 C); the A corrections removed sentences that
  the sources do not print (a divisor in a proof step of cg-volume; a plane trace-class claim in cg-gram; a
  metaplectic parenthesis in cg-optimum). Owner's decisions appended; no supplemental pass. Transcription cp
  landed (eleven nodes; compiles); Sonnet audit launched with the writer's flags (unre-read supplied passages
  in cp-source, cp-tilt, cp-minorisation, cp-debias; dependencies on ft-costs, ft-positivity).
- 2026-12-05. LIT_fourier.md landed. Verdict: no rigorous effective description of the static averaged channel
  in Fourier space outside the kinetic limit and outside time-dependent noise; no time decay of E e^{-itH} with
  explicit constants at intermediate disorder (for the Gaussian law only Lipschitz continuity of the integrated
  density of states, Veselić 2011); the block decomposition is explicit in Kang–Schenker 2009 for Markov noise
  and not stated for the static channel; forward and backward peaks are physics and numerics only. Corrections
  to the owner model's recollections are listed in the note (Erdős–Yau is the continuum, d ≥ 2; Chen's lattice
  results are d = 3; the lattice diffusion paper is Ann. Henri Poincaré 8 (2007), d = 3).
- 2026-12-05. REVIEW52 (astra; one round) on REPORT52: items 1, 3, 4, 6, 7 correct; 2 both proposed properties
  false (counterexamples correct); 5 correct after repair (rescaling budget, underflow count); 8 odds not
  proved. All six boxes at λ/J = 0.1 and 0.03 replayed, every endpoint reproduced, stops 66, 66, 66, 74 and 130,
  130, times 2.91 s and 33.74 s; the 0.01 box audited without rerunning the solve. The seven intervals are
  certified for their frozen fields conditional on the audited binary64 rounding model. Prefix `dg`, nine rows
  (dg-halfplane checked). Sonnet transcription launched.
- 2026-12-05. The owner: "I would be happy to simulate the action of the averaged channel on a particle in a
  smeared initial state ... Could it be the difficulty of the escape prob is the wideband of the initial state
  and the sharpness of the box?" BRIEF55 (sol, d2eb9d82): the launch state as an energy filter, smeared
  launches and smooth detectors, the continuum family σ/J = Γ/w, where the project's localisation bounds hold
  in energy, a soft benchmark. Sonnet sweep LIT_continuum.md. The owner model's own sampled probe (not a
  result): theory/large_t/scratch55_probe/.
- 2026-12-05. The owner model's probe for BRIEF55 (sampled; 64 fields; open squares of side 31 and 41;
  scratch55_probe/summary_L31_L41.txt; side 61 with 24 fields still running) and a correction of its own
  sketch: the averaged energy distribution of ANY launch vector has variance Var_ψ(H_0) + σ² (exact), so a
  smooth packet is not a narrow energy filter at lattice-scale disorder. Sampled: packets at rest have mean
  energy ≈ −3.9J, standard deviation 2.2J, 11 to 13 per cent of their weight in |E| < 2J (δ_o: 47 per cent);
  plateau of the escape from B_10 on side 31 → 41: δ_o 0.223(9) → 0.306(12); width 2 at rest 0.110(4) →
  0.135(4); width 2 at the band centre 0.266(3) → 0.367(4); a smooth detector of the same scale moves with
  the patch in the same way; the approach in time has the same shape for every launch. BRIEF55 carries the
  correction and R55 was steered (energy-resolved object E[G(E+ib)ρG(E+ib)*] added to its targets).
- 2026-12-05. Transcription rp landed (eight nodes; compiles; no check error on an rp row). The writer flagged a
  general definition of the all-current-sibling test in rp-residual that the sources give only through the
  two-leaf example, and that ft-costs (c) states the patch inequality only for special cases. Sonnet audit
  launched with both points. NODEMAP row rp-contraction: "exactly if".
- 2026-12-05. Audit cp landed: eight corrections (1 A: the hypothesis b < J in cp-balls (d); 2 B; 5 C); every
  listed number agrees with REVIEW51; no supplied passage is new mathematics. Owner's decisions appended (the
  per-field sign counts at rates 1, 0.3, 0.03 moved out of the statement of cp-certificate); no supplemental
  pass.
- 2026-12-05. REPORT54 (sol) landed: density waves diagonalise the population map; sharp bound
  1 − F ≤ [2 − cos q₁ − cos q₂]·M₂; FALSE that pointwise Fourier limits imply tightness (continuity at 0 is
  needed); Cesàro and Abel limits exist at every q; deterministic grid of F(q,t) to Jt = 4.700 (many late
  large-q intervals vacuous); all-time floors at the benchmark: p_t(o) > 7·10⁻¹⁶, collision > 6.968·10⁻¹²;
  return plateau in [0.000011643517, 0.43920983]; sampled Abel ensembles and eight per-field intervals.
  Author's verdict: the return probability has the most leverage. Unrefereed. Referee: astra (22f7eab4).
- 2026-12-05. Audit rp landed: seven corrections (1 A: rp-residual restated in the referee's wording; 6 C); no
  supplied passage is new mathematics. Owner's decisions appended; no supplemental pass. Paper: paragraphs
  for tt, cg, cp added to paper/campaign4.tex.
- 2026-12-05. REPORT53 (astra) landed: the channel as a direct integral of contractions at fixed momentum
  transfer, positivity as a covariance kernel, fibre norms can underestimate the diamond distance without
  bound; |g_t(k)|² is exactly the specular atom of the zero fibre; computer-assisted enclosure of
  sup_k|g_t(k)|² at the benchmark to width ≤ 0.00953325 through J|t| = 27/8, below 0.01 on [71/32, 27/8]; all
  times: ∫|g_t|² dk ≤ min(1, C²(1+z)^{−2η}), η = w²/144 ≈ 0.037, C < 1.17, by a radial complex shift of the
  field (the owner model's shift with a profile b/(3+r) instead of a box; the bound reaches 0.01 only at
  Jt ≈ 7·10²⁸); time-mean-square decay uniform in k with an explicit weak rate, no energy atoms; limsup of the
  instantaneous supremum ≤ e^{−w²/8} ≈ 0.51; exponential decay uniform in k for σ/J > 4√(π/2) ≈ 5.01; FALSE
  that absolute values of paths give a bounded majorant at the benchmark; forward-bin enhancement of the
  plateau, P_∞(−k|k) = P_∞(k|k) ≥ 1 + ε(k)²/(4J²+σ²) on tori and on the plane for σ/J ≥ 11.85; the bridge
  formula of in-ko averaged walk by walk. The all-time width-0.01 curve for the instantaneous supremum was
  not obtained. Unrefereed. Referee: sol (d075079b).
- 2026-12-05. LIT_continuum.md landed. The 2D white-noise operator exists and its unitary group is the strong
  limit of the mollified ones (Gubinelli–Ugurcan–Zachhuber); the lattice operator with potential ε times the
  hopping converges on a torus in the sense of the lowest eigenvalues, after a shift ~ |log ε|, with no rate
  (Chouk–Gairing–Perkowski 2017, Thm 6.2); that the renormalisation is a phase is said by Debussche–Weber,
  not for the density matrix; no averaged continuum dynamics found; localisation in 2D open. Aizenman 1994
  is an explicit energy-dependent fractional-moment criterion that lists the Gaussian law; no threshold
  E*(σ/J) is printed anywhere; the sweep agent's own evaluation (unrefereed, a lead only) gives |E| ≳ 12.5J
  at σ/J = 2.309, where sampled diagonalisation finds essentially no states, and all-energy localisation for
  σ/J > 17.3 by adapting Schenker. Band-centre localisation length for box disorder W = 8: about 10 to 13
  sites, read off a figure of Cerovski et al. (±30%). Dynamical localisation is proved window by window in
  energy (Aizenman–Schenker–Friedrich–Hundertmark). No theorem on sharp against smooth detectors;
  Klein–Lenoble–Müller on Mott's formula needs a bounded density. Corrections to the owner model's
  recollections are in the note.
- 2026-12-05. REVIEW54 (astra) landed, one round: items 1, 3, 4, 6 CORRECT; 2 and 5 CORRECT AFTER REPAIR (the time
  average in the squared-norm claim; the real-component wording of the per-field intervals, with the imaginary
  intervals supplied). The implication "all Fourier limits exist ⇒ tightness" is false for lattice laws
  (continuity at q = 0 is needed): the owner model's sketch (D4) was wrong there. The referee reran the
  deterministic grid from scratch: all 216 rows reproduced byte for byte. It agrees that the return probability
  has the clearest long-time leverage and says plainly that the all-time floors (7·10⁻¹⁶, 6.968·10⁻¹²) establish
  neither tightness nor a macroscopic retained fraction. Prefix `df` (ten nodes).
- 2026-12-05. REVIEW53 (sol) landed, one round: items 1 to 5 CORRECT; 6, 8, 9 CORRECT AFTER REPAIR (the
  confinement hypothesis and sharper ranges on the plane; the compensation convention of the bridge expansion,
  with a direct proof; the integration model of the aperture algorithm); 7 correct as numerics. The 19-hop
  counts were recounted (byte-for-byte match), the integer and rational verifier rerun, and an independent exact
  Hermite calculation at Jt = 1/4, k = (π/2, 0) lies inside the reported disc. The envelope of the integrated
  beam reaches 0.01 only near Jt = 6.12·10²⁸ (the referee's figure). Prefix `fb` (twelve nodes).
- 2026-12-05. REPORT55 (sol) landed and REVIEW55 (astra), one round: items 1, 3, 4, 5 CORRECT; 2 and 6 CORRECT
  AFTER REPAIR (a rounded or truncated launch needs an initial pairing term in the backward certificate; the
  far-energy recursion contracts already for |E|/J > 15.75896759…). Accepted: the variance identity (averaged
  spectral variance Var_ψ(H₀) + σ² for every deterministic launch; the owner model's sketch (S1) refuted);
  ordinary-time convergence, with no time average, of the averaged expectation of every compact detector for
  every deterministic packet at every J, σ > 0; the packet certificates (no new endpoint); the Lorentzian
  energy selector with an exact-arithmetic exterior enclosure; the finite-query obstruction survives smearing;
  scalar shifts cancel at every cutoff and the weight above −3J is of order w⁻² along σ/J = Γ/w; an explicit
  fractional-moment bound for |E| ≥ 16J at the benchmark, where every launch has less than 2.74·10⁻⁶ of its
  averaged mass. Sampled: the plateau of the escape from B₁₀ still moves between sides 41 and 69 for every
  launch and detector (0.077(11) point, 0.028(3) width four at rest, 0.096(3) width four at the band centre;
  smooth detector 0.057(8), 0.020(2), 0.067(2)); no permanent settling within 0.01 through Jt = 8192. Prefix
  `wp` (ten nodes).
- 2026-12-05. Audit of `dg`: no severity-A correction, no new mathematics; owner's decisions appended; the
  NODEMAP row of dg-obstruction reworded (no strict contraction for 0 < b ≤ 2J; nothing claimed above).
- 2026-12-05. The owner asked to wind up: land and consolidate, then select the three most significant results
  and three conjectures. No further research briefs. Two independent nomination notes commissioned
  (NOMINATIONS_sol.md, NOMINATIONS_astra.md); the choice is the owner model's.
- 2026-12-05. The owner model's probe at side 61 finished (24 fields; sampled, unrefereed, superseded by
  REPORT55's larger runs): plateau of the escape from B₁₀ for the point launch 0.223(9), 0.306(12), 0.357(25) at
  sides 31, 41, 61; width two at rest 0.110(4), 0.135(4), 0.162(7); width two at the band centre 0.266(3),
  0.367(4), 0.456(6); the plateau of the second moment grows with the side for every launch (point launch
  77(3), 117(4), 194(14)). `scratch55_probe/summary_all.txt`.
- 2026-12-05. Wind-up. Prefixes `fb` (12 nodes), `df` (10), `wp` (10) transcribed and audited. Audits: `fb` two
  severity-A corrections (the amplitude ceiling of fb-temporal recorded as a bound on the square, in the graph
  row and in the review record), `df` one (a digit of the table of df-grid), `wp` two (an unsupported clause
  of wp-certificate (b4); the square B_β of wp-far replaced by a ball). No new mathematics among the supplied
  steps in any of the three; no supplemental referee report; no change of status. `dag.md`: 508 nodes (375
  accepted, 37 checked, 18 conjecture, 35 open, 26 numerics, 17 input), check passes.
- 2026-12-05. Ledger parts J, K, L for the prose of the fourth campaign (428 rows); 29 sentences corrected
  (`paper/ledger/corrections.md`): hypotheses and scope dropped in the prose, two citations moved, the
  threshold of fb-strong written 5.0133 and not 5.01, the end of the enclosure of fb-enclosure (7/2), the
  relaxation bound of fc-relaxation stated with its stop and its doubling. No headline number was wrong.
- 2026-12-05. The figures that open the divisions are cut into page-sized pieces (`tools/dag.py`; four of
  them ran off the page, two already at the previous commit); the table of sources is split in three.
- 2026-12-05. Two literature checks for the selection (`LIT4_timelaw.md`, `LIT4_structure.md`, `LIT4_verify.md`):
  the September 2026 preprint on pure point spectrum covers the uniform law only and claims no dynamical
  localisation; Ivanov–Ostrovsky–Skvortsov (2009) have a linear Mott scale and an unexplained ln² scale in the
  far tail, no time-domain statement and no limit law.
- 2026-12-05. `HIGHLIGHTS.md`: the owner model's selection of three results (the bridge clock; convergence
  without a time average at every disorder; the plateau channel in diamond norm) and three conjectures (one
  rate at every disorder; the bridge clock on the plane at fixed disorder; Mott's law in the time domain).
