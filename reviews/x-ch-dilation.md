# x-ch-dilation

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D1.md`, table row and section "x-ch-dilation"). Basis in the report: "The series, Kraus formula and continued fraction hold. Qualify the semigroup and long-time assertions and specify the self-adjoint generator domain." Parts (a)-(c) reproduce Theorems 2, K and C of the manuscript and agree with the separate Continued Fraction draft.

## Repairs

1. Line 17 (part (a)): the last description replaced by "Each Wick pair supplies one shared momentum variable, with opposite signed kicks at its two endpoints and the branch chosen separately at each endpoint." Applied.
2. Part (c), line 38: the self-adjoint generator is specified: L defined on the domain of multiplication by sigma(v_x - v_y), L_0 tensor I bounded self-adjoint of norm at most 4d|J|; for sigma = 0 the domain is the whole space. Applied (statement of (c)).
3. Lines 46 and 97 (semigroup and long-time): the register comment replaced by the statements: for sigma = 0 the channel is the free conjugation group; for sigma > 0 it is not a semigroup; the strong Cesaro limit and the normalised Abel limit on Hilbert-Schmidt kernels are both the vacuum compression of the orthogonal projection onto ker L; any strong ordinary limit agrees. Applied (statement of (c)).
4. Proof of these statements (Taylor expansion Phi_t = I - i t L_0 - (1/2) t^2 (L_0^2 + 2 sigma^2 P_off) + O(t^3), Phi_{2t} - Phi_t^2 = -2 sigma^2 t^2 P_off + O(t^3); spectral multipliers of Cesaro and Abel averages; failure of an ordinary strong limit even for the clean model with J != 0). Applied: new step <1>4, sub-steps <2>1, <2>2.
5. Uniform resolvent convergence down to p = 0 can fail (J = 0, sigma > 0, vacuum coefficient exp(-sigma^2 t^2); even-N truncated oscillator has a zero eigenvector overlapping the vacuum, truncated integral diverges as p tends to 0 with a positive 1/p term). Applied: step <1>4 <2>3, and a sentence in the scope remark.
6. Remark (line 97): "needs degree" and "the only one" replaced by "The bound (5) applies for m > Lambda, and the Kraus truncation preserves complete positivity and trace non-increase"; the referee's example at sigma = 2.31, t = 64 (Lambda = 21856.6656, least integer in the domain 21857) added. The sufficient cutoffs concern the displayed bounds. Applied.

## Gaps

- The repaired node file has not been refereed again.
- Finite-depth kernels of the recursion have no asserted positivity property (unchanged).
- The Kraus truncation at degree m has infinitely many spatial indices on the infinite lattice (unchanged).

## Checked

- The referee compared (a)-(c) with Theorems 2, K and C of the manuscript and with the Continued Fraction draft, and verified the proofs step by step: cropped-kick limit, Hermite chaos and Parseval, the Dirichlet-measure computation of (3), the derivative bound and its minimisation giving e^{m-Lambda}(Lambda/m)^m, the Schur complement sign in (7), the Dyson majorant (2 sqrt 2 sigma |t|)^j/sqrt(j!), the return-path bound (sigma^2 t^2)^j/j!.
- Arithmetic: at sigma = 2.31, t = 64, Lambda = 21856.6656.
- The semigroup and limit statements were beyond Theorem C of either manuscript version; the referee supplied the proof (step <1>4).

## Scope of this record

The referee read the node file and its source. The repairs were transcribed into the node file by an agent, and the repaired node file has not been refereed again.
