# tt-vacuum

## Verdict

Verdict table row 4 (REVIEW48 line 12): "4. Exterior vacuum | FALSE for the proposed Schmidt-vector assertion | REPORT48's refutation is correct for nonzero disorder. The cubic coefficient and a separate example for the double-layer ranks are given below." Audit of §3.3 steps 3 to 5 (lines 59 to 67), statement 5 (line 142) and the closing paragraph (line 144): "Only the **refutation** in item 4 of the report enters as an obstruction." Status checked.

## Repairs

1. The cubic coefficient and the interval of nonvanishing, with D_4 = 4 + 4w, are the referee's (lines 59 to 63); the node follows them. At the benchmark the cubic coefficient is 2309i/6000.
2. The Bell-pair example is stated by the referee (line 65) as a capacity inequality without a converse PEPS construction; the node keeps it as stated. The doubled-leg example (C_{ij} = δ_{ij} against C_{ij} = 1, rank D^2 against rank one) is the referee's (line 65).
3. Entropy: REVIEW48 line 67 reads the entropy remark as "an entropy value generally does not determine the tolerance rank", not excluding entropy-based sufficient bounds at fixed tolerance; recorded in a remark.

## Gaps

Not reviewed or not claimed: the size of the off-diagonal entry for large z or at other cuts (the cubic expansion is small-z); any converse PEPS construction; optimal gauges or minimal PEPS in the doubled-leg example ("without an assertion of optimal gauges or minimal PEPS"). The node depends on tt-certificate for the Hilbert space, the Hermite action and the finite-power domain of the launch vector; the referee names ft-certificate (a) for this (line 142). tn-dilation is a comparison.

## Checked

Exact rational arithmetic, script exact.py (output exact.out): the Hamiltonian wV - A is applied three times to the launch vector in monic probabilists' Hermite functions (degrees 0 and 1 coincide with the normalised ones); the coefficient of the state "particle at the origin, one quantum at the neighbour" is 0, 0, 0, 2309/1000 at powers 0 to 3, and the cubic coefficient divided by i is 2309/6000. Not recomputed: the general-w value, the remainder bound 16 D_4^4 z^4/24, the PEPS statements and the tail test (analytic or elementary).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
