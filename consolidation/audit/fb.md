# Audit of prefix fb (REPORT53, REVIEW53): the static channel in Fourier space

Method. The twelve nodes `nodes/fb-*.tex`, the twelve records `reviews/fb-*.md`, `consolidation/rename/fb.md` and
`consolidation/dagrows/fb.md` were compared with REPORT53 and REVIEW53 (both read; line numbers are those of the files). Every
display, constant, range, inequality direction and hypothesis of the eight statements of REVIEW53 (lines 193 to 199) was compared
with the node statements. The table of `fb-enclosure` equals REPORT53's by script; the three certified discs equal the rows of
`grid.csv` (1,4,0: -20539886, 12153697, radius 475; 2,4,0: 2481416, -4179017, radius 1188; 5/2,4,0: 2069193, 818987, radius
44115); `beam_cells.csv` gives width ceiling 953325 at 215/64 to 27/8, 996223 at 71/32, 1008069 and 1040610 for the next cell;
`counts.txt` has SHA-256 3c5bf28b... and 15421 rows. `sample.out` matches the unrounded values of `fb-numerics`; the referee's
`independent.out` supports the Hermite centre, the disc radius 4.81e-6, the 64x64 mean and standard errors, the offsets -1.2258
and -0.9730 and the norm drift 4.2e-15. Checked by arithmetic: C = 1.16363064, 6.1236e28 and 6.294e28 (horizons), e^{-w^2/8} =
0.51354, delta = 3.2112e-10, 0.423728. Compile: `nodes/test.sh fb` passes (the only warnings are the Commissioner/CutiveMono shape
warnings). `tools/dag.py assemble && check`: no fb error (the 16 wp-/df- errors seen are other prefixes').

## Verdicts

| node | verdict |
|---|---|
| fb-fibres | faithful after B corrections (reserved letter, reading remarks) |
| fb-diamond | faithful after B correction (reserved letters) |
| fb-coherent | faithful after B corrections (dependencies by `\nref`; contraction recorded) |
| fb-enclosure | faithful after B corrections (dependencies, reserved letters, check wording); `checked` is supported |
| fb-beam | faithful after B corrections (dependency, reserved letter, one unsupported sentence removed) |
| fb-temporal | faithful after B corrections; part (d) is refereed |
| fb-strong | faithful after B corrections (dependencies) |
| fb-majorant | faithful after B correction (reading of the range rewritten) |
| fb-plateau | faithful after B corrections (dependencies; an aside moved to the Repair remark) |
| fb-bridge | faithful after B corrections (reserved letter; one unsupported citation removed) |
| fb-numerics | faithful after C correction (source note on digits) |
| fb-open | faithful, unchanged |

## Corrections

Severity A: the node statement or a record asserts something the source does not. B: a dependency, a reserved symbol, a record
that mis-cites or leaves out the source, a sentence without support. C: wording, provenance, cosmetic.

| location | source line | what differed | sev | action |
|---|---|---|---|---|
| dagrows/fb.md, fb-temporal | REVIEW53 119, 196 | the ceiling was written `limsup sup_k |g_t|^2 <= e^{-w^2/8}`; the bound is on the amplitude `|g_t|` (0.51354; 0.26372 is the square) | A | corrected to `|g_t|` (amplitude, about 0.51) |
| reviews/fb-temporal.md, Gaps | REVIEW53 119 | the same squared form | A | corrected (record twin of the row above) |
| reviews/fb-temporal.md, Gaps | REVIEW53 129-134, 196 | said part (d) was "not in the referee's statement list ... proved from the torus transfer"; it is refereed (Section 5.3 step 4; statement 4) and proved from d-structure | B | rewritten |
| fb-temporal (d) | REVIEW53 129-134 | range J, sigma > 0 is the transcriber's reading | B | remark (v) added, citing the lines |
| fb-fibres, remark Reading | REVIEW53 25, 41 | range J, sigma >= 0 for (a) to (d) is a reading of "also applies when J = 0 or sigma = 0"; (e)(ii) is for J, sigma > 0 in both sources | B | remark (iv) added; record Gaps rewritten |
| reviews/fb-fibres.md | REVIEW53 47, 193 | "compatible endpoints" was said to be the transcriber's phrase; it is the referee's (part (f)) | B | record corrected |
| fb-fibres | dictionary | `d_a` reserved (distance) | B | `\mathfrak d_a` |
| fb-diamond | dictionary | `R_j,S_j` reserved | B | `\mathcal R_j,\mathcal S_j` |
| fb-coherent | project rule 10 | dependencies cited with `\texttt` (fb-fibres, x-ch-dilation, d-hopping, d-plateau) | B | `\nref` |
| fb-coherent (a), step 1 | REVIEW53 line 10 | contraction `||M_t|| = max|g_t| <= 1` left implicit | C | stated, with "average of unitaries" |
| reviews/fb-coherent.md | REVIEW53 59, 193 | non-semigroup identity (g) not tied to the referee's lines | C | cited |
| fb-enclosure | rule 10 | head dependencies not the cited ones | B | `\nref{x-ch-dilation}, \nref{fb-coherent}` |
| fb-enclosure | dictionary | `h_m`, `d_J`, angle `\theta` reserved | B | `\chi_m`, `\mathfrak d_J`, `\vartheta` |
| fb-enclosure (c3) | REVIEW53 | 996223/10^8 is the referee's figure | C | labelled |
| fb-enclosure, check remark | REPORT53 Reproduction | "Not recomputed ..." and "no floating point" not in the sources | B | removed; REPORT53 wording used |
| fb-enclosure, remark | REVIEW53 87 | referee's decision "certified is deserved" not quoted | C | added |
| reviews/fb-enclosure.md | REVIEW53 87 | same; also that the referee lists nothing unrecomputed | C | added |
| fb-enclosure, Reading | -- | every w > 0 is a reading; letters renamed | C | (v), (vi) added |
| fb-beam | rule 10 | head dependency missing though fb-enclosure is used in (e) and step 7 | B | `\nref{fb-enclosure}` |
| fb-beam | dictionary | scalar `R` reserved | B | `\Lambda` |
| fb-beam | REVIEW53 | sentence "If another source quotes 7e28 ..." has no source | B | deleted |
| fb-temporal | rule 10, dictionary | `\texttt` dependencies; contour variable `v` is the disorder field | B | `\nref`; `\vartheta` |
| fb-strong | rule 10 | `\texttt` for fb-coherent, x-am-strong | B | `\nref` |
| reviews/fb-strong.md | REVIEW53 12, 197 | cited verdict row 5 (the obstruction) for the envelope (11); it is row 4 and statement 5, first sentence | B | corrected |
| dagrows/fb.md, fb-strong | REVIEW53 12, 197 | same referee column | B | corrected |
| fb-majorant | REVIEW53 127 | the range w < 2 sqrt(pi/2) offered as a result; the source has only w = 2.309 | B | Reading rewritten: algebra of step 4 only, no claim for other w; `\nref{x-am-strong}` |
| reviews/fb-majorant.md | REVIEW53 123, 127 | "verified by the transcriber by hand" instead of the referee's own b/J about 0.11408 | B | corrected |
| fb-plateau | rule 10 | `\texttt` dependencies (eight) | B | `\nref` |
| fb-plateau, proof step 5 | REVIEW53 | aside on h-spatial/h-certificate inside a proof step | C | moved to the Repair remark |
| reviews/fb-plateau.md | REVIEW53 142, 154, 160 | "checked by the transcriber" instead of the referee's example and rederivation | B | corrected |
| fb-bridge | dictionary | `Z_x` reserved (multiplication operator `Z(q)`) | B | `\beta_x` |
| fb-bridge, proof step 3 | REVIEW53 166-174 | citation of x-am-strong (a) not used by the referee's direct proof | B | sentence removed |
| reviews/fb-bridge.md | REVIEW53 166-174 | "by hand" instead of the referee's direct proof | B | corrected |
| fb-numerics, part 4 | independent.out | extra digits and norm drift come from the referee's scratch output | C | source note |
| dagrows/fb.md | rule 10 | enclosure and beam dependency lists | B | `x-ch-dilation, fb-coherent`; `fb-enclosure` |
| rename/fb.md | -- | rows for the new letters missing | C | rows added (`\mathfrak d_a`, `\mathfrak d_J`, `\mathcal R_j,\mathcal S_j`, `\Lambda`, `\chi_m`, `\vartheta` twice); notes on `\mathcal W`/`\mathcal W_t` and `\Delta_j` |

## The points of the brief

**(1) fibres.** The ranges of (a) to (d) (J, sigma >= 0) are a reading, now marked; the referee's sentence is line 25. "Compatible
endpoints" is the referee's phrase for part (f) (lines 47 and 193); the node's formulation (three agreeing actions) is the
transcriber's and is marked as such; proof step 2.2 (row mass) needs no such hypothesis. The non-semigroup identity
`B_{2t} - B_t^2 = -2 sigma^2 t^2 (I - D_0) + O(|t|^3)` is stated once, in fb-coherent (g), and referred to from fb-fibres.

**(2) diamond.** Digits and the dyadic constants equal REPORT53; only the letters changed.

**(3) enclosure.** The `checked` record rests on the exact items the referee lists (the full count through 19 hops reproduced
byte for byte, the rechecked order-seven enumeration, the exact Hermite disc comparison); the 64x64 sample is not exact and is
labelled so. All digits of the table and the three discs verified (above).

**(4) beam.** C = 1.16363064 < 1.17; eta = 5331481/144000000; the horizon is the referee's (6.12e28; 6.30e28 for C = 1.164816;
6.1236e28 and 6.294e28 recomputed). The report prints no horizon figure; the node says so.

