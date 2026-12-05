# sp-expansion

## Verdict

CORRECT. REVIEW45 verdict table, row 6 (line 14): "CORRECT | Remainder $12\sqrt m(\sigma/\eta)^4$. For $R=10$ the bound is $<0.01$ exactly when $\eta>\sigma\,25200^{1/4}$." Section 6 (lines 111 to 139), steps 1 to 4. Accepted statement 6 (section 9, line 231): "On a finite patch or the lattice and for $J,\sigma,\eta>0$, the retention for $m$ observed sites is $\eta\langle P,R_0\rho_o\rangle-\eta\sigma^2\sum_x\langle P,R_0L_xR_0L_xR_0\rho_o\rangle+\mathcal R$, with absolute order-two term at most $2\sqrt m(\sigma/\eta)^2$ and $|\mathcal R|\le12\sqrt m(\sigma/\eta)^4$. The double-insertion sum is absolutely convergent as a bilinear form. At $R=10$, this remainder bound is $<0.01$ for $\eta>\sigma\,25200^{1/4}$. Earlier nodes used: none."

## Repairs

None required. The node adds the sentences, from the referee's step 4, that the bound is a large-rate estimate, that none of the three benchmark widths satisfies $\sigma/\eta<1$ (the report's sentence) and that it gives a finite order "without asserting an all-orders power series".

## Gaps

Not proved and not claimed: any convergence of an all-orders series; any asymptotic ordering of the terms at fixed benchmark disorder (the report's section 3 E step 4: neither $\sqrt\pi h^2\simeq0.3325$, nor the inverse localization volume, nor the IPR of a selected stationary ray supplies it). The report's sentences on the large-$\sigma t$ cone boundary moment and the large-$\ell$ pivot fluctuations are comments, not statements.

## Checked

Closed-form arithmetic of the threshold (section 6 step 4, line 123): "For $R=10$ on the lattice, $m=441$ and the displayed error bound is $252(\sigma/\eta)^4$. It is below $0.01$ iff $\eta/\sigma>25200^{1/4}=12.599407869\ldots$ At the benchmark this is $\eta/J>29.09203277\ldots$ (the threshold lies strictly between $29.092$ and $29.093$). It far exceeds the three benchmark rates. The squared ratios $(\sigma/\eta)^2$ at the benchmark are exactly $5.331481,533.1481,53314.81$." The two-site bond formula of the report's section 4.5 ("follows from the two-level splitting $\sqrt{4J^2+\Delta^2}$, the exact clock factor and the elementary reciprocal expansion at $K=\eta^2+4J^2$", with the residual bound using $\mathbb E\Delta^4=12\sigma^4$) is a labelled check of the sign and the width in the expansion, not evidence about the lattice. No script was run.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (matrix units, bond check of REPORT45 §4.5, the threshold 12√441/0.01 = 25200): CORRECT; no change.
