# e-gap

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-gap, line 7, and section e-gap, lines 124-149). The table: "The finite-patch plateau and regular stationary-phase expansion hold. The density must be identified as population-weighted, and the expansion is for one ordered pair with a local cutoff." Line 126: the source leaves dS implicit and the node's phrase "measure on the stratum" needs a metric; the "relative" remainder is meaningful only as an expansion in the common prefactor.

## Repairs

1. (a), step <1>1: min-max bound for simplicity (spacing > 8J); resultant argument for no constant gap (spacing > |g| + 8J); null critical set on analytic charts; replace "the gap has an L^1 signed density" by "the pushforward of w_ij rho_sigma dV under Delta_ij has an L^1 signed density for i != j" (total variation at most 1); replace both versions of "neither passage is uniform in N" by "these proofs give no convergence estimate uniform in N". Applied (statement (a), step <1>1).
2. (b), step <1>2: Hellmann-Feynman gradient; relative sign matrix; subtraction giving 2J A_c u = (E_j - E_i) u; converse with ordered slots; orthogonality; each cut component supports mu; continuum of potentials by additive energy translation. Applied (step <1>2).
3. (c), steps <2>1, <2>2: dimension q, codimension c >= N/2; immersion and exact Hessian kernel; nonsingular normal Hessian not necessarily definite. Applied (step <1>3, sub-steps <2>1, <2>2).
4. (3): derivative of the eigenvector and the factor two. Applied (step <1>3, sub-step <2>3).
5. Local expansion, steps <2>3, <2>4: replace the beginning of (4) by the local contribution for the ordered pair with a smooth compact cutoff on a simple full-support chart, dS Euclidean surface measure, H_perp in an orthonormal normal frame; the (j,i) contribution is the conjugate; bracket form of the remainder O(t^(-2)) inside the brackets, O(t^(-c/2-2)) absolute. Applied (statement (c), step <1>3, sub-steps <2>4, <2>5).
6. Scope remark: nodal sets are Gaussian-null (multi-affine determinant argument); null sets can affect oscillatory asymptotics; cutoff estimates give no thermodynamic decay law; small-gap counts without the weights w_ij do not estimate the weighted residual. Applied (Scope remark).
7. Check: the stated 7.3e-15 replaced by 7.2e-15. Applied (Check remark).

## Gaps

The leading power of the residual (the Fourier transform of the weighted off-diagonal gap density) has not been determined by (4); the local formula alone gives no global leading coefficient; no uniform-in-N rate.

## Checked

Constructed 10x10 patch with 50 horizontal cut dimers (eigenvalues 1, -1), mu = 1, q = c = 50, gap 2 at J = 1. Rerun: gap 2.000000, density-gradient residual 7.24e-15, normal eigenvalue counts 28 negative and 22 positive with smallest absolute magnitude 1.45815e-4; normal second difference and Hessian values 1.5766005390, 1.5766007437; directional derivative pair 0.04166555425, 0.04166555398. These are fixed, seeded geometry checks, not checks of the asymptotic formula (4).

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
