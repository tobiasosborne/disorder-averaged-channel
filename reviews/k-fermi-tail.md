# k-fermi-tail

## Verdict

REVIEW8 table line 3 (row "One page and §2, twisted Fermi-sea bound (1) and benchmark"): "Correct as written". Reason given: "The particle and hole measures are separately dominated by the density of states, and the lattice trace and twist give the constant needed for the Gaussian average." Detailed review: REVIEW8 §1, lines 32 to 44. The one-page scope sentence: "Correct with a stated repair" (table line 9; line 48).

## Repairs

One repair (table line 9, line 48): the one-page sentence "at every deterministic cut and every disorder" must read as an expectation over Gaussian disorder at every positive strength (and the explicit single-element bound (4) is for d >= 4). Applied in `k-fermi-tail`: the statement says the expectation is over the Gaussian disorder at the given strength sigma > 0, and the remark `Repair.` records it. The d >= 4 part is applied in `k-fermi-element`.

## Gaps

The referee's sharpness remark (line 46): the clean half-filled square lattice has a Fermi-column tail of order 1/r, but that model has zero disorder, an unbounded half-filled density of states and lies outside J, sigma > 0; no sharpness is established at a fixed positive Gaussian strength. Only the upper bound is proved. The separation of the Fermi column from the atomic plateau and the absence of a new benchmark plateau interval from (1) are accepted as stated (line 48). Nothing else is left unproved by the referee.

## Checked

Lines 34 to 44: normalized trace on bounded covariant operators (cyclicity checked by translation), covariance of the twisted projection, extension to spectral first moments (tau(H^2) = 1 + 4h^2); positivity and domination of the particle and hole measures; one-site Schur averaging gives density at most M and zero spectral projection at a deterministic energy; first-moment bound N^2/(2M); sign of the hopping term and c_j <= 1/pi; Gaussian average. Closed-form evaluation at u = 1.6, r = 11: 0.05921620973... < 0.060 (line 44). No simulation (line 200).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
