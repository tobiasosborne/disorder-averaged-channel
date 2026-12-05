# qa-rank-one

## Verdict

REVIEW29 summary table, item 4 (line 12): **CORRECT** (``Positive rank-one witnesses'', REPORT29 B.1–5 and E.1–2, summary item 3): ``A common explicit threshold at fixed $h$ excludes all positive rank-one violations, including time-dependent vectors. The stated signed and row restrictions and the instantaneous vacuum estimate also hold.'' Audit: REVIEW29 §4 (lines 109–124, B.1–5). Accepted statement 3 (line 269). The referee states (lines 111, 269): ``The separate coherent-information inequality qc-mixed supplies no step of this proof''; ``The proof does not use qc-mixed.'' And (lines 115, 269): ``Rank-one tests alone do not decide (9), as shown by accepted statement 8 at $\varepsilon=h/100$.''

## Repairs

None of the mathematics. Two points where the node follows the referee's wording: the row mass bound $y\le2\cdot4^{-L}<h/4$ (REVIEW29 line 124; the report says ``below $h/2$''); and the insufficiency of rank-one tests (part (g) of the node) is the referee's deduction in REVIEW29 B.2 (line 115), not a step of the report.

## Gaps

``This family does not cover arbitrary joint core–tail observables'' (REVIEW29 line 124, B.5). The exact support functions are valid for the specified mode spaces (accepted statement 3). The time $s_{\mathrm{rk}}$ is explicit and depends on $h$ (line 113). The report does not say in which receiver the two-dimensional exterior space lies (reading of the node).

## Checked

The exact register script reproduced the exterior Bell eigenvalues and the coherent core–row test in both receiver-swap sectors, and the pure core and exterior cases (REVIEW29 line 122, lines 254–257): exact matrix algebra, no disorder sampling, no simulation. The leading-model eigenvalues $(1-3p)/2,(1-5p)/2,p,0$ and the bound $1/2-h/2$ were rederived (line 111).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q2** (section "Q2. The receiver of the exterior and core-row tests"). Verdict: CORRECT AFTER REPAIR. Statement change: yes: the receiver convention of (c) and (d) is made explicit.

- Repair and where it landed: `nodes/qa-rank-one.tex`: statement (c) (receiver, Gamma, s and X chosen together: rectangle B_m, Gamma_{s,m}, s_m, X in l^2(Lambda_m) minus l^2(S); plane B, Gamma_s, s_infty, X in l^2(Z^2) minus l^2(S); left side of (2) is s(|z><z|), with s_m replaced by s), statement (d) (receiver, Gamma, s, X of (c); unused direction in the chosen receiver; g with Gamma; left side of (3) is s(O)), proof steps <2>1, <2>2 (common-kernel projection of the chosen receiver) and <1>4; remark `Repair.` added (quotes the referee's reason, the Bell vector example with plane support value 3/4 and restricted value 0); Reading (ii) rewritten (REVIEW_T4 Q2 settled it); provenance names REVIEW_T4. Formulas (2), (3) unchanged..
- Checked by the referee: the referee confirmed the formulas (2), (3) for the specified mode spaces; the top eigenvalue 1+lambda of the two-placement sum, the symmetric-sector block (diagonals G_c, G_t, off-diagonal a_c a_t/4) and the dominance of the antisymmetric block; the symbolic B.3 check `theory/large_t/scratch29/check.py` reproduces both swap-sector blocks (fresh run: `theory/large_t/reviewT4_scratch/scratch29-check.log`). The counterexample to the physical-restriction reading is the referee's (Bell vector on two exterior physical sites outside Lambda_m: plane support value 3/4, restricted observable zero, support value 0).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
