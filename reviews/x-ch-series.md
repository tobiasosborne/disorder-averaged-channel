# x-ch-series

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D1.md`, table row and section "x-ch-series"). Basis in the report: "State the channel weights in the divided-difference bound. Parts (a)-(d) then follow, and the deterministic check in (e) reproduces the reported rounded values." Source: register rows CH-1, CH-3, CH-4, CH-5, CH-11 and the full channel manuscript, with W replaced by sigma.

## Repairs

1. Line 5 (setting): the formulas with ordered time simplices are stated for t >= 0; negative-time entries follow from the displayed conjugation identity. Applied (statement, setting). Audit (consolidation/audit/drafts.md): the sentence "Every part holds for every finite real time", left beside the new restriction, was reduced to "Every part holds for every sigma >= 0", since the referee's repaired statement restricts the ordered-simplex formulas to t >= 0 and gives negative times by the conjugation identity.
2. Lines 48-52 (divided-difference bound): the bound is stated for the weighted channel sum, with weight (-1)^n sigma^(2n) prod eta_{c_j}, summing absolute values of the weighted coefficients of (5) over all 2^(2n)(2n-1)!! pairings and branches. In the unweighted reading the bound is false (J = 0, sigma = 0, n = 1, m = 0: the L,L diagram is t^2/2 times the identity map, the printed majorant is zero). Applied (statement of (c)).
3. Lines 89-90 (proof of the bound): supplied steps identifying the weighted sum with the channel locally (crop, Duhamel, Wick, kicks Q and -Q, uniform bound sum (2 sigma^2 t^2)^n/n!), then |Omega| = 1, |lambda_j| <= 4d|J|, binomial(m+2n, 2n) terms in S_m, and the displayed identity. Applied: new step <1>3 <2>1 and rewritten <2>5; the old sub-steps <2>1 to <2>4 of <1>3 are renumbered <2>2 to <2>5 and the cross-reference inside is updated.
4. Line 61 (part (e)): the rounded comparison values and the statement that these are two approximate computations (ten-node-per-site quadrature, degree-nine Hermite generator, maximum difference over sixteen entries rounds to 9.0e-15); first two subscripts of K_{13;03} denote the output. Applied.
5. Line 107 (check remark): "The archived channel/check.py reproduces the check." replaces the sentence that the script was not examined. Applied.
6. Remark on signed truncation: the referee's example (J = 0, one-pair truncation on the equal superposition of two distinct sites, eigenvalues (1 +- (1 - sigma^2 t^2))/2, one negative for sigma^2 t^2 > 2). Added to the remark, marked as the referee's.

## Gaps

- The repaired node file has not been refereed again.
- Error control grows with sigma t and |J| t; nothing is uniform in time (unchanged).
- The manuscript's bridge reference serves as attribution only; the displayed proofs use direct Gaussian moments and bounded-hopping expansions.

## Checked

- The referee compared the node with the manuscript and with REGISTER CH-1, CH-3, CH-4, CH-5, CH-11; verified (a)-(d) step by step (finite-potential domination, covariance as Gram matrix, Bessel factors, simplex and partial-fraction integrals, nearest-neighbour transfer with bracket tending to t^2 as sigma tends to 0).
- Reran the archived check script (deterministic): 10^4 Gauss-Hermite nodes, Hermite generator of dimension 16 binom(13,4) = 11440. K_{13;03}: -1.2370031040400165e-17 + 0.23961175759405912 i against 0.23961175759405826 i; maximum difference over sixteen entries 8.992811110806602e-15. This compares two approximate computations and is a check of signs and bookkeeping, not evidence about the lattice.

## Scope of this record

The referee read the node file and its source. The repairs were transcribed into the node file by an agent, and the repaired node file has not been refereed again.
