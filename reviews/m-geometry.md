# m-geometry

## Verdict

REVIEW13 summary table, rows 1 and 2 (lines 5-6): "CORRECT AFTER REPAIR" for items 1 and 2; the repairs concern \S5 step 6 and \S6 step 1 and the short-window sea separation, not \S4. Verification of \S4: REVIEW13 \S1 paragraph "\S4 steps 1-3" (lines 24-28) and \S2 paragraph "\S4 steps 4-5" (lines 40-46). Key sentences: "Splitting at the unique maximum of an unconditioned walk gives $\sum a_ja_{n-j}=1$, hence the central binomial expression for $a_n$" (line 24); "The report's allowance $6|v|$ for twice the range is sufficient" (line 26); "Exactly one nonzero physical eigenvalue has modulus in $[s_*/2,2s_*]$" (line 42); "the unique companion minimises the signed ratio and has defect at most $2\ell^{-879}<\ell^{-850}$" (line 46). The node is used by accepted statements 1, 2 and 3 of REVIEW13 \S6 (lines 115-119).

## Repairs

None required for this node. The referee supplies details that the node records inside the steps: the bound $\beta=\|C_0-I\|\le30d\ell^{-480}$ and the factor intervals $[(1-\beta)^2,(1+\beta)^2]$ (line 42), the identity $(H-E-\lambda_*)C_0\phi=\lambda_*(C_0^{-t}-C_0)\phi$ (lines 43-45), and the decomposition of (5): $2\ell+|v|$ from the range, $1$ from the resistance error, $|v|+\log4$ from the factor $|r+1/r|$ and the gap tolerance (line 40).

## Gaps

- The hypothesis of part (e) (a congruence of the physical operator to the bare path plus sea block) is not verified in this node; it is verified for the marks of the chart in m-marks (REVIEW13 lines 36-38).
- The meaning of "mass within $10^{200}L/\ell$ relative to $I$" (part (c)) is the transcriber's reading, see the remark in the node.
- The referee does not recompute the constants $10^{177}$, $10^{85}$, $10^{66}$ beyond the counts displayed (line 24: $5\cdot20^{48}<10^{66}$; line 26: the coefficient of (4) "below $10^{177}$").

## Checked

- Referee (line 24): survival estimate up to depth $10\ell$ via the initial 24 steps (probability at least $20^{-24}$); product of two survival estimates and a free middle density gives the killed bound with constant $10^{85}$; the vertex count is at most $5\cdot20^{48}<10^{66}$.
- Referee (line 26): for (4), the killed arcs for vertices have endpoints within the barrier; for midpoints both arcs nonempty give $d\sum[(1+n_1)(1+n_2)]^{-3/2}\le80/\sqrt d$; with an empty arc at most $2d$ placements, $u_2$ integrated on an interval of length $8b$ with density $1/Z$.
- Referee (lines 40, 42): the singular-value argument and $s_*\le4h\ell^{40}\ll h^{1/4}/2$.
- Nothing was sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
