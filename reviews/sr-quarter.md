# sr-quarter

## Verdict

REVIEW28 summary table (line 14), item 6: "**CORRECT**. The worst finite-domain quarter moment has a lower semicontinuous rate, and (13) is an attained minimum. The comparison to r_- uses the smaller h range l >= 10^7. Formula (14) holds." Detailed verification: section 4 (lines 126-165). Accepted statement 6 (REVIEW28 section 7, line 229).

## Repairs

None required. Referee clarifications written into the node: the supremum in (9) is over all finite deterministic induced subgraphs and all pairs with b_1 - a_1 = n, with no restriction on transverse separation, shape or size (line 128); ordinary Fekete subadditivity is not an assumption: the product bound (12) is an upper bound giving subadditivity with an error in the log F direction (line 143); it is gamma that is lower semicontinuous, the minimum on every compact J exists, and "Continuity of gamma itself is neither used nor established" (line 155); the rate holds for 0 < h < 1/64, the comparison with r_- uses l >= 10^7 (line 161); the bridge gives no matching upper bound and no proved improvement of the lower endpoint of r-enclosure (line 161); (14) permits the minimising energy to move with n (line 163).

## Gaps

- The pointwise marked rate and its identification with the lattice rate are not established (report summary item 5; referee lines 163-165).
- Equality of the plateau rate with r^A_0 still requires a converse exponential comparison, which is the rate form of the existing criterion y-certified (d4); the entropy and marked-probability formulations of r-variational and r-gap are not verified by REPORT28 (line 165).
- The statement of the report about the o(i+j) defect of multiplicativity at fixed E is recorded in a remark only; no polynomial reverse bound.

## Checked

- Constants of (10): z_0 = 8 sqrt(h), z_1 = sqrt(z_0), C_1 = sqrt(2/(1 - z_0)), p_* = h M e^{-(K + 6h)^2/2}, A_0 = p_*^2 (6h)^{-1/4}, B_0 = 6^{1/4} p_*^{-2}; the half-moment path sum 2 z_0^{|a-b|_1}/(1 - z_0); floor G_{ab} >= (6h)^{-1} 6^{-n} on the event of all detunings in [5h, 6h] (line 130).
- K_1 = 4 + 2 (log B_0 + b_0)/a_0 from Y_i = ceil((i log B_0 + b_0)/a_0) (line 135).
- The cut identity (11) and the bounds 1 + 2M/(1 - 1/4) and 2(1 + 2 sqrt(2) M/(1 - 1/4)) < 6 (line 137); (12).
- Subadditivity with error, D_0 = 2 + log^+(6 h^{1/2} K_1^2), doubling sum less than 3 D_0/sqrt(k), binary assembly cost less than 5 D_0 sqrt(v) plus D_0 sqrt(v) (line 143); the sup formula gamma = sup_k [-c_k] (line 148).
- Continuity modulus |E' - E|^{1/4} C_1^2 ((1 + z_1)/(1 - z_1))^2 (line 152); (13) by maximisers and a cluster point (line 155); bridge q_n(E) <= 4 M h^{1/4} N sup_{j >= n-1} F_j and Q_n <= 64 M h^{1/4} N e^{-(g_I - epsilon)(n-1)} (lines 157-161); (14) by subsequences and cluster points (line 163).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B1 (REVIEW_T3 lines 293 to 334). Verdict: "CORRECT AFTER REPAIR" (no statement change). The referee checked the real depleted paths with the centered Gaussian cost: for real b, E|v-b|^{-s} <= E|v|^{-s} (layer-cake, centered intervals maximise Gaussian mass); c_{1/2} = 2^{-1/4}Gamma(1/4)/sqrt(pi) <= 1 + 2M < 2; conditional integration along the path with all on-path potentials independent standard Gaussians.
Replacement applied: the proof of step 1.1.1 (here step 1, sub-step 2.1, "Upper bound") is replaced by the referee's block, which cites `s-remainder` (step 2.1 of step 1.1). `s-remainder` is added to the dependencies of the node head and to the "depends on" cell of the row in `consolidation/dagrows/sr.md`. The owner's remark "The single-site cost; owner's note of 2026-12-05" was changed in its last sentences: it now says that item B1 examined the passage, found it correct after repair, and that step 1.1.1 carries the referee's proof. The referee's "Downstream": "The factor 8 sqrt(h) is used for summability ... No downstream constant needs changing."

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
