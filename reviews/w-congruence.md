# w-congruence

## Verdict

REVIEW9 section 1 (lines 16-20) and section 2 (lines 24-39), Claim A (line 3): "Correct as written".

## Repairs

None required. The referee supplies explicit constants that the node records inside the steps: the envelope $-2\ell+\log2+(d+3)(\log8+\ell^{1/4})+d(\log80+.01\log\ell)\le-2\ell+10\ell^{.251}\le-\tfrac32\ell$ (line 29), $\|L_E-I\|\le(1+8h/\upsilon)\exp[(2d^2+2d)h^{3/2}]-1\le h^{1/2}$ (line 32), the Jacobian bound $4d^2h^{3/2}$ (line 35), the norm-factor log bound $3h^{1/2}$ (line 39).

## Gaps

The identities of the congruence are checked exactly on small patches only; the inequalities are proved by estimates, not checked by computation. The referee's explicit comparison for the exclusion estimate (line 20) is at $x=10000$ and extended by monotonicity of ratios of terms. The input estimates of REPORT2 (5)-(7), (10)-(11) and REVIEW7 section 1 are accepted from earlier reviews.

## Checked

Author's exact rational check on a $5\times3$ open patch at $h=1/16$, $E=0$ (congruence, all five triangular slopes, both endpoint rows, reconstructed marked nullvector). Referee's independent $7\times3$ exact rational check, with both axial ends in the interior, also of the observable ratio and the rank-one deletion identity (line 39; \texttt{review9\_scratch/check\_identities.py} and \texttt{.out}). Analytic re-derivations: $N\le10^4d^2$ from $64(d+1)+1\le96.5d$; the dynamic-error minimum power $L/4-d=7d+8$ (line 16); the walk bounds and the envelope of the energy cutoff, with $8h+\sqrt{8\pi}<10$ (line 18).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
