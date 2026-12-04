# x-ct-continuum

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D1.md`, table row and section "x-ct-continuum"). Basis in the report: "The channel convergence follows from the cited input. Specify the Fourier representation of the diagrams, supply the finite-box and cutoff proofs, and restrict the Taylor-series conclusion to the scattering coefficient." Sources: REGISTER CT-1 to CT-4 and the continuum chat.

## Repairs

1. (a), line 11: the hypotheses of the Hsu-Labbe input stated (standard white noise, even compactly supported smooth mollifier of mass one, renormalisation constants; Theorem 1 and the dimension-specific conclusions after Propositions 3.8 and 4.9), with the remark that the citation does not directly cover the Gaussian covariance cutoff of (b) as the mollifier. Applied (statement of (a)).
2. (a), scaling: the variance computation, the kinetic symbol limit and the unitary change of length r = (varkappa/sigma_wn)^{2/(4-d)} for general varkappa, sigma_wn. Applied: step <1>1.
3. (a), proof: strong C_0 functional calculus with spectral cutoff, uniformity in t on [-T,T], metrisation of strong resolvent convergence for convergence in probability; at line 42 the bound min{2|u||w|, |w||(U_eps - U)u| + |u||(U_eps - U)w|}, supremum over [-T,T] before expectation; counterterm phases cancel. Applied: steps <1>2 and <1>3 (replacing the old <1>1 to <1>3).
4. (b), lines 17-22: determinant claim replaced by the reading "for each pairing and branch assignment and fixed times and incoming momenta, Fourier transform in the common outgoing momentum shift; ... inverting the outgoing shift transform, when required, is a separate operation"; the proof (Fourier convention, pair measure, signed transfers, the matrix Q, box approximation, diagonalisation, branch of the square root). Applied: statement of (b) and step <1>4.
5. (c), proof of (4) (periodic box, first-order Duhamel amplitude, Riemann sum, squared integral, Gaussian momentum integral). Applied: step <1>5.
6. (c), exact replacement calculation for (5): I_2 and I_3 in closed form, large-b expansions, the products sigma_wn^2 t/(4 varkappa) and sigma_wn^2 sqrt t/(sqrt 2 pi^{3/2} varkappa^{3/2}); at t = 0 everything vanishes. Applied: step <1>6, and the check remark rewritten (the pointwise large-b_0 asymptotic is non-integrable at s = 0 and is not used).
7. (d), line 35: replaced by the referee's text (order-two scattering contribution C_varpi(0) t^2 + O(t^4) at fixed cutoff; 3D limit proportional to sqrt t; termwise Taylor coefficients do not pass to this contribution; same divergence of the t^2 coefficient on the lattice; concerns the escape observable at second order only); the proof of the lattice t^2 coefficient sigma_wn^2 a^{-d}(1 - 1/M_sites) and of the limit of the Born contribution. Applied: statement of (d) and step <1>7.
8. Literature qualifiers (Chouk-Gairing-Perkowski Proposition 6.1; Hsu announcement; whole-space theorem concerns mollification of continuum noise; the whole-space lattice claim read as an account of what the session verified). Applied: statement of (d) and a remark.

## Gaps

- The repaired node file has not been refereed again.
- The input (strong resolvent convergence) is literature, not proved here, and does not directly cover the Gaussian covariance cutoff as mollifier.
- The complete order-sigma_wn^4 contribution is not computed; the limit and obstruction statements concern one perturbative contribution and the t^2 coefficient only.
- Direct whole-space lattice-to-continuum convergence in three dimensions is not verified.

## Checked

- The referee compared the node with REGISTER CT-1 to CT-4 and the chat; the constants agree. The chat's section 2 specifies the Fourier transform in the common outgoing momentum shift before the determinant reduction, which the node omitted.
- Exact recomputation of (5): I_2 = (t/b) arctan(bt) - (1/(2 b^2)) log(1 + b^2 t^2); I_3 = (4/b^2)(sqrt((sqrt(1 + b^2 t^2) + 1)/2) - 1) = 2 sqrt 2 sqrt t b^{-3/2} + O(b^{-2}).
- Exact lattice t^2 coefficient E|Q_perp H_a phi_0|^2 = sigma_wn^2 a^{-d}(1 - 1/M_sites).
- No sampling.

## Scope of this record

The referee read the node file and its source. The repairs were transcribed into the node file by an agent, and the repaired node file has not been refereed again.
