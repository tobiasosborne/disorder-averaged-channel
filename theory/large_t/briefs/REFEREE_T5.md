# Brief for the third supplemental referee reports (REVIEW_T5a, REVIEW_T5b)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md` first, then
`theory/large_t/briefs/REFEREE3.md` (your general duties as a referee; points 1, 2 and 5 apply here) and, as a
model of what is wanted, `theory/large_t/REVIEW_T4.md`.

The node files `nodes/<id>.tex` are transcriptions of refereed reports. The transcribers (a different model from
you and from the authors of the reports) in places supplied a step, a formula or a reading that is in neither
the report nor its referee report, and the transcription audits (`consolidation/audit/<prefix>.md`, sections
"Unresolved" and "Owner's decisions") could not settle some passages. Mathematics supplied in transcription has
not been read by a referee. You are that referee. For each item of YOUR PART (named in your task): read the
passage of the node, the corresponding passages of the report and of its referee report, and rule.

Verdict per item: CORRECT (the passage as it stands in the node is true and proved by what is written, or by what
the sources contain); CORRECT AFTER REPAIR (write the repair out in full: the corrected sentence or step, with
constants, so that it can be copied into the node); NOT PROVED (say what is missing and what the node should say
instead); FALSE (counterexample, and the corrected statement). For each item also answer: **does the statement
of the node change?** If a statement of an accepted node is false as written, say so plainly; that is the most
useful thing you can find. A confident, plausible, wrong claim in the record is the project's only real failure.

Check each use of an earlier node against its file. Where a formula can be tested exactly or deterministically,
test it and keep the script under your scratch directory. Sampling decides nothing.

## Part a (referee: gpt-6.2-sol). Output `theory/large_t/REVIEW_T5a.md`, scratch `theory/large_t/reviewT5a_scratch/`

### J. Nodes of prefix `jc` (sources REPORT35.md, REVIEW35.md; audit `consolidation/audit/jc.md`)

- **J1. `jc-enclosure` step 1, display (4).** The fourth term is printed as ℓ^{14}e^{−ℓ(m+1)} while the same step
  states the switch error as ℓ^{14}e^{−2ℓ(m+1)}; the audit reads one as the other divided by b_*^m, which the
  report says in words and does not display. Is the display consistent and is the step proved as written?
- **J2. `jc-coupling` step 9**: "the lattice rate exists" derived from (5) through `jc-criterion` (a) with
  U(n) = (𝖠+𝖡+17/8)n^α + log(80·16⁴·7^{16}/h). Are the hypotheses of the criterion met (U ≥ 0, both b, n ≥ n_* ≥
  n_0, 𝒟(k) → 0)? Check also the constant 80·16⁴·7^{16} and the arithmetic behind "< 900" in step 3 as the node
  now words it.
- **J3. `jc-criterion` steps 3 and 5**: the interpolation written out from `sr-criterion` step 3 and REVIEW35
  lines 218 to 220, and the two geometric sums giving C k^{α−1}/[2(1−2^{α−1})] + log 2048/k.
- **J4. `jc-rectangle`**: the tilted law written as the density w_r/E[w_r | exterior], with the far sites (1, r)
  and (2n, r). Is the statement true with this definition, and is it the tilt of REPORT35 section 5?

### R. Nodes of prefix `cr` (sources REPORT34.md, REVIEW34.md; audit `consolidation/audit/cr.md`)

- **R1. `cr-ordinary`, proof steps ⟨1⟩1 to ⟨2⟩3.** The audit found the moment discrepancy stated as
  2L_d^{−1/2}/(k+1) where the sources have 2L_d^{−1/2}, and weakened the step and a later "division by k+1"
  clause. Read the proof as it now stands: does it prove 100 N^{−1/4} with N = ⌊log L_d/(8 log 3)⌋, and the
  first-crossing bound with q_{p,P}? The transcriber's 3^N ≤ L_d^{1/8} is used there.
- **R2. `cr-uniform` (a)**: "hence (a) to (d) of `cr-abel` … hold for all h in [h_−, h_+] simultaneously". Part
  (d) of `cr-abel` has the further onset 1 + (2|log u|/(p s_h))² at a fixed width multiplier u, which the node
  does not list among the bounded onsets. Is the uniformity true for (d), and with what onset?
