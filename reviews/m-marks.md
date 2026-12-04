# m-marks

## Verdict

REVIEW13 summary table (line 5), item 1: "CORRECT AFTER REPAIR. ... The finite time comparison needs to include the large-product exceptional chart rows in its absolute error." Verification: REVIEW13 \S2 (lines 30-57), paragraphs "\S5 steps 1-2" (lines 32-34), "\S5 steps 3-4" (lines 36-38), "\S4 steps 4-5" (lines 40-46), "\S5 step 5" (line 48), "Repair to \S5 step 6 and \S6 step 1" (lines 50-55), and the paragraph on the row replacement (line 57). Accepted statements 1 and 3 (REVIEW13 \S6, lines 115 and 119).

## Repairs

One required repair, applied in the statement (part (f)), in step $\langle1\rangle6$ ($\langle2\rangle2$, $\langle2\rangle5$, $\langle2\rangle7$) and recorded in the remark `Repair.`: REVIEW13 lines 50-55: "Put $A=2\cdot10^{210}L^{34}/\ell$ and $B=\sqrt{4(d+1)10^{220}/(\ell L^{10})}+\sqrt{10N\ell^{-100}}$. The absolute sum over exceptional rows after division by patch plateau $P$ is bounded by $A+B\sqrt X$. The sentence after (165) drops $A$." The repaired chain is $X\le3+A+B\sqrt X$, $X\le5$ at $L\ge10^{310}$, and the mean defect $\ell^{-850}+\nu({\rm bad})+2A+2B\sqrt5\le10^{240}/L^4$ "using $\nu({\rm bad})\le2\cdot10^{210}L^2/\ell$, $d+1\le\ell$ and $N\le10^5(d+1)^2$. This restores the claimed bound." The referee also states that the field-wise chart rank is at most $2(d+1)$ because each good-sea eigenvector has segment squared norm at least $1/(1+64h^{3/2})$ (line 50); the node records both versions of the rank argument.

## Gaps

- The report does not define "chart" and "good geometry" in one place; the node's definition of "in the chart" is the transcriber's reading (remark in the node).
- The referee verifies the new estimates with the thresholds $L\ge10^{10}$ (for the plateau (1)) and $L\ge10^{310}$ (for (2) of the report and the mean defect); the node's grouping of parts (a)-(d) at $L\ge10^{10}$ and (e), (f) at $L\ge10^{310}$ is the transcriber's, chosen so that no statement is stronger than the referee's.
- The referee does not recompute the constant $10^{220}$ of (6) beyond the orders of the costs (line 48: $\varepsilon b_0L/\ell$, $(1+b_0)e^{-b_0}L/\ell$, block costs carrying $A_1$).
- Beyond $d=\ell/100$ the estimates are not claimed (m-open).

## Checked

- Referee: the high-energy ratio estimate $c_E$ (line 32); the bound $4ec_E<.01\ell$ on $100\le|E|\le\ell^3$; the length-$m$ path cost $(eh)^m(2\ell)^{m-1}$ and the sea loss $10^6(d+1)^2h^{1/4}$ (line 34).
- Referee: AM-GM prefix bound $[256\cdot40\cdot150]^d<e^{15d}$, hence $\delta_i\le h^{1.35}$ (named $e_i$ in the report); the sea elimination costs $8h^{3/4}$; accumulated shear and diagonal norms at most $\exp[(2d^2+2d)h^{1.35}]$; the three logged distortion terms sum to less than $h^{1/3}/2$ (line 36).
- Referee: the envelope $100(1+R\ell)^28^Rh^{R/4-d}$ at $R=100(d+1)$ covers both patch comparisons for $JT\le h^{-d}$, and $h^{d+1}/(DI)\le1000(d+1)^2h/\ell^{d-1}$ (line 38).
- Referee's independent script: the triangular slopes and endpoint rows with symbolic segment potentials on a deterministic rational open patch (REVIEW13 \S5, line 103): identities only.
- Nothing was sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
