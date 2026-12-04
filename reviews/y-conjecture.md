# y-conjecture

## Verdict

Not proved. REVIEW19 summary table (line 11), item 5: "Fixed-disorder comparison at every tolerance: **NOT PROVED**. This is explicitly a conjecture. The existence of a single plateau spatial rate and the possible strict rate gap on the Gaussian lattice remain open." And item 4 (line 10): "The lower bound in (17) at arbitrarily small $b$ remains open." The referee does not review the odds; they are the report author's subjective estimates (REPORT19 summary item 5 and \S11) and are not evidence.

## Repairs

None. The node keeps the comparison at every tolerance and the estimate (17) out of every accepted node: `y-comparison` asserts the comparison only for $\varepsilon>E(h)$, `y-certified` only the coarse range $\varepsilon>2\log K_0-\theta_0/2$ and an equivalence, `y-quadrature` only a conditional reduction.

## Gaps

- Both (a) and (b) are open; (c) is a proposed refinement of the enclosure (REPORT19 \S11 item 2) with no argument given.
- Neither equality nor strict inequality between the zero-width Abel rate and the upper plateau envelope at a single fixed disorder follows from the proved enclosure; no square-lattice counterexample is obtained (REPORT19 summary item 5, \S10).

## Checked

Nothing is checked; nothing is sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
