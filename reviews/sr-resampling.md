# sr-resampling

## Verdict

REVIEW28 summary table (line 12), item 4: "**CORRECT**. Equation (4) holds with 1/(40*16^4). Its expectation is joint." Detailed verification: section 1, paragraph "§3 ⟨1⟩3" (line 31). Accepted statement 4 (REVIEW28 section 7, line 227): "At every h > 0 and real deterministic E, for the uncut finite rectangle and the source, ports and target of item 3, (4) holds with 1/(40*16^4) and the stated common deleted-graph expectation of |g|e^{-17g^2/8}rho(t_u)rho(t_v)|p_a|^2||1_S z||^2/(||p||^2+||z||^2). Input is g-marked (b), together with the Gaussian mean convolution for the continuous version."

## Repairs

None required.

## Gaps

- The referee (line 111, section 3) states that neither the single retained bond estimate nor Gaussian energy matching supplies a lower bound for the joint expectation on the right of (4); it still has to be compared with the independent copies. The node says so in its Scope remark. No bound sufficient for the integrated hypothesis of sr-criterion is assumed or proved.

## Checked

- The retained length of radii is at least 73/120 > 1/2, with both signs safe: the cancelling sign can only be one, requiring |z_a| >= 15|p_a|/32 and an interval of length at most 4/15; the second removal requires |r - |p_x/z_x|| < 1/16 and loses at most 1/8 (line 31).
- The sign-pair Gaussian formula with g in place of h makes at least one product at least rho(t_u)rho(t_v)e^{-17g^2/8}; the denominator at either sign is at most r^2(1 + r^2)(U + V) <= 20(U + V); the numerator at the favourable sign is at least |p_a z_x|^2/16^4 (line 31).
- For E_j -> E almost surely G_D(E_j) -> G_D(E) for all large j; Fatou's lemma applied to the nonnegative right side makes its expectation lower semicontinuous, including at a possible zero of g; with continuity of the annealed density this extends the almost-everywhere bound to every deterministic E (line 31).
- No sampling. (The author's rational check of the Jacobian of the two resampled potentials on an uncut 3 x 4 patch, REPORT28 section 8 item 2, is an algebra check on a patch and is not part of the proof.)

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B2 (REVIEW_T3 lines 336 to 351). Verdict: "CORRECT". "In sr-resampling the nonnegative conditional lower bound on the twice-deleted graph is continuous in the real energy along each deterministic sequence outside the fixed-energy pole null set"; the expression is continuous also at g = 0; Fatou makes the expected lower bound lower semicontinuous, so the inequality extends to every deterministic energy. "The finite-graph lemma establishes their present scope and no change is needed." No replacement; a sentence was added to the remark Reading.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
