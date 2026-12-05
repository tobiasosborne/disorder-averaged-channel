# Brief for the fourth supplemental referee reports (REVIEW_T6a, REVIEW_T6b, REVIEW_T6c)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md` first, then
`theory/large_t/briefs/REFEREE3.md` (your general duties as a referee; points 1, 2 and 5 apply here) and, as a
model of what is wanted, `theory/large_t/REVIEW_T5a.md`.

The node files `nodes/<id>.tex` are transcriptions of refereed reports of the fourth campaign. The transcribers
(a different model from you and from the authors of the reports) in places supplied a step, a formula or a
reading that is in neither the report nor its referee report, and the transcription audits
(`consolidation/audit/<prefix>.md`, sections "Unresolved", the table of supplied passages where there is one,
and "Owner's decisions") could not settle some passages. Mathematics supplied in transcription has not been read
by a referee. You are that referee. For each item of YOUR PART (named in your task): read the passage of the
node, the corresponding passages of the report and of its referee report, and rule.

Verdict per item: CORRECT (the passage as it stands in the node is true and proved by what is written, or by what
the sources contain); CORRECT AFTER REPAIR (write the repair out in full: the corrected sentence or step, with
constants, so that it can be copied into the node); NOT PROVED (say what is missing and what the node should say
instead); FALSE (counterexample, and the corrected statement). For each item also answer: **does the statement
of the node change?** If a statement of an accepted node is false as written, say so plainly; that is the most
useful thing you can find. A confident, plausible, wrong claim in the record is the project's only real failure.

This is the only pass. There will be no second round: where a passage needs a repair, write the repair so that
it can be applied as you write it; where it cannot be repaired in a few lines, say NOT PROVED and give the
weaker sentence the node should carry.

Check each use of an earlier node against its file. Where a formula can be tested exactly or deterministically,
test it and keep the script under your scratch directory. Sampling decides nothing.

## Part a. Output `theory/large_t/REVIEW_T6a.md`, scratch `theory/large_t/reviewT6a_scratch/`

### JS. Prefix `js` (sources REPORT36.md, REVIEW36.md; audit `consolidation/audit/js.md`)
- **JS1. `js-criterion` step 4**: the monotonicity in v that the transcriber wrote out. Is it true and is it
  what the step needs?
- **JS2. `js-cap` step 2**: the description through the scalar mean.
- **JS3. `js-entropy` step 3**: the lower bound of the density by ρ(4/h).
- **JS4. `js-cap`, the remark "Not refereed"**: the owner moved the last sentence of the statement there
  because REVIEW36 accepted statement 5 for the constructed tilt only. Rule on that sentence: true, false or
  not proved, so that the remark can say which.

### KO. Prefix `ko` (sources REPORT40.md, REVIEW40.md; audit `consolidation/audit/ko.md`)
- **KO1. `ko-inner` step ⟨1⟩9 sub-step 4**: the three lines that give the constant
  4e^{−ν}J²/(2|E|J² + |Γ|σ²).
- **KO2. `ko-bridge` (e)**: the countable exceptional set; the sentence and its proof are REVIEW40's own
  (after the display of the lower bound), outside its list D. Confirm or correct.

### QM. Prefix `qm` (sources REPORT39.md, REVIEW39.md; audit `consolidation/audit/qm.md`)
- **QM1. `qm-vacuum` step 1.1**: the parenthesis with the Cauchy–Schwarz line.
- **QM2. `qm-early` (a), (b)**: stated "for all h, s > 0" (a marked Reading, from REVIEW39 D.2, where the
  Duhamel estimate ‖U_h − U_0‖ ≤ 4hs has no restriction). Are (a) and (b) true in that range as the node
  states them?

### TS. Prefix `ts` (sources REPORT41.md, REVIEW41.md; audit `consolidation/audit/ts.md`)
- **TS1. `ts-crossing` steps ⟨1⟩3 and ⟨1⟩8**: the two connecting lines.
- **TS2. `ts-abel` step ⟨1⟩11**: the use of `q-gap` (b); check it against `nodes/q-gap.tex`.
- **TS3. `ts-crossing` (c)**: the statement now carries only 2H_− ≥ c√(d/log(d+1)); the Scope remark says the
  matching upper bound is not printed in the sources. Is the upper half true with an explicit constant from
  what the node proves? If so write it out; if not, the remark stays.

### ZB. Prefix `zb` (sources REPORT42.md, REVIEW42.md; audit `consolidation/audit/zb.md`)
- **ZB1. `zb-buffered` step ⟨1⟩4**: the explicit K, A and the bound [4M(4h+1)A + 4]ν_B^{d/2}.
- **ZB2. `zb-grouped` (b), (c)**: the strict inequalities, which the node derives from the strict lower bound
  μ > 2.625622 of `in-saw2` (iii) (its Reading (iv)).

### CX. Prefix `cx` (sources REPORT37.md, REVIEW37.md; audit `consolidation/audit/cx.md`)
- **CX1. `cx-onset` step ⟨1⟩4 ⟨2⟩6**: the chain D_* ≤ 2 + ⌈𝖣^{100·10^{10}}⌉ + 𝖣^{31} ≤ 𝖣^{10^{13}}. An onset
  better in the node than in the report would be the worst kind of error: compare with REPORT37 and REVIEW37.
