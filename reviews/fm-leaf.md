# fm-leaf

## Verdict

Verdict table row 3 (REVIEW47 line 9): "3 | CORRECT AFTER REPAIR | State the positive-rule lower bound for probability rules and restrict the width-independent contour count to the stated conditional pole classes. The corrected statements and constants are in section 3." Section 3 "Leaf quadrature, repaired statement and proof", steps 1 to 4 (lines 58 to 70). Accepted statement 3 (line 193), "Accepted after repair, conditional quadrature": "For a scalar conditional Cauchy kernel at distance at least a=b/sigma>0, the Gauss-Hermite error with k=n-1>=1 is at most (2/a)(2^{-k}+e^{-a sqrt(k/e)}). Any common real probability rule for every translate at height a, at absolute error epsilon, needs at least 1/[a(pi M+epsilon)] nodes. The modified positive Gaussian rule integrates P/D through degree 2n-1 for the prescribed product D in section 3, and two nodes suffice for one prescribed conjugate pair. The complex one-sided kernel rule has 6 ceil(t)+1 nodes and error 6e^{-2t}, t>=1; for one opposite-side product pair it has at most twice this count and error 6e^{-2t}/a. No earlier node is needed."

## Repairs

(1) The positive-rule lower bound is stated for common real probability rules (total weight one, one rule for all translates at height a); "A translation-dependent rule such as the rule in <1>2 is outside this uniform lower bound" (step 3, line 68). Applied in node part (c) and its proof step 4. (2) The width-independent contour count is restricted to the stated conditional pole classes: a single-sided simple kernel (Im p>0, "integral interpreted at positive pole distance"), and the opposite-side pair with |p-q|>=2a, error 6e^{-2t}/a and at most 2(6 ceil(t)+1) nodes, t=max(1,(1/2)log(6/(a eps))); "Higher pole orders require bounds appropriate to those orders before invoking a node count"; "The complex weights and nodes here evaluate a conditional integral; the positive product-law tree uses real physical witnesses" (step 4, line 70; step 1, line 60: "A general integrand with poles on both sides cannot be shifted by the same fixed amount in one direction"). Applied in node part (d) and the remark Repair. (3) The referee's integrals of the edge norm, 2e^{9t/8}/c, and of the Fourier aliases, 2e^{9t/8-pi t|j|}/c, with the trapezoid error 4e^{9t/8}/[c(e^{pi t}-1)] <= 5e^{-2t} and the discarded-sample bound e^{-4t}, are used in node step 5.

## Gaps

The modified moments of the prescribed-pole rule are an input and depend on the continuation (step 2, line 62: "This is a conditional existence and exactness result with the modified moments as input. For continuation-dependent poles its nodes also depend on the continuation"). The Gauss-Hermite bound is a sufficient bound. The prescribed-pole construction is classical (Gautschi, abstract consulted); the referee did not read the full text. Pole orders above one are not covered.

## Checked

Nothing was computed; the referee reports no script for this node. The estimates were read and checked in the text (lines 60 to 70).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
