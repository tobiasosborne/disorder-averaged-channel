# cw-window

## Verdict

REVIEW31 section 1, table row 2: "CORRECT. The combined error l^{-1/20} holds for the half-space and the cube. Both have limit F(sqrt3 xi/2) and the stated first-crossing limit." Section 4 (steps 6-8: truncation to radius 40d, all rows, bridge conversion and first crossing); section 6 table; section 7 (fixed-distance layer, consistency). Accepted statement 2 of section 8 gives the final wording; statement 4 (fixed-distance layer) gets no node and is recorded as a remark.

## Repairs

None required. The referee supplies the arithmetic of the truncation (section 4 step 6: constants from c_s < 8, the logarithm 4(D+1)x < l, the margins of the static and dynamic powers over d+1) and of the final inequality (step 7: the four ratios 5e^{-7x/60}, 3e^{-(1/12-.002-1/20)x}, 2e^{-(2-.002-1/20)x}, 450e^{-l+.052x}); the node follows these (marked "the referee").

## Gaps

- The use of cu-diamond (e) at radius 40d, s = 7/8, and of the unsigned confinement estimate at theta = l/2 (cu-confinement (2) is stated at s = 3/4) is justified in the report and by the referee in a few lines; REVIEW31b section 6 re-derives it. Recorded in the remark Earlier proofs used at other parameters.
- The report's first coefficient 5 in 5l^{-1/6}+... is not itemised; the node lists the identifiable terms (remark Reading).
- cu-window is not used (REVIEW31 section 2).
- Not proved: any profile at fixed h as d -> infinity; the subleading term after subtracting U_d.
- The literature (Perman and Wellner) was consulted by the author; the referee reports no independent literature check.

## Checked

REVIEW31 section 7 and REPORT31 section 9 item 1: V_2(tau) = min(1,tau), k_2 = 1/sqrt3, the cube coefficient 2 sqrt3 at D = 3, d = 2, the half-space additional layer 1+4*3 = 13 paths, the variance 1/3 of a uniform step, (pi/2) sqrt(3/(2 pi)) = sqrt(3 pi/8). Closed forms and exact path counts; no sampling.

## Second referee (REVIEW31b)

REVIEW31b section 1, table row 2: "CORRECT. The combined error in (1), including the early-time zero-cut extension, and the bridge fraction and first-crossing limits for the half-space and the cube." Section 5 step 1 (window (A): rank, landing sums, the zero cut for JT <= 1), section 6 (truncation: static via cu-diamond (e) at L = 40d, s = 7/8; dynamic via the proof of cu-confinement at s = 7/8, with Duhamel), section 7 step 4, section 8 steps 1 and 3 (bridge, crossing), section 9 (clarification 5: the time range 0 < JT <= h^{-d}, the comparison volume zero for JT <= 1, the ranges of the planar soft inputs). Eligible statement: section 9, item 2. Deterministic checks as in cw-patch.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item C2** (section "C2. The coefficient in the combined plateau and time error"). Verdict: CORRECT AFTER REPAIR. Statement change: no change of statement.

- Repair and where it landed: `nodes/cw-window.tex`, step <2>2 (final estimate replaced) and step <2>4 (assembly replaced); Reading (iii) supplemented: REVIEW_T4 C2 replaced the transcriber's itemisation. The early-time sentence for JT <= 1 was moved from step <2>4 into step <2>2, as in the referee's replacement.
- Checked by the referee: the referee found that the attribution of the static estimate to `cw-patch` (b) alone was wrong ((a) is also needed), that both comparisons hold at the onset (2 l^{-1/2} <= epsilon/4 since l^{1/3} >= 8), that the itemisation 2 l^{-1/6} + 2N l^{-1/12} + (N+1) l^{-2} + 2 h^{d+1}/U_d is at most the printed bound with coefficient 5, and that the geometric conditions |x|_1 >= d+1 for nonaxial landings used by the path sum of `cu-far` (1) hold. The coefficient 5 holds.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
