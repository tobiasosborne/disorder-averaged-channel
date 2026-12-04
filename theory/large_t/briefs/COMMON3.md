# Campaign 3: common brief (read first)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`.
Subject: the disorder-averaged evolution Φ_t(ρ) = E[e^{-itH} ρ e^{itH}], H = −J A + σ diag(v), v independent
standard Gaussians, on the square lattice (and, where a brief says so, on other graphs).
Notation: h = J/σ, ℓ = log(1/h), M = 1/√(2π), d = R+1; P_R(t) = averaged probability outside the square of
radius R; Q_d = the same for the half-plane at distance d; a bar is the average over [0,T]; "plateau" = T → ∞.

## Read before working
1. `CLAUDE.md` (the rules of the project; they bind you).
2. `dag.md` (one row per result, with status; only `accepted`/`checked` rows are proved).
3. `dictionary-body.tex` (notation; use it, and say so where you must depart).
4. The node files `nodes/<id>.tex` and source reports `theory/large_t/REPORT*.md`, `REVIEW*.md` named in your brief.
   `paper/paper.pdf` (505 pages) has everything typeset; its divisions "Results" and "How the results fit together"
   are the fastest orientation. `paper/open.tex` lists open problems and closed routes: do not retry a closed route
   in the form recorded there without saying what is different.

## What counts
- A confident, plausible, wrong claim is the only real failure. A report that proves less but is right is worth
  more than one that claims more. Say exactly what is proved, under which hypotheses, with which constants.
- Gaussian disorder only. Results analytic and effective: every constant explicit, every threshold explicit
  (ugly constants are fine). Sampling may be used to discover and to test, is labelled as sampled wherever it
  appears, and is never a certificate. Deterministic computer-assisted steps (exact or interval arithmetic) are
  allowed when the script is saved and the statement says what was computed.
- No asymptotics from tiny systems: two- and three-site systems only as labelled checks of a formula or of code.
  Evidence about the lattice comes from two-dimensional patches.
- When the hoped-for structure fails, do not retreat: identify the structure that is there, prove what it gives,
  and state the obstruction as a result (with a proof or a counterexample).
- A reduction of a statement to a well-posed combinatorial or one-dimensional analytic problem is an acceptable
  end point, if the reduction is proved and the remaining problem is stated exactly.
- You may use up to the whole machine for numerics (12 cores, 30 GB), but other workers share it: keep any single
  job to at most 4 cores and 6 GB unless your brief says otherwise, and `nice -n 10` everything.
- Do not edit `nodes/`, `dag.md`, `paper/`, `dictionary*`, `reviews/`, `consolidation/` or any existing report.
  Write only your own report and your own scratch directory. Do not run git commands that change the repository.
- No external services with personal details; no registration anywhere. Literature may be consulted on the web
  with a generic client; cite precisely and say at what level you read each reference (full text / abstract /
  from memory).

## Format of the report (Markdown, at the path named in your brief)
1. **Summary** (one page): each result as a numbered statement with hypotheses and constants, and for each its
   state: PROVED (full proof below), PROVED MODULO (name the exact missing estimate), CONJECTURE (with your
   subjective odds), REFUTED (with the counterexample), or NUMERICS (sampled).
2. **Notation**, with a table of any departure from the dictionary.
3. **Proofs** in structured form: statement, then numbered steps ⟨1⟩1, ⟨1⟩2, … (sub-steps ⟨2⟩1 …), each a claim
   followed by its justification; cite earlier results by their node id (e.g. `w-window`) and say exactly which
   part is used. A referee of a different model will check every step, so no step may say "standard" or
   "similarly" for something that is not written out.
4. **Checks**: closed-form or exact reproductions of constants; scripts saved in your scratch directory with the
   command lines; sampled tests labelled as such.
5. **What failed and what is there instead.**
6. **What to do next**, with subjective odds.
Your final message should be a ten-line abstract of the report, with the path of the report.
