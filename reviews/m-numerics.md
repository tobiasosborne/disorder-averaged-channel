# m-numerics

## Verdict

REVIEW13 summary table (line 8), item 4: "CORRECT. The analytic diagnostics agree with their formulas. The finite-square observations retain their sampled status." Detail: REVIEW13 \S5 (lines 101-107): "At $\sigma/J=6$ the layer fraction is .5581106, $8\sqrt h=3.2659863$, the edge weight is .6062967 and the two independent opposite-layer probability is .0778719. At 2.309 these values are $1,\ 5.2647532,\ .5959549,\ .25$. The remaining two analytic rows also reproduce. ... The quoted dominant-pair ratios .67, .51, .24 and .075, quartile test floor $1/2401$, median-only fit results and matched-boundary change $61.3\pm5.0$ percent all match EXP1 and describe sampled finite squares."

## Repairs

None required.

## Gaps

- The sampled cells are findings of EXP1 on finite open squares; the referee confirms that they match EXP1 but does not rerun them. The dominant-pair statistic uses the half-plane Gram sum and is not identical to the single-landing marked defect $e_j$ (REVIEW13 line 105); "the separate effects in the sampled discrepancy remain unidentified".
- The report's table gives the two-layer probability only as lower bounds $.077$ and $.25$; the referee's more precise values are in the node.

## Checked

- Exactly reproduced by the referee's independent script: the analytic columns of the table at all four disorders (hard-layer fraction, walk ratio, $4Mh\ell$, edge weight; two-layer probability at 6 and 2.309); prefactor $1.085401881837401$, first half-crossing coefficient $1.41276227507677$, truncated lower factor $1.000579637174918$ (REVIEW13 line 103).
- Sampled (EXP1, not reproduced by the referee): dominant pair / plateau $.67,.51,.24,.075$ at the last precise distances $d=10,16,19,26$ on sides $33,43,53,81$ with $1024,512,240,40$ fields; quartile-width tests at the bootstrap floor $1/2401$; median-only fits at 6 over $d=4$-$10$; the matched-field change $61.3\pm5.0$ percent.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
