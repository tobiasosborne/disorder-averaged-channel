# zb-grouped

## Verdict

Verdict table row 5 (REVIEW42 line 11): "5. Grouping pivots | CORRECT | The refutation concerns constant grouped weights subject to the universal centered-word test. The conditioned two-hop formula is exact. The proposed contracting transfer remains conjectural." Section 4 (lines 80 to 84, "step 1" and "Steps 2-3"). Accepted statement 5 (line 149): "For any integer m>=1, 0<s<1, and scalar d_s <= f <= 1 with T_s^m f <= A_m f at every shift, the per-edge factor is at least A_m^{1/m} >= lambda_c with lambda_c given in section 4 above and D_c, B_c as in REPORT42 section 3.3 step 5. With Jensen's bound and N = 256, mu A_m^{1/m} >= 1.032330 at 10.1 and >= 1.001896 at 10.60. Hence grouping any fixed number of pivots under these hypotheses cannot give a summable constant-weight walk expansion there. The conditioned two-hop contribution before imposing the universal test is REPORT42 (5), with the terminal convention in section 4 above."

## Repairs

None required (the verdict is CORRECT). The referee's formula g_j = (r_j + N_0 r_l/u)/p (line 82) is the one used in the node (with the renamed link parameters).

## Gaps

The step <1>3 of the report (what a genuine two-pivot improvement requires) and the contracting transfer are not proved and not accepted: the referee says the "proposed contracting state-dependent transfer ... remain[s] open" (line 158) and "A transfer with path-dependent outgoing weights would have to prove a new iteration inequality on reachable states" (line 84). The numbers at 10.1 and 10.60 use the lower walk bound mu_SAW > 2.625622 of Jensen (a literature input, `in-saw2` (iii)), read by the referee in the full-text preprint (line 21) and not recomputed. The other rows of the table column (lines 70 to 78) are in the review but not in the accepted statement.

## Checked

Line 82: the identities of step 1 "are symbolic rational identities, also checked by direct inversion in the referee scratch"; the referee's command list (line 116) includes review42_scratch/identities.py ("Exact algebra checks"). Line 107: the scalar output including the centred multipliers matches byte for byte (constants.py, review42_scratch/constants.out). Line 84: the top eigenvector of the retained star matrix has a nonzero first component and its eigenvalue on the centre/normalized-row plane is at least lambda_c; even j removes all sign cancellations. Last column of the referee's table (line 70 to 78): 2.042574, 1.697732, 1.393725, 1.187157, 1.032330, 1.007819, 1.001896, .971774, .965241 for w = 2.309, 4, 6, 8, 10.1, 10.50, 10.60, 11.13, 11.249903. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- ZB2 ((b), (c), strictness from `in-saw2` (iii)): CORRECT. No change.
