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
