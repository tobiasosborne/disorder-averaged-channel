# s-coefficient

## Verdict

REVIEW2 table lines 3, 4, 5: ``Correct as written''. Line 3 (section 5.1 steps 1--4, lattice reduction in (13)): ``The unique shortest depleted-resolvent term controls the scaled integral, and right-to-left elimination gives the stated pivots and injection exponents.'' Line 4 (steps 5--7, (13)--(14)): ``Forced cancellation pairs control the noncompact ratio coordinates, and cyclic rotations give the central slice volume divided by $d$.'' Line 5 (step 8): ``The normalized strip cost is $O_d(\sqrt{\log\ell}\,\ell^{-1/3})$. The integrated norm bound covers cancellations.'' Argument in REVIEW2 section 1, lines 44--68.

## Repairs

None required by the referee. (The referee notes a typesetting slip ``qquad'' at line 59 of REVIEW2, with no mathematical effect.)

## Gaps

The iterated limit (14) and the per-step factor $\sqrt{8/\pi}\,h\log(1/h)$ (paragraph labelled C in the report) are a judgment, not refereed as a theorem; the referee says the rate $O_d(\ell^{-1/4})$ is at fixed $d$ (line 68). The numerical values $C_4=0.379607$ and $C_{11}=1.447370$ were not separately recomputed in REVIEW2; the referee computed the neighbour limit $\pi\int\rho^2=\sqrt\pi/2$ for $d=1$ (REVIEW2 line 40), which is $C_1$ of (13) but is not stated by the referee as a check of (13). The report's own lattice sampling checks were not rerun by the referee. The report author's estimate of an 85\% chance that the proof survives independent review is the author's, not the referee's.

## Checked

The referee recomputed, independently of the report's code, the axial distance-two observable on an open $7\times7$ patch from full eigenvectors (REVIEW2 lines 124--132): $0.6243(28)$, $0.61327(66)$, $0.60186(52)$ at $h=10^{-2},10^{-4},10^{-6}$ (12 scrambles of $2^{14}$ points, one standard error across scrambles), declining toward $1/\sqrt3=0.5773503$, with a visible finite-$h$ correction; no infinite-volume claim relies on it. Analytic checks: the quartic Fourier term $-27/(180d)=-3/(20d)$ and the combined $-13/(20d)$ (line 66); the cyclic-shift argument and the slice measure $2^df_d(0)$; the cutoff costs in step 8 (line 68).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
