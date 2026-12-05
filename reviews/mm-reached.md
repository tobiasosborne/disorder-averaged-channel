# mm-reached

## Verdict

Verdict table row 4 (REVIEW46 line 10): "4 | CORRECT AFTER REPAIR | The reached-state bound and its analytic plaquette check stand. The resolvent tail in the basis comparison is an upper bound. The quadrature spectra remain NUMERICS." Section 3 (lines 80 to 98): item 1 (line 82, "Section 4, step 7": the bound (10) with the factor min{t, J^j t^{j+1}/(j+1)!}, simultaneous projections, optimal modes), item 2 (line 89, "Step 8": midpoint, squeezed and Abel bounds; the "Repair to the Abel basis comparison" at lines 91 to 96), item 3 (line 98, "Section 8, check 4": the four-site check and the floating-point ranks). Accepted statement 4 (line 192): "For a site launch on the square lattice or its induced patches, the constant Gaussian mode and simultaneous projections obey (10) with the explicit distance factor in 3.1. The midpoint, squeezed-mode and Abel cutoff bounds hold with the hypotheses and corrected tail in 3.2. Record the four-site rational bound only as a check of (10). The rank data from Gauss-Hermite quadrature retain status NUMERICS. Earlier node for the factorial estimate: ft-positivity (a), rederived. Gaussian dilation, midpoint discretization and squeezed frames have precedents in x-ch-dilation, ft-costs, REPORT43 and REPORT45. The pair derivative and its site-resolved loss estimate are the relevant result here."

## Repairs

One repair (REVIEW46 lines 91 to 96, "Repair to the Abel basis comparison"): the report says that for a resolvent vector normalised by b the omitted norm is e^{-bT}; the referee derives ib int_T^infty e^{(iE-b)t} U_v(t) e_o dt = e^{(iE-b)T} U_v(T) b G_v(z) e_o, so "the omitted norm is **exactly** e^{-bT} ||b G_v(z) e_o|| <= e^{-bT}"; equality with e^{-bT} requires the source spectral measure to be concentrated at energy E. Applied in the node: statement part (f), display (2), proof step <1>9 and the remark "Repair". The other verified parts need no repair.

## Gaps

(i) The sharp interior Schmidt spectrum of the reached pair state is undetermined; the statement is a one-mode (rank-one) projection error per site and a sum for simultaneous projections (recorded in mm-open (b)). (ii) "An accuracy statement for time evolution with repeated projection requires the discarded norms at each update" (line 87). (iii) The midpoint, squeezed-mode and Abel statements concern the reached state or states satisfying the stated derivative and norm hypotheses (line 89). (iv) The ranks of the floating-point quadrature table are NUMERICS; the ranks at Jt = 3 and 7 drift under refinement of the quadrature; no plaquette rank is used to infer a lattice scaling law (line 98). (v) The four-site bound does not assert that the exact vector has Schmidt rank one.

## Checked

Line 98: on the open four-site plaquette the two successive distance-layer coupling norms are both sqrt(2) J, two Duhamel integrations with the factor 1/2! give |U_v(l)_{xo}| <= J^2 l^2, and the loss of the constant mode is at most 2 sigma^2 J^4 t^6/9 = 5331481/18432000000 < 29/100000 < 10^{-3} at sigma/J = 2309/1000, Jt = 1/4 (an exact rational comparison; the referee's independent.py asserts loss < 29/100000, with output "Plaquette loss <= 5331481/18432000000"). Rank zero loses one, so the tolerance rank here is one. The launch rank three, the singular losses and the longer-time ranks are floating-point quadrature results; the 8-, 12- and 16-point reruns reproduce them, including the drift. Line 87: the half-plane induction is the argument of accepted ft-positivity, proof of (a); read, not recomputed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6c (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6c.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below. MM6, rows 3 to 6: CORRECT. Nothing changed.
