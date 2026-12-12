# mk-third

## Verdict

REVIEW58 section 2, "§6B (one third) — correct" (lines 256 to 264); section 0 (line 13 ff.): "The main theorem is correct: on the infinite plane at flux `α = ±1/3`, for every `0 < σ/J ≤ .206`, `P_R(∞) ≥ 3/(35000·max(R,R_*)²)` with `R_* = 55000` (through `.201`) or `3000000` (above), so a power-law upper bound `C R^{-a}` on the plateau escape forces `a ≤ 2`. The lower bound counts any missing atomic mass as escape; the report says so and does not claim continuous spectrum." Verdict table rows 1a ("**CORRECT** (computer-assisted in §3; see limit 2 above)") and 4c (line 51 and 66). Statement A10 of section 6 (line 519): "Uses: A2, A3, A4, A5, A6, A9. (reproduced: both onsets)" (A2 me-gap, A3 me-moments, A4 me-certificate, A5 mk-marker, A6 mk-clean, A9 mk-escape); the node is `checked`.

## Repairs

None required (REVIEW58 section 3: "None is required.").

## Gaps

The certificate at the inner cuts (me-certificate, A4) is computer-assisted; section 0, limit 2: "Two of the four programs (`branch.py`, `constants.py`) I recomputed rigorously and independently from the text (interval and rational arithmetic). For the other two (`finer.py`, `overflow.py`) I read the source line by line ... I did not write a second rigorous implementation of those two enclosures." The margin of the second row of the certificate is thin but certified (section 2, §3A–3C: "about 5 % in `K_av` and 1.7 % in the absorption coefficient"). The statement says nothing on whether the escape is continuous spectrum or missing atomic mass; full mass and any positive lower bound on a decay exponent are open, and "an exponent strictly below two" is open (section 7). A disorder threshold uniform over irrational fluxes is open.

## Checked

Section 2 (§6B): "Outer cuts at distance one: `K_c < 9000`, `e^{-A'²/2} < 10⁻⁴` at `A' = .9/.206`, `B = 18000`, `w = .002`. Markers: the checkerboard conjugation with `v → −v` maps the lower cut projection to the complement of the upper one in law and preserves loop products, so the three windows carry `c, −2c, c`, `|c| ≥ 1`. Onsets recomputed: `R_0(200008, .002) = 52228 ≤ 55000`, `R_0(500008, .00005) = 2715895 ≤ 3000000`. The sum in (6.5): `Σ_{R<R_*}(2R+1) = R_*²` and `Σ_{R_*}^N 1/R ≥ log((N+1)/R_*)`. The general-flux version with factor two and outer cuts `±6` is correct (`λ_g` increases on `(0,2]`, `λ_g(2) = .4422`)." Section 4: the author's four scripts rerun (`author_copy/run.sh`, output identical to `scratch58/checks.txt`); `ref_constants.py` (rational and interval): every claimed inequality holds, including the onsets and the constants of sections 5 and 6. Section 5: the context (Monaco–Panati–Pisante–Teufel; Lu–Stubbs; Germinet–Klein–Schenker) is "a statement about what I know and what I fetched, not a literature search". Section 1 row 4f: the recommendation `(1/3, .2)` is an opinion, "not a result".

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
