# h-certificate

## Verdict

Verdict table (REVIEW4 lines 6 to 8): ``§2 steps 1--3, scalar estimate and scaling: Correct as written. The paired lower envelope is monotone in the positive detuning, enabling Jensen and the scaled loss'' (line 6); ``§2 step 4, shifted-moment bounds and finite sums: Correct as written. The code uses outward bounds, and the accepted rectangles cover the full parameter domain'' (line 7); ``§§2--3, thresholds 12, 11.90 and 11.85: Correct as written. Each lower sum exceeds its required loss and each walk contraction is strictly below one'' (line 8). Section 2 of the referee text (lines 43 to 63): ``All three thresholds are certified, including the full half-line from 11.85'' (line 63).

## Repairs

None required. The referee remarks (not corrections) that the report's script uses one extra unit outward in its integer conversions (line 55), which was kept, and that the margin at $11.85$ is $.000000260$ (line 61).

## Gaps

The referee gives the first-hop factor $\Gamma_h=ch^s/\alpha(h)$ its justification in the spatial paragraph (lines 39 to 41), not in section 2. The referee does not claim that (3) is necessary for (1). The table values for the walk contraction ($.999664$, $.999749$, $.999887$) are reproduced in the referee's table (line 59 to 61). Nothing was left unreviewed in this node.

## Checked

The referee reran all three certificates (line 24, line 63): required loss upper / certified loss lower / margin / walk contraction upper: $12.00$: $.449753122$ / $.449824025$ / $.000070903$ / $.999664$; $11.90$: $.453705464$ / $.453792174$ / $.000086710$ / $.999749$; $11.85$: $.455357856$ / $.455358116$ / $.000000260$ / $.999887$ (lines 57 to 61). Also reran with explicit endpoint hulls for interval maxima and minima, verified the rectangular coverage in each slab, and replaced the Gamma evaluation by an elementary enclosure (Taylor polynomial of $m\int_0^\infty e^{-x^m}dx$ through $x^m=48$, alternating remainder, incomplete Gamma tail $48^{1/m-1}e^{-48}$); ``The loss bounds were identical'' (line 55). The derivative of $h^s[1-(1-\lambda)(h/h_0)^{2(1-s)}]$ is positive for each certificate (line 49). All integer arithmetic: exact sums at scale $10^{18}$ floored to $10^9$ (line 53); no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