- **CX2. `cx-tilt` (c)**: the norm ‖g‖_{C^{1/8}} read as ‖g‖_∞ + [g]_{1/8}, and the assembling sentence for the
  bound 100(1 + …)q^{1/16}.
- **CX3. `cx-tilt` (a)**: evenness stated on |ϑ| < R_c, the range on which the branch is defined (REVIEW37
  step 1). Is that range justified?

## Part b. Output `theory/large_t/REVIEW_T6b.md`, scratch `theory/large_t/reviewT6b_scratch/`

### TN. Prefix `tn` (sources REPORT43.md, REVIEW43.md; audit `consolidation/audit/tn.md`)
- **TN1. `tn-grid` step ⟨1⟩4**: the chain 2N[a_al + 2u] ≤ 2Nu(32/15 + 2) = (31/60)ε < ε; the constant 31/60 is the
  transcriber's.
- **TN2. `tn-certificate` step ⟨1⟩1**: the attribution of the factor max(1, b^{-1}) in C to the radial integral
  of each of the 2N bosons, and with it the bound "absolute mass ≤ C".
- **TN3. The other passages supplied in transcription** (the table "Supplied passages" of the audit: 23 rows
  over `tn-dilation`, `tn-graded`, `tn-certificate`, `tn-bases`, `tn-grid`, `tn-cut`, `tn-schmidt`, `tn-time`,
  `tn-endpoints`). The conclusion of each is printed in a source; rule on the supplied derivations. One verdict
  per node, naming any row that is not correct as written.
- **TN4. Two remarks headed "Not refereed"**: `tn-bases` (the compressed potential has norm at most σV) and
  `tn-grid` (the former part (c): the use of the grid in the circuit bound (11) and the clock tail). True, false
  or not proved, so that each remark can say which; if true with a short proof, write it out.
- **TN5. `tn-graded` (d)**: "diverges as λ → ∞" (the transcriber's direction of the limit, λ = σ²t²); and
  `tn-bases` Reading (ii): "retained weight ≤ 4/s² when d ≤ s²/2".

### SP. Prefix `sp` (sources REPORT45.md, REVIEW45.md; audit `consolidation/audit/sp.md`)
- **SP1. `sp-stationary` (d)**: stated for "any nonzero critical point c"; REVIEW45 has "nonzero critical points
  of §4". Is (d) true in the wider form, by the node's proof?
- **SP2. `sp-stationary` (a), (b)**: two sentences of the report inside the statement that REVIEW45 does not
  list: "normalized energy integral ≤ 1" in (a) and "no Goldstone modes" in (b). True as stated? If not, the
  sentence the statement should carry.
- **SP3. `sp-stationary`, the remark "Not refereed"** (items (i) to (iv), among them "equivalently Σ_j …" and "a
  single chosen intensity has measure zero"): rule on each.
- **SP4. The passages supplied in transcription** (the audit's table: 35 passages, none found to be new
  mathematics, among them `sp-gaussian` step ⟨1⟩1). One verdict per node, naming any row that is not correct.
- **SP5. `sp-cubic`**: the audit settled the sign of Im b in the referee's label from the scratch files
  (k = −200γ ≤ 0, b = 8 − iγ). Confirm that the statement, written in γ, is the one whose root was certified.

## Part c. Output `theory/large_t/REVIEW_T6c.md`, scratch `theory/large_t/reviewT6c_scratch/`

### MM. Prefix `mm` (sources REPORT46.md, REVIEW46.md; audit `consolidation/audit/mm.md`)
- **MM1. `mm-spatial` (c)(iii) and its remark "Repair"**: REVIEW46's "adjoint convention for the strip transfer"
  is applied in the remark; the statement has m′ = J² g′ m (g′)* and neither the pullback of test fields nor the
  orientation of `q-abel`. Is the statement correct and complete as it stands? (The string J²(g′)*F(g′)g′ of
  REVIEW46 line 149 was read as a misprint for J²(g′)*F g′.)
- **MM2. `mm-spectrum` display (5)**: stated for every admissible r_*, as in the report; REVIEW46 restates it for
  the printed r_* only. True in the generality of the node?
- **MM3. `mm-cutoffs` step ⟨1⟩5**: the parenthesis about a "slightly larger bound" (the script
  `review46_scratch/independent.py` drops the −1 of (1)). Which form do the printed errors 0.000738, 0.001065,
  0.001943 bound, and what should the parenthesis say?
- **MM4. `mm-forgetting`, the remark "Not refereed"**: "the remaining duration is larger than s, so (d) is not
  violated". True?
- **MM5. `mm-cutoffs`, the remark "Not refereed"**: the two budgets of 1/400 add to 1/200 (the transcriber's
  inference). True as a bound for which quantity?
- **MM6. The fourteen passages supplied in transcription** (the audit's table "Supplied passages"). One verdict
  per node, naming any row that is not correct as written.

## Output (all parts)

A verdict table (item, node, verdict, statement change?), then one section per item with the passage examined,
the check, and any repair written out in full so that it can be copied into the node. Do not edit `nodes/`,
`reviews/`, `dag.md`, `paper/`, the reports or the earlier referee reports. No git commands that change the
repository. No subagents. Use at most 8 CPU cores (nice -n 10).

Your final message: the verdict table, and the list of statements that change.
