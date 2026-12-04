# w-brackets

## Verdict

REVIEW9 Claim C (line 5) and section 6 (lines 84-96): "Correct as written. The tilted walk estimate supplies the upper population bound, and rank-one integration followed by a positive-width path construction supplies a lattice lower bound at the stated exponential rate."

## Repairs

None required. The referee improves two constants without correcting: $b_+/a<1.09$ so $b_+/(h\ell)<2.87$ (line 86), and $b_-/(h\ell)>5\times10^{-5}$ in place of $10^{-5}$ (line 94).

## Gaps

The referee's remark (line 86): REPORT8 F3 explains the scalar moment loss, $e/2$ relative to the iterated-limit coefficient $4M$, but does not evaluate the fixed-disorder base. Existence of the rate, the sharp base and the power prefactor are not claimed. The inputs REPORT2 (6), (7), (15) and REPORT7 section 5.2 are accepted from earlier reviews.

## Checked

The rank-one deletion identity and the buffer separation on an interior segment were verified by exact rational computation (\texttt{review9\_scratch/check\_identities.py}, \texttt{.out}); this verifies an identity, not the inequality (5). Analytically re-derived: $a=e^{1-\ell}(1+2M\ell)<.04$; $c>.09$, $\epsilon<.30$, $\varsigma=e^{-2\ell+\sqrt\ell}+4e^{-\sqrt\ell}<.35$, $\mathcal A_h\ge2\rho(2)/(1.35)^2>1/20$; the rates $100\ell$ and $50(\ell/2-\log6)$ at $L=100(d+1)$; the time bound via REPORT2 (15) at $S=b_-^{-d}d^{17/2+\alpha}$ (lines 86-96).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
