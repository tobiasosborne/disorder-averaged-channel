# x-ch-anylaw

## Verdict

ACCEPT (`theory/large_t/REVIEW_D1.md`, table row and section "x-ch-anylaw"). Basis in the report: "The two-frequency proof and constants hold. Clarify that absolute convergence includes the hopping weights." No repair of the mathematics is required; the referee lists clarifications.

## Repairs

1. Lines 5, 19 and 26: w_in for the input site, w kept for the complex variable. Applied (setting, walks, display (1)).
2. Line 5: "The site law may be Gaussian or any common real probability law; no moments are assumed." Applied.
3. Line 29: the convergence sentence replaced by: the sum over alpha, beta of |J|^{m+n} int |partial_z partial_w Psi_{alpha,beta}| dE dE' is finite (the absolute sum used in Theorem F). Applied.
4. Line 50: "On Z^2 the condition is eta > 4|J|, hence eta > 4 at J = 1. The displayed bound has an exponentially increasing prefactor at fixed eta. The frequency formula and convergence hold for every fixed t > 0." Applied (scope remark).

## Gaps

- The repaired node file has not been refereed again.
- The e^{2 eta t} prefactor of (2) limits the error bound to short times at fixed eta.
- The uniform-law formula (historical comment of the register) and the Cauchy example are one-site algebra and not a separate result; the referee notes that the uniform transform follows by an antiderivative with the logarithm branch fixed by g(z) ~ 1/z.

## Checked

- The referee compared the node with REGISTER CH-6 and Theorem F and verified: the Neumann series with ratio at most D|J|/eta, the sign (-J)^m, the mixed quotient by partial fractions, positivity of mu_{1,1} - g(z)g(w) at w = conj z (zero at zero width), the Gaussian Stieltjes transform, the Fourier inversion with the double pole (coefficient 2 pi t e^{-eta t - i lambda t}) and the modulus integral pi/eta, the count sum_{m=0}^q (m+1)(q-m+1) = binom(q+3,3), and the prefactor e^{2 eta t}/(4 eta^2 t^2). The Cauchy example numerator z - w + 2 i gamma was checked.
- No numerical check.

## Scope of this record

The referee read the node file and its source. The clarifications were transcribed into the node file by an agent, and the node file has not been refereed again after them.
