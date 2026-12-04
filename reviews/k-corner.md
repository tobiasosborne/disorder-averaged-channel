# k-corner

## Verdict

REVIEW8 table: line 27 (row "F4.1–2, identity (13), Gaussian response, checks, and square summability"): "Correct as written" ("Divided differences give the smooth and atomic terms with the displayed signs, and Gaussian covariance and Bessel give the integrated and squared checks."); line 28 (row "F4.3, spatial Gaussian response bound (14)"): "Correct as written" ("The shifted two-site compression and the unshifted two-endpoint bound give complementary integrable bounds with the claimed constant."). Detailed review: REVIEW8 §8, lines 174 to 183.

## Repairs

None required.

## Gaps

Absolute summability or exponential decay of the response at all disorders is not established; the bound (14) is algebraic (REPORT8 line 243). The finite-box corner decomposition need not commute with the thermodynamic limit, and the referee notes that the integrated off-diagonal cancellation shows one cannot bound the atomic corner term alone by the decay of the combination (line 183). No new benchmark escape interval follows.

## Checked

Lines 174 to 181: test against smooth phi, divided differences f^[1] with -f^[1](E_i,E_j) = integral of phi over (E_i,E_j) divided by E_j - E_i and diagonal phi(E_i), giving the positive sign, the factor two and the corner weight; almost sure simplicity (nonzero discriminant polynomial); integrated identities by orthonormal completeness; the reference-subtracted occupation integrates to -H_xx; Bessel bound Var(n_x)/sigma^2 <= 1/(4 sigma^2). Line 183: sign of the Gaussian integration by parts, shifted two-site compression with norm at most 1/(eta+1), cost e, unshifted bound pi^2 M^2 k^2/eta^2, integral of the minimum 2 pi M sqrt(e) k. Checked algebraically; no numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
