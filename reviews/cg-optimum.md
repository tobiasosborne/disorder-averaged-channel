# cg-optimum

## Verdict

CORRECT. REVIEW50 verdict table, row 2 (line 8): "Optimal Gaussian occupations and truncation | CORRECT | The minimum is attained for every retained mode count in the same frame. The projection statement is one-sided and at a single time." Section B (lines 33 to 41), Record B (line 35), steps 1 to 5 (lines 37 to 41), including B.5 (the pair-vector corollary, line 41). Eligible as accepted (section J, line 144). Earlier inputs: sp-frame (b) through A (cg-gram); the definition of the pair state of mm-reached for B.5 (section G, lines 104 to 106). sp-frame (c) and tn-bases (e)-(g) are precedents only.

## Repairs

REPORT50 section 6 (item G3) claim about "every higher-moment observable" is replaced (step 5, line 41): "must read: higher number moments can depend on interference and are not given by the normal and anomalous matrices. For example <X_x^4>=3 at all times by the unchanged field marginal." Applied in the remark "Repair" of cg-optimum. Also (step 3, line 39): "Neither the minimization nor a large mean tail determines the vacuum probability", with the example |1> versus sqrt(1-1/L)|0>+|L>/sqrt(L), L>=3 (normal mean one, zero first and anomalous moments, losses 1 and 1/L): applied in cg-optimum (e) and the remark "Scope". The step-2 instruction "At general s set beta=0 before expanding, since the first moments can be nonzero" is applied in cg-optimum (c) and step 2 (in the node, the displacement of a competing frame is zeta).

## Gaps

None for the stated minimum. Not covered: the number law of the many-mode state, the reduced state spectrum, tensor-network bond ranks, the actual vacuum probability; the minimisation is of the sum of occupations ("This proof optimizes the sum of occupations. Optimization of the actual vacuum probability is a separate problem", REPORT50 step 2). The plane statement is for finite m and for frames with bounded Bogoliubov coefficients and bounded inverse canonical transformation, at each fixed time.

## Checked

Hand verification by the referee (steps 1 to 5): the covariance blocks I, 0, I+4G, the squeezed number (e^{2r}+e^{-2r}(1+4n)-2)/4 and its minimiser, the CCR identity UU*=I+VV* and the projection argument, the vacuum and degree indicator bounds, the plane convergence of squeezes (deficits at most r_k^2/4). Section J (line 142): the exact Taylor/Wick plaquette check of the matrix entries that B uses (formula check only). The oscillator example of step 3 was checked by the referee ("really has the same normal mean one and zero first and anomalous moments, with losses 1 and 1/L").

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