**(5) temporal (d).** Refereed (REVIEW53 129-134, 196), so it stays in the statement; its range J, sigma > 0 is a reading, marked. The
old record text and the dagrows ceiling were wrong (A, corrected).

**(6) strong.** The envelope (11) with d_b = min{1/4, (w/4 - sqrt(pi/2))/6} for w > 4 sqrt(pi/2) = 5.0132565 is the referee's
statement 5; the comparison with x-am-strong (w > 4 sqrt(e)) is a remark, now with the dependency a real one by `\nref`.

**(7) majorant.** The obstruction is stated at w = 2.309 only. The condition w < 2 sqrt(pi/2) is the algebra of step 4; no claim
is made for other w, and this is said in the Reading remark.

**(8) plateau.** The forward-bin inequality, exactly as the node states it (display (1)): for every f in L^2(dk),
`<f, B_infty f> >= |int f dk|^2 + |int eps f dk|^2 / (4J^2 + sigma^2)`; for a bin Omega it gives `<1_Omega, B_infty 1_Omega>/|Omega| >=
|Omega| + |int_Omega eps|^2 / [(4J^2 + sigma^2)|Omega|]`, and `0.423728` at w = 2.309 for Omega = [-pi/2, pi/2]^2. It is
unconditional on the plane. The pointwise torus/plane density statements are `P_infty(-k|k) = P_infty(k|k) >= 1 + eps(k)^2/(4J^2+sigma^2)`
and `P_infty(k|p)^2 <= P_infty(k|k) P_infty(p|p)`. The ranges w >= 11.249903 (project-certified), 11.135 (conditional on the published
walk bound of in-saw2 (i)) and 11.110 (conditional on the preprint bound of in-saw2 (ii)) are kept as conditions inside the
statement; the record says the walk bounds were not rerun.

