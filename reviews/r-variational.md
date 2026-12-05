# r-variational

## Verdict

REVIEW22 summary table (line 10), item 4: "**CORRECT**. (9)-(10) are identities in the stated ordered limits." Detailed verification: section 5 "Step 1" (line 105), "Step 2" (lines 107-120), "Step 3" (lines 122-127). Accepted statement 5 (REVIEW22 section 7, lines 197-205): "At every fixed 0 < h <= 20/237, in B_{d^2} set U_d = -d^{-1} log p_omega, V_{d,eta} = -d^{-1} log(a_omega(eta)/p_omega) and nu_d = p_omega mu_d/int p_omega d mu_d. With I_d(lambda, F) = inf_{pi << lambda}(H(pi|lambda)/d + E_pi F), r_+ = limsup_d I_d(mu_d, U_d), r^A_0 = inf_{eta > 0} lim_d I_d(mu_d, U_d + V_{d,eta}), r^A_0 - r_+ = inf_{eta > 0} liminf_d I_d(nu_d, V_{d,eta}). The relative transfer bounds and threshold in section 7 step 2 are valid at each fixed h, eta, with W_0 and the floors checked in section 5 of this review. Their dependencies are h-spatial (b) with the endpoint row of h-certificate, y-certified (a), (c), (d), and a-width (b). The rates use a-abel-rate (d) and a-width (a). The optional evaluation of a_omega by the box quadrature and the identification of the disorder marginal use y-quadrature (a)."

## Repairs

None required. The referee's constants are written into the node: W_0 and the constants of step 2 (lines 107-112), f, b, w, beta and the threshold (lines 114-120), the Gibbs identity (lines 122-127).

## Gaps

- The identities are in the stated ordered limits (the spatial limits at fixed width first, then the infimum over widths); they do not decide r_- = r_+ or r^A_0 = r_+ (closing paragraph of REVIEW22 section 7, repeated in the node).
- The per-sample reading of the box quadrature for the evaluation of a_omega is the report's optional remark; `y-quadrature` (a) as transcribed states the expected form. The node keeps it in a remark and does not use it.

## Checked

- p_omega, a_omega > 0 from the nonzero d-th hopping moment (-h)^d of the straight path; both at most one; a_omega <= N p_omega from Cauchy-Schwarz (line 105).
- The constant W_0 with K = 4h + sqrt(theta_0 L): the suprema of sqrt(theta_0 L) e^{-theta_0 L/8} and sqrt(8 L) e^{-theta_0 L/8} are at most 2 and sqrt(32/theta_0) (line 110); the floors A_d(eta) >= c_{2 eta} K_{2 eta}^{-2d} and P_d >= c_1 K_1^{-2d}/(128 d^2); both lattice masses at least f e^{-b d}, each error at most w e^{-beta d^2}; the integer threshold ceil(max{1, 2b/beta, sqrt(2 log^+(2w/f)/beta)}) (lines 112-120).
- The Gibbs identity H(pi|lambda) + d E_pi F = H(pi|lambda_F) - log Z with F bounded below; the three partition functions are P^L_d, A^L_d(eta), A^L_d(eta)/P^L_d (lines 122-127).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
