# el-central

## Verdict

REVIEW56 section 1, component table (line 38): "Lemma 14 & Lemma 15 (central real-energy fractional moment (28) and spectral averaging (29)): CORRECT. Two-site identity verified in exact Gaussian rationals; rank-one spectral averaging verified to 45 digits." Status in the node map: checked (the two-site identity is a check of a formula on a small system).

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required."

## Gaps

REVIEW56 section 4 gives no separate wording for the lemmas; the statement is the report's. The report does not define the strength lambda of the two artificial ports in Lemma 14 step 1 and does not define the complex measure mu_xy; the node supplies both (lambda = C_0/r of section 8, mu_xy of BRIEF56) and says so in a remark.

## Checked

REVIEW56 Question 5 items 4 and 5 (lines 156 to 162): for 2 x 2 symmetric g the identity (I - i lambda g)^{-1} g = det(I - i lambda g)^{-1} (a - i lambda(ad - b^2), b; b, d - i lambda(ad - b^2)), so G^0_xy = S_xy det(I - i lambda g)/(2 i lambda) (also in exact Gaussian rationals); the common mean has density <= 1/(sqrt(pi) w) < 1, E||g||^{1/2} <= 10, E|det(I - i lambda g)|^{1/4} <= 11 since lambda <= 1; Cauchy-Schwarz with (27) gives (28) uniformly in |E| <= 4096 using r <= r_* with no measurable selection. Lemma 15: G^0_xx = 1/(w v_x - b(E)), R_{y|x}(E) = (G^{(x)}(E) p)_y, b'(E) = 1 + sum c_k/(e_k - E)^2 >= 1; (30) holds with wide margin (max (6+|b|)^{1/8} rho_w(b) < 0.28 < 7.5); the change of variables on each branch between genuine poles proves (31); canceled poles occur only on a null set of v_x; the a.s. simplicity from the nonzero discriminant; the multiplier 2 * 10 * 8192 * 10^3 r_*^{1/4} < 10^9 r_*^{1/4}. Question 7 (line 201): the two-site identity in exact Gaussian rationals for 4 distinct site pairs of a 3 x 3 patch (a check of a formula, not evidence about the lattice); at all 9 eigenvalues of that patch b(e_j) = w v_x, |u_j(x)|^2 = 1/b'(e_j), u_j(y)/u_j(x) = R_{y|x}(e_j) to < 10^{-45} (60-digit arithmetic).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
