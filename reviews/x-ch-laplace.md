# x-ch-laplace

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D1.md`, table row and section "x-ch-laplace"). Basis in the report: "The two formulas and all bounds hold. The walk expansion has a restricted half-plane, and the source makes no special-function impossibility claim."

## Repairs

1. Lines 5 and 9: input site written w_in, with K_{xy;u w_in} and path beta: y to w_in; w kept for the lower-half-plane variable. Applied (setting, formula (1)).
2. Line 49: the characteristic function written as E exp(-i t lambda S_N), making the transform sign explicit. Applied (step <2>1).
3. Lines 40-44: after (7), "Equation (7) holds with the full resolvents for every p > 0. The condition p > 4d|J| is the sufficient range here for using the walk expansion (6) on the contour." Applied (statement, after (7)), together with the referee's Fourier-convention proof of (7) (step <1>2 <2>3: transform of the half-line functions, adjoint resolvent, L^2 bounds 1/p, Plancherel, p/2 > D|J|).
4. Line 85: the final scope remark replaced by the referee's text (order-1/N error contribution; finite evaluation at each cutoff in (1), absolutely convergent corrections in (4); no finite special-function representation established by this construction; walk expansion in (7) justified for p > 4d|J|). The p tends to 0 comparison, if retained, is specified as the normalised Abel average p int e^{-pt} Phi_t dt with the meaning of x-ch-dilation (c). Applied.
5. Source-comparison remark that "any law in spirit" is the register's description and the formula as written uses the Gaussian law: added to the scope remark.

## Gaps

- The repaired node file has not been refereed again.
- The error in (2) decays only like 1/N; no finite special-function evaluation of the exact channel is established.
- Formula (6) and the walk-expansion route to (7) hold only for p > 4d|J|; behaviour as p tends to 0 is not addressed here.

## Checked

- The referee compared the node with REGISTER CH-7, CH-9 and the manuscript's E1-E4, R1-R3 and verified: the gamma characteristic-function bound t^2 lambda^2/(2N); the four L^2 bounds (D|J|)^2, D|J|sigma, D|J|sigma, sqrt 3 sigma^2 behind C; the binomial and tail bound, including the factor 2^{-m_0-1} e^{8a} for N >= 4a via -log(1-x) <= 2x; the ODE sigma^2 g' + z g = 1 and the single erfcx value -i sqrt(pi/2) erfcx(N/(sqrt 2 sigma t))/sigma at z = iN/t; the site factors and the quotient [G(z)+G(w)]/(z+w); positivity of the difference from G(z)G(w) at w = conj z for sigma > 0.
- No numerical check.

## Scope of this record

The referee read the node file and its source. The repairs were transcribed into the node file by an agent, and the repaired node file has not been refereed again.