**(9) bridge.** The compensated expansion and the remainder `e^{4z-B} sum_{j>D} B^j/j!` equal REVIEW53 steps 1 to 3; the
convention (compensator included once) is the referee's.

**(10) numerics, open.** fb-numerics is sampled float64 evidence only and states no theorem; fb-open lists only what the sources
leave open.

**(11) statuses, dependencies, reserved letters.** Statuses equal the referee's rows (accepted except fb-enclosure `checked` and
fb-numerics `numerics`). After the corrections the head dependency list equals the set of `\nref` ids of statement and proof for
all twelve nodes (by script). Reserved letters renamed as above.

## Supplied passages

| node, passage | what | new mathematics? |
|---|---|---|
| fb-fibres, Reading (iv), (v) | range J, sigma >= 0 and the renaming | no |
| fb-coherent (a), step 1 | `||M_t|| <= 1` from "average of unitaries" | no |
| fb-enclosure, Reading (v), (vi); quote of line 87 | readings and the referee's decision | no |
| fb-temporal, Reading (v), (vi) | range of (d); renaming | no |
| fb-majorant, Reading | the range condition as the algebra of step 4 | no (no claim for other w) |
| fb-plateau, Repair remark | the h-spatial/h-certificate aside, moved | no |
| fb-bridge, Reading (iv) | naming of beta_x | no |
| fb-numerics, part 4 | source note | no |

## Unresolved

1. fb-plateau: the walk bounds of in-saw2 behind the ranges 11.135 and 11.110 and the e^{80027} constant of zb-threshold are not
   rerun in the project; they stay conditions in the statement.
2. The referee's horizon figures (about 6.12e28, 6.30e28) are recomputed here by arithmetic only; no one reran the certified curve
   beyond z = 7/2.
3. dag.md currently shows 16 wp-/df- errors from other prefixes' incomplete rows; not mine.

## Counts

Statements compared: 12 nodes, 8 referee statements. Corrections: severity A 2 (dagrows ceiling and its record twin), B 22, C 9.
Supplied passages: 8, new mathematics 0. Unresolved: 3.

## Owner's decisions (2026-12-05)

- Both severity-A corrections stand (the instantaneous ceiling of fb-temporal is a bound on the amplitude,
  `limsup sup_k |g_t(k)| ≤ e^{−w²/8}`; the record of fb-temporal part (d) now says that the root marginal is
  refereed, REVIEW53 lines 129 to 134 and 196).
- None of the eight supplied passages is new mathematics. No supplemental referee report is commissioned
  for this prefix; no status changes.
- The ranges `σ/J ≥ 11.135` and `11.110` of fb-plateau stay conditions inside the statement (walk inputs of
  in-saw2, not rerun in the project). The referee's horizon figures of fb-beam stay labelled as the referee's.
- The NODEMAP row of fb-fibres was corrected: the statement that the fibres are not a semigroup in `t` is
  fb-coherent (g).
