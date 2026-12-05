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
