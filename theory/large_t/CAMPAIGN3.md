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
