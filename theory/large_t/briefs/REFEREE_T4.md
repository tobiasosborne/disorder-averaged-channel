# Brief for the second supplemental referee report (REVIEW_T4)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md` first, then
`theory/large_t/briefs/REFEREE3.md` (your general duties as a referee; points 1, 2 and 5 apply here) and, as a
model of what is wanted, `theory/large_t/REVIEW_T3.md`.

The node files `nodes/<id>.tex` are transcriptions of refereed reports. The transcribers (a different model from
you and from the authors of the reports) in places supplied a step, a formula or a reading that is in neither
the report nor its referee report, and the transcription audits (`consolidation/audit/<prefix>.md`, sections
"Unresolved" and "Owner's decisions") could not settle some passages. Mathematics supplied in transcription has
not been read by a referee. You are that referee. For each item below: read the passage of the node, the
corresponding passages of the report and of its referee report, and rule.

Verdict per item: CORRECT (the passage as it stands in the node is true and proved by what is written, or by what
the sources contain); CORRECT AFTER REPAIR (write the repair out in full: the corrected sentence or step, with
constants); NOT PROVED (say what is missing and what the node should say instead); FALSE (counterexample, and
the corrected statement). For each item also answer: **does the statement of the node change?** If a statement
of an accepted node is false as written, say so plainly; that is the most useful thing you can find.
A confident, plausible, wrong claim in the record is the project's only real failure.

Check each use of an earlier node against its file. Where a formula can be tested exactly or deterministically,
test it and keep the script under `theory/large_t/reviewT4_scratch/`. Sampling decides nothing.

## Q. Nodes of prefix `qa` (sources REPORT29.md, REVIEW29.md; audit `consolidation/audit/qa.md`)

- **Q1. `qa-vacuum` (b).** The dilation with a time flag on the window is the transcriber's reading (remark
  "Reading"); `d-memory` (a) is a statement at a fixed time. Is (b) as stated proved by REPORT29 and the nodes it
  cites? Is the reading the only one compatible with the report, and does it strengthen the statement?
- **Q2. `qa-rank-one`.** The exterior space X (a rectangle for s_m, the plane for s_∞) is not specified by the
  report (Reading (ii)). Is the statement true with the node's choice, and with the other natural choice?
- **Q3. `qa-annulus` step 1.1 and `qa-core-tail` step 1.2** use the checkerboard argument of `qc-conditioned` (a)
  as a method, for projections other than the row for which that node states it. Does the argument transfer as
  used? Write the transferred step with its hypotheses.
- **Q4. `qa-kernel` and `qa-vacuum`**: the single-column bound (4a)^n/n! is said to be derived as in `d-hopping`,
  which displays (8a)^k/k!. Derive the bound used, with its constant, from what `d-hopping` proves.
- **Q5. `qa-tests`, Reading (v)**: "the report's test ranges over all Hermitian". Is the statement proved for the
  class of tests the node states?

## C. Nodes of prefix `cw` (sources REPORT31.md, REVIEW31.md, REVIEW31b.md; audit `consolidation/audit/cw.md`)

- **C1. `cw-chart` step 2**: `w'_i = c/(v_i − ζ)` with c and ζ undefined in the report; the node writes c and
  leaves ζ undefined. Supply the definitions under which the step is true, and check the step.
- **C2. `cw-window` steps 2.2 and 2.4**: the itemisation of the report's coefficient 5 is the transcriber's
  (Reading (iii)); the total is the report's. Is the itemisation correct, and does the total 5 hold?

## F. Nodes of prefix `ft` (sources REPORT30.md, REVIEW30.md, `scratch30/`, `review30_scratch/`; audit `consolidation/audit/ft.md`)

- **F1. The constant A_2 = ‖𝓛 b_cur‖² of `ft-certificate` (e).** REVIEW30 (c), line 47, prints its denominator
  as 125·10^28; the author's `gram.out` has 125·10^31 (same numerator 1588547253616681467450970544605799). The
  node `ft-enclosure` follows `gram.out`. Which is right? Recompute A_2 exactly and say whether the fourteen
  endpoints of `ft-enclosure` were computed with the right value.
- **F2. `ft-costs`, proof of (e)**: the conversion from σ-time to J-time written out by the transcriber
  ("σh = J, …"). Check it and the displayed bound it leads to.
- **F3. `ft-costs`, proof of (d)**: it cites a step of the proof of `ft-positivity` (the half-plane bound in the
  dominant coordinate), not one of its statements. Is the step, as used, proved there?

## T. Nodes of prefix `tp` (sources REPORT33.md, REVIEW33.md; audit `consolidation/audit/tp.md`)

- **T1. `tp-criteria`, remark "Repair"**: the transcriber composed a single finite test for the Abel-excess
  hypothesis, `[e(e_d + 2e^{−H_−} + Ex_d) + f_1(S_*)]/(1 − f_2) < f`, from four statements of REVIEW33 (line 185
  and around). The owner moved it out of the statement. Is it a correct sufficient test for the conclusion
  `T_f(d) > S_*/σ`? If so, write the statement and its proof in the form in which it may be put back.
- **T2. `tp-shear` (b)**: the arithmetic of the height cap is the transcriber's:
  `Σ_m − Σ_i − Σ_j ≥ −Σ_♯ − 2(Σ_♯ − 𝓗 + k_s log V_♯)`, leading to `B = 3Σ_♯ + 2k_s log V_♯`. Check it against
  the two sentences of REPORT33 section 5 it expands.
- **T3. `tp-current` step ⟨1⟩4**: the proof of the width schedule, written from REVIEW33 section (f) and
  REPORT33 section 9 D. Is it a proof of what the statement says about the schedule ("gives no growth rate")?
- **T4. The transcriber's readings** in `tp-abel` (the static site density as the density of the squared-mark
  measure; the Abel site density as (η/π)E|G_ox|²), `tp-bridge` (the normalisation of the real tilted column
  operator used for v(E)), `tp-energy` (D_c replaced by D_E = 4 + (|E| + W)/h outside the band), `tp-criteria`
  (the explicit forms of 𝒴_d and p_box and the definition of the Abel excess Ex_d). For each: is the statement
  true under the reading, and is the reading what REPORT33 and REVIEW33 mean?

## Output

Write `theory/large_t/REVIEW_T4.md`: a verdict table (item, node, verdict, statement change?), then one section
per item with the passage examined, the check, and any repair written out in full so that it can be copied into
the node. Do not edit `nodes/`, `reviews/`, `dag.md`, `paper/`, the reports or the earlier referee reports. No git
commands that change the repository. No subagents. Other agents are writing node files with prefixes `cf`, `jc`,
`cr` at the same time; errors of `tools/dag.py check` on those rows are not yours.

Your final message: the verdict table, and the list of statements that change.
