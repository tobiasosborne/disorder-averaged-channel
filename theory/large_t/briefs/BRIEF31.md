# BRIEF 31: the bridge-range law in every dimension: the two missing finite-patch estimates

Read `COMMON3.md` first. Report: `theory/large_t/REPORT31.md`; scratch: `theory/large_t/scratch31/`.

## State (refereed: REVIEW13, REVIEW25, and the first-edition reports behind the w-nodes)
On ℤ² the ordinary-window bridge-range law is proved for a distance growing with the disorder:
`w-window` (2 ≤ d ≤ ℓ^{1/1000}) and `m-joint` (d ≤ ℓ/100). Its proof goes through `w-congruence`, `w-upper`,
`w-retained`, `w-window` (first edition) and `m-soft`, `m-geometry`, `m-marks`, `m-joint` (REPORT13).

On ℤ^D, D ≥ 3, REPORT25 section 10 states the analogue (node `cu-window`, a conjecture in the record) and
REVIEW25 section 6 checked what is and is not proved:
- PROVED (node `cu-far`, the referee's own explicit version): premise (i), the far landings. In the cube of
  radius 40d, for log ℓ ≥ 10000(2D+1)² and 2 ≤ d ≤ ℓ^{1/(1000D)}, the sum of the plateaux of all non-axial
  exterior sites is at most 12·2^{N/2}(be)^{d+1}2^d h^{d+1}ℓ^d, b = 2D, and its ratio to U_d is at most ℓ^{−2}.
- PROVED: the truncation to the cube of radius 40d (static and window), and the conditional deduction: given
  (ii) and (iii) below, the window law follows, with the fraction F(√3 ξ/2) when d → ∞ and
  log(JT)/(ℓ√d) → ξ > 0 (the uniform-step bridge range argument of `w-window` step 7 is dimension-free).
- NOT PROVED, and these are the whole of what is missing:
  (ii) the axial plateau is at most (1 + 2ℓ^{−1/2}) U_d;
  (iii) there is a retained set of axial marks of mass at least (1 − ℓ^{−1/6}) U_d whose integrated window rows
        differ from U_d V_d(τ)/V_d(∞) by at most U_d ℓ^{−1/6};
  both uniformly in the joint window 2 ≤ d ≤ ℓ^{1/(1000D)}, 0 ≤ τ ≤ d, in the launch-centred cube of radius 40d.
  Here U_d = h^d ℓ^{d−1} k_d V_d(∞) (the dictionary's U_d; `cu-fixed-distance` gives the fixed-d limit).
- REVIEW25's table says exactly which steps of the planar proofs are **Free** (do not use the dimension),
  which **Change**, and which are **Unchecked**: `w-congruence` (b) for the axial bad-mark exclusions,
  `w-congruence` (c) steps 3–7 (the uniform Schur congruence of the D-dimensional sea, its image and its marked
  density), `w-upper` 1–4 applied to that image, `w-retained` (c)–(f) (retained mass and time rows with the
  density control of (a)–(b)).
Read REPORT25 sections 7, 8.2, 10, REVIEW25 sections 4 and 6 in full, and the node files `nodes/w-*.tex`,
`nodes/cu-*.tex` (if present; otherwise report and review are the source), `nodes/m-*.tex`.

## Targets (in order)
A. **Prove (ii) and (iii)** in every fixed dimension D ≥ 3 in the window stated above, or in a narrower explicit
   window (any window 2 ≤ d ≤ ℓ^{c(D)} with explicit c(D) > 0 and an explicit threshold on ℓ is a result). Go
   through the planar proofs step by step, as REPORT25 did for the other results: for each step of
   `w-congruence` (b), (c), `w-upper`, `w-retained` (a)–(f) say whether it is free of the dimension, and write
   out every step that changes (the count of sites adjacent to the axial segment is 2(D−1) per site instead of
   2; the sea is D-dimensional; the Schur complement of the sea on the segment; the chart bounds; the image and
   the marked density). Every constant explicit; the dependence on D displayed.
B. **The theorem.** State and prove the ordinary-window bridge-range law on ℤ^D with its window, threshold and
   error terms: for the half-space and for the cube (2D faces). Check the constant √3/2 and the factor relating
   the adjacent maximum to the bridge range against the planar statement (`w-window`, `w-crossing`).
C. **The proportional distance.** REPORT13 extends the planar window to d ≤ ℓ/100 by the soft step of the Bessel
   weight (`m-soft`), the control of near extrema and of the single companion (`m-geometry`), and the passage
   from the bare path to actual levels (`m-marks`). Which of these are free of the dimension? If the extension
   to d ≤ c(D) ℓ can be proved in dimension D, prove it; if a step fails or is not checked, say exactly which and
   record the statement as modulo that step.
D. **What is different in high dimension.** One explicit statement, with proof, of the first place where the
   dimension changes a constant of the LAW (not of the window or of the error): REPORT25 found that the
   first additional layer has the coefficient 1 + 2(D−1)(d+1). Does the limit profile F(√3 ξ/2) depend on D at
   all in this window? Say so with the reason.

## Rules specific to this brief
- A statement "the planar proof carries over" is not a proof. Each step is either written out or cited by node
  id and step number with the sentence "this step does not use the dimension because …".
- If (ii) or (iii) turns out false in the stated window (for instance because the D-dimensional sea makes the
  excluded axial mass larger than ℓ^{−1/6} U_d), say what is true instead and in which window.
- Deterministic computation may be used to check formulas on small patches of ℤ³ (label it; it decides nothing
  about the asymptotic statement).
