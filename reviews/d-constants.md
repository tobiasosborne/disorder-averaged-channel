# d-constants

## Verdict

REVIEW17 summary table (line 9), item 3: "CORRECT. The fixed hopping-time channel expansions and errors, shrinking-window equivalent, variational norm, torus enclosure and reference comparison follow." Detailed verification: §5 "Steps 7.1–7.2" (line 122), "Steps 7.3–7.4" (lines 124-126), "Step 7.5" (line 128). Accepted statement (§8 item 6, line 167): "On the lattice the fixed-window leading distance coefficient is ‖W_a‖_◇ and the fixed-hopping-time composition coefficient is ‖V_{b,c}‖_◇, with (15) giving both norms as |q| plus the maximum of the momentum-torus integral of ‖G^{1/2}C(k)G^{1/2}‖_1. The five-by-five Gram matrix lies in the convex hull of the stated trigonometric surface and at most 26 atoms suffice. The finite-torus maximum d_n for n≥8 satisfies (16) and has error at most 10B_C/n²+20πB_C/n+2√5B_C√(20π/n) from the lattice value. Rounding an optimal measure and trimming its torus purification gives asymptotically extremizing lattice tests. The unassisted optimum s_* obeys |s_*−|q|−s_n| ≤ 4B_C/√n, with the pure-system grid error at most 4B_C n/m for m≥2n. The strict-assistance criterion in (18) follows. Earlier nodes used are none."

## Repairs

None required. (In the node the symbols B_C, d_n, G(μ), H_G are renamed; see `consolidation/rename/d.md`.)

## Gaps

- The referee states "There is no assertion of strict assistance at a specific time" (line 128) and no classification by intervals of a; the report leaves it open (REPORT17 §10).
- The 60% odds for a three-orbit optimiser (REPORT17 §11 item 1) are the author's guess and not refereed.
- The formula is not evaluated numerically in either document; "No sampled optimization enters the proofs".
- The identification of the diamond norm of the periodised map with the finite expression is given in the report's steps 7.1-7.2 and verified in lines 122-124 of the referee report.

## Checked

- The exact checks of REVIEW17 §7 (line 142): the author's Fourier script (`check_fourier.py`) rerun: "4x4 torus, 2 reference flags, 16 Fourier blocks, special zero mode: exact"; for q=2, C=−2, P=5, H_1=3 and momentum probabilities 9/25, 16/25 at (0,0), (π,0). These are exact identities in Gaussian-rational arithmetic; they are not checks of the inequalities (16), (17), (18).
- Norm reduction for D = id − Δ: q=1, C_{00}(0)=−1, H_G = −w_G w_G^*, norm one for every marginal; the finite-torus answer is 2(1−1/n²) and (15) gives exactly 2 (REPORT17 §9 item 3).
- ‖G‖ ≤ 5, ‖C(k)‖_1 ≤ B_C, rounding allowances 10π B_C/n, 20π/n, and ‖√G − √G'‖ ≤ √‖G−G'‖ (lines 124-126).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
