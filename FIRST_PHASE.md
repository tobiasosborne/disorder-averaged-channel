# The first phase: literature database, benchmark and north star

This file is the project's README as it stood before the consolidation of 4 December 2026, kept as
written. It describes the first phase, which used a **uniformly distributed** potential of width W and
compared 29 known methods against sampled reference data. The analytic results of the second phase
(Gaussian potential) are described in [`README.md`](README.md). Three things differ from what this file
says: `theory/REGISTER.md` is now history and [`dag.md`](dag.md) replaces it; the files in `refs/`, the
raw arrays (`*.npz`), the citation-graph cache and the virtual environments are not in the repository
(see `.gitignore`); and the chat transcript under `sessions/` is not published.

State of the project on 2026-12-04 (updated the same day after filing the chat session of 3–4 December).

The object is the disorder-averaged channel ρ(t) = E[e^{−itH} ρ(0) e^{itH}] for lattice Hamiltonians with static
disorder. The question is which methods compute physical observables from it, in which time regime, and with what
bound or estimate of the error against the exact value.

## What is here

| path | what it is |
|---|---|
| `litdb/` | Literature database of methods (physics + mathematics): 693 method entries, 240 frontier items (open problems, "not found" verdicts, prior-art checks), 1,909 references of which 1,695 are confirmed against Crossref. Twelve entries (`u1-*`) are internal results from the chat session of 3–4 December and one external claim, flagged as such |
| `litdb/INDEX.md` | Human-readable index by method family, with rigour level, error control and benchmark coverage per entry |
| `litdb/methods.jsonl`, `litdb/litdb.sqlite` | The database itself (schema in `litdb/SCHEMA.md`; full-text search table `methods_fts`) |
| `litdb/COVERAGE.md` | Audit of every entry: tried in the benchmark / not applicable (with reason) / not tried |
| `bench/SPEC.md` | The benchmark: 2D Anderson model, disorder-averaged escape probability from a box as a function of time |
| `bench/methods/Mxx_*/` | 29 dedicated calculations, each with `REPORT.md`, `results.csv` and code |
| `bench/METHODS_TABLE.md` | **Table of methods: error control, trustable regime, failure mode, cost, scorecard by disorder × time** |
| `bench/EVAL.md`, `bench/FRONTIER.md` | Central re-scoring of every method against the reference; per-cell frontier |
| `NORTH_STAR.md` | **The regime that would unambiguously go beyond all known methods, with a ladder of intermediate rungs** |
| `theory/REGISTER.md` | **Register of analytic results and leads for the attack on the north star**: every theorem-level statement we hold about the averaged channel, with assumptions, stated error control and how far it has been checked |
| `sessions/2026-12-04_chat_session/` | The user's separate chat session on the Kurečić–Osborne sequel (exact channel formulas, strong-disorder theorems, time-domain calculations): raw archive, read-only, plus a file map |
| `refs/` | Local copies of key papers (Kurečić–Osborne; the OpenAI manuscript claiming pure-point spectrum in 2D) |
| `artifact/` | Sources of the interactive page "Anderson Escape Atlas" (snapshot of the benchmark before the session was filed) |

## Headline findings

1. **Only sampling works everywhere at finite time.** Propagating individual disorder realisations with exact
   locality and averaging gives every cell of the grid (W = 1–16, R = 0–10, t ≤ 256, and t ≈ 10³ at modest cost) with
   a probabilistic certificate.
2. **Every deterministic error bound stops between t = 1 and t = 4** (times in units of the inverse hopping), for
   every disorder strength. Exact series, polynomial chaos, tensor networks in space and in time, moment-problem bounds
   and semidefinite relaxations all fail at the same place for the same reason: n retained terms resolve times of order
   n / bandwidth, and the averaged state is not compressible (rank ≈ 11,000 at W = 16, t = 64).
3. **Approximations without sampling are accurate only at weak disorder or short time, and none has a trustworthy
   error estimate.** Kinetic theory, the coherent potential approximation, the self-consistent theory and the σ-model
   agree with the reference within 0.01–0.02 at W ≤ 2 up to t = 64; none of 18 sampling-free methods is within 0.01 in
   any of the 8 non-trivial cells with W ≥ 8, R ≥ 3, t ≥ 32.
4. **The infinite-time limit is uncontrolled below W ≈ 58.** Large-box diagonalisation gives plausible plateaux at
   W = 8 and 16 and only a guess at W = 4; there is no rigorous two-sided statement, and the known rigorous routes
   (fractional moments, finite-volume criteria, stationary convex relaxations) are far from applying. A manuscript
   of September 2026 claims almost-sure pure-point spectrum for exactly this model at every W; it is unverified and
   gives no rate or constant (`theory/REGISTER.md` §9).
5. **The hard regime is intermediate disorder, box comparable to the localisation length, long and infinite time.**
   The north star is a certified curve for W = 8, R = 10 on all of [0, ∞] to 0.01; see `NORTH_STAR.md`.
6. **The literature contains no benchmark of this kind.** We found no published escape-probability curve for the 2D
   Anderson model with error bars, and no error bound for the averaged channel other than operator-norm (Wt)-type
   bounds and the kinetic-limit theorems, which carry no explicit constants.

## Using the database for novelty checks

```
python3 -c "import sqlite3; [print(r) for r in sqlite3.connect('litdb/litdb.sqlite').execute(\"select id, name from methods_fts where methods_fts match 'cumulant'\")]"
grep -i 'polynomial chaos' litdb/methods.jsonl
grep -i 'never applied\|not found' litdb/frontier.jsonl
```

An idea is plausibly new if it matches no entry in `methods.jsonl` and is not refuted by an item in `frontier.jsonl`.
Because paper-level recall of the sweep was measured at 54–74%, a "not found" from the database should be followed by
a targeted search before any novelty claim. The frontier items record the confidence of each "not found" verdict.

## Regenerating

```
cd litdb && python3 build_db.py && python3 coverage_report.py     # merges raw/, raw2/, coverage/ (uses cached Crossref lookups)
cd bench && .venv/bin/python evaluate.py && .venv/bin/python frontier.py
```

## Known limitations

- Each benchmark worker had one niced CPU core and a modest budget: the results map where each method's error control
  ends, not the best number a large computation could produce.
- Long-time reference intervals are wide (half-width 0.03–0.11 at W ≥ 8, t ≥ 64); enough to separate success from
  failure here, not enough to score a future method at the 0.01 level without tightening.
- Workers were language-model agents. Their reports were reviewed and their numbers re-scored centrally against the
  reference (no "rigorous" interval was found to miss it), but derivations inside the reports were not independently
  re-derived. In particular the reading of the Kurečić–Osborne equations in M29 should be checked by the authors (the session manuscript
  independently recovers their Eq. (37), see register entry AM-2).
- Fourteen low-priority applicable ideas were not run and 39 were run only as a close variant (three of medium
  priority: dynamical low-rank evolution and disorder-averaged iPEPS, both expected to fail for the incompressibility
  reason found in M20, and the analytic use of the Hermite block continued fraction at zero frequency, which is a lead
  for the north star rather than a benchmark method). They are listed in `litdb/COVERAGE.md`.
- The results filed from the chat session of 3–4 December (`theory/REGISTER.md`) are proofs and calculations written
  by language-model agents for Gaussian disorder; none has been independently checked here yet.
- Quantum algorithms were analysed, not simulated.
