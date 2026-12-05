# r-seam

## Verdict

REVIEW22 summary table (line 8), item 2: "**CORRECT**. The uniform conditional claim is false. Both detached lower bounds and the through upper bound hold on the stated positive-probability slab sets, uniformly over the entire seam." Detailed verification: section 4 "Steps 1-3" (lines 87-95). Accepted statement 3 (REVIEW22 section 7, line 193): "For every h > 0 and integer n >= 2, use the two n x n open square slabs and one-column seam of section 6. The open slab sets specified by entry deviations less than h/[100 (n+1)^6] from 0 and 32h, respectively, have positive Gaussian probability. The detached left-to-right bottom-corner plateau in each slab is at least (n+1)^{-12}. For every seam vector, the joined plateau from the left bottom corner to the whole far column is at most (2n^2 + n)^2 (4/15)^{2n-2}. This precludes the stated sample-uniform polynomial-cost lower bound. The proof is direct and has no earlier-node dependency."

## Repairs

None required. The referee's constants are written into the node: the corner amplitude 8/(n+1)^3, the gap 4h sin(3 pi/[2(n+1)]) sin(pi/[2(n+1)]) >= 12 h/(n+1)^2 including n = 2, the perturbed corner amplitudes at least 7/(n+1)^3 and plateau 7^4 (n+1)^{-12}, the compression bound (11 h)^{-1} (4/15)^{n-1}, the factor 1/121 dropped (lines 89-95). The statement of the node asserts the detached lower bound (n+1)^{-12} of the accepted statement 3; the referee's 7^4 (n+1)^{-12} (line 89) is the ground-state term in the proof only.

## Gaps

- The statement refutes a sample-uniform conditional implementation of polynomial-cost planting; it does not refute the annealed lattice inequality (the small probability of the prepared slabs prevents any inference), as the node says.
- Nothing about Gaussian measure beyond the positivity of the probability of the open slab set is used.

## Checked

- Dirichlet sine ground state, corner amplitudes at least 8/(n+1)^3 by sin z >= 2z/pi; the gap bound including the endpoint n = 2 (line 89).
- Perturbation: eigenvalues move by at most delta (Rayleigh quotient, min-max); the complement norm at most delta/(g - delta); the distance at most 2 delta/(g - delta) < 1/(n+1)^3; corner amplitudes at least 7/(n+1)^3 (line 89).
- At every joined eigenvalue one slab centre is at distance at least 16h, all detunings exceed 15h; the compression bound (15h)^{-1} sum_{k >= n-1} (4/15)^k = (11h)^{-1} (4/15)^{n-1}; the eigenvector norm at the outer column at most z = (4/15)^{n-1}/11; an eigenspace of dimension k contributes at most k z, the sum of squares at most N^2 z^2 with N = 2 n^2 + n (lines 91-95).
- The ratio to the product of the detached plateaux is at most N^2 (n+1)^{24} (4/15)^{2n-2}. The referee's rational script covers the slab constants (REVIEW22 section 6). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
