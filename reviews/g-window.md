# g-window

## Verdict

REVIEW7 table lines 3-8, rows "(1), ordinary average and square plateau in the joint limit" (3), "§3.1–2, finite patch, walk constants and energy tails" (5), "§3.3–4, pivot majorants and discarded strips" (6), "§3.5–6, elimination, norm divergence and companion" (7), "§3.7–8, integration and normalization" (8): all "Correct as written". Detailed in REVIEW7 §1, lines 23-41 ("Volume and localization" line 23 and 25, "Pivot chart and margin costs" lines 27-29, "Elimination" lines 31-35, "Companion and integration" lines 37-39). The report itself says (line 15) that this uniform argument is new and had not been separately refereed by its author.

## Repairs

None required. The referee only adds details (recorded in the Remark of the node file): log H_d = O((d+1)^3 2^d (1+ell^{1/4})) so log H_d <= ell^{1/4+0.001 log 2+o(1)} = o(ell^{1/2}); strips cost at most ell^{-1/4}(2e)^d ell^{o(1)}; 0.001 log 100 < 0.01 gives the ell^{-6/25} allowance; pencil derivative -I - W^T(I-gzG)^{-2}W <= -I gives uniqueness of the crossing; Abel truncation at t/T = (d+2) ell costs at most 2 h^{d+2}.

## Gaps

The statement is asymptotic in ell with no numerical onset value; the referee does not test it numerically. The step 8 passage to the joint limit is refereed under g-joint. An infinite-volume operator-norm pole gap is not asserted and not reviewed. The proof is long and compresses many estimates into single sentences; the referee follows each by recomputation of exponents, not by an independent formal derivation.

## Checked

Analytic recomputation of the exponents and constants (REVIEW7 §1): L=32(d+1) gives N=O((d+1)^2); D_L bounded with s=1/2; first term has hopping power L/4-d = 7d+8 even with JT = h^{-d}; c_s <= 2 ell; O((8e)^d Theta_d) with extra 8 e h ell for d+1; tail at K_1 gains O(e^{-N} ell^{-10}) against 2^{N/2}; total of strips at most ell^{-1/4}(2e)^d; bad-row exponent -0.119+o(1); Pi/Theta_d <= ell^{1/500} from C_d(infinity) <= 4^d. The auxiliary run (line 19) evaluated the bridge series and static coefficient and enumerated small path counts; it did not test (1) itself.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