- **R3. `cr-conditional` step ⟨2⟩3**: the Abel fraction at mean time 2T is taken from `cr-abel` (d) at u = 1/2
  without its extra onset; the audit suggests `cr-abel` (b) on [p/2, 2P] directly. Which is right, and does the
  bound L_d^{−1/2} + 3K_0 d^{−β} + 100 d^{−4} hold at the stated onset?
- **R4. `cr-uniform`, the transcriber's asymptotics** γ_♭ ~ h g_* at zero and 2h/u_* = 2^{17} h(1+h) γ_♭^{−4}
  (Reading (iv)), and through them the limits in (b). Check against `ch-crossing` (1) to (3) and `ch-local`.
- **R5. `cr-discard`**: the transcriber's expansions W_m ≤ e^{−|S_m|} and 𝔅_z ≤ M² R_1² e^{S_m}/𝔇 (Readings (iv),
  (v)), and the parametrisation of the band in (c) taken from `ch-profile` step ⟨2⟩3.
- **R6. `cr-abel` display (A).** Compare the node's display (A) and the list of the nodes that define its
  constants with REPORT34 (A) and REVIEW34 section 2.5, term by term. This display is the onset of the
  project's first rate of convergence; an exponent or a constant better in the node than in the report would
  be the worst kind of error.

## Part b (referee: gpt-6.2-astra). Output `theory/large_t/REVIEW_T5b.md`, scratch `theory/large_t/reviewT5b_scratch/`

### F. Nodes of prefix `cf` (sources REPORT32.md, REVIEW32.md; audit `consolidation/audit/cf.md`)

- **F1. `cf-band`, the display of the bare open integral** 𝒪_m(X) = ∫ d𝔪(θ_0) E_{𝒮_E,θ_0}[g_E(θ_0)/g_E(θ_m) W_m 1_X]
  (Reading (i)). `ch-profile` step ⟨2⟩3 (after REVIEW_T3 item A7) and REVIEW34 section 1 step ⟨1⟩2 write
  𝒪_m(X) = 2ℨ_E⟨𝔱/(g_E∘𝒞_s), (𝒬_E^m; X) 𝔱/g_E⟩_{Υ_E}; `v-bridge` describes 𝒪_m in words (its Reading (i)). Are
  the three the same object with the same normalisation? Are the leads inside the expectation? Is the bound (2)
  of `cf-band` true with the node's display, and is 𝒪_m(1) ≤ 𝖣 m^{−3/2} for m ≥ 2𝖣 the bound of `v-bridge` for
  that object?
- **F2. `cf-boundary`**: the equation K_ℝ g_ℝ = μ_E g_ℝ supplied for the Tonelli step; the identification "root =
  launch site 0" and E v_0² + 2h² = 1 + 2h²; the expansion 2 arsinh(e^{−2c_0}) = 2 log 2 − 4c_0 + o(1) and with it
  the constant log 2/2 in the finite part (10).
- **F3. `cf-shift`**: after the audit weakened it, is the conjecture as stated in the node exactly display (11)
  of REPORT32, no more and no less? (It is a conjecture; you rule on the faithfulness of the statement, and
  say whether anything in the node reads as proved.)
- **F4. `cf-coefficient` (e)**: "by (10)" read as (10) of REPORT27, that is `ch-plateau` (4). Is that the formula
  the computation uses (look at `theory/large_t/scratch32/boundary.py`)?
- **F5. `cf-profile` (c)**: the cutoff-check baseline .06932951 against the table's coarse value .06862132. The
  node states both and no cause. Find the cause in the scripts and logs under `theory/large_t/scratch32/` and
  `theory/large_t/review32_scratch/` (is the check at E = 0 and the table energy-integrated?) and say what the
  node may state. All numbers there are deterministic floating point without certificate and must stay
  labelled so.

## Output (both parts)

A verdict table (item, node, verdict, statement change?), then one section per item with the passage examined,
the check, and any repair written out in full so that it can be copied into the node. Do not edit `nodes/`,
`reviews/`, `dag.md`, `paper/`, the reports or the earlier referee reports. No git commands that change the
repository. No subagents. Use at most 8 CPU cores (nice -n 10).

Your final message: the verdict table, and the list of statements that change.
