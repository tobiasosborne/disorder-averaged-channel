# sp-rare

## Verdict

CORRECT. REVIEW45 verdict table, row 8 (line 16): "CORRECT | Finite-patch minimum Gaussian cost and tail bounds for the additional one-level event." Section 4 step 7 (lines 88 to 92). Accepted statement 8 (section 9, line 235): "For $J,\sigma>0$, connected finite $N$-site patch and $b>4J$, the event $\lambda_{\min}(H)\le-b$ has squared minimum potential norm $I_b$ in 4.7 and probability in $[\Phi_{\rm N}(-\sqrt{I_b}/\sigma),\Pr(\chi_N\ge\sqrt{I_b}/\sigma)]$. At fixed $N$ the log probability is $-I_b/(2\sigma^2)+O_N(\log(\sqrt{I_b}/\sigma))$ as $\sqrt{I_b}/\sigma\to\infty$. The minimizer's positive normalized ground ray solves the cubic after the rescaling in 4.7 and has inverse participation ratio at least $(1-4J/b)^2$. Earlier nodes used: none."

## Repairs

None required.

## Gaps

The level constraint is an additional physical hypothesis, not a statement about the escape. "Neither the $-8J$ root's global minimality nor a small probability for the minimum of a large patch at fixed $b,\sigma$ follows. This is a finite-dimensional optimal fluctuation for an imposed event." The citation of Yaida, Instanton Calculus of Lifshitz Tails (arXiv:1205.0005), in the report is "for context only" and is not used.

## Checked

Hand verification in section 4 step 7 (line 92): Rayleigh's principle as a union of half-spaces with offset $b+\langle u,H_0u\rangle\ge b-4J>0$; the squared distance by orthogonal projection; compactness; the lower tail bound by the half-space and the upper by the complement of the distance ball; the ground energy $-b$ of a minimum-norm potential by scaling; the positive ground ray by irreducibility; $V_x=-\alpha|u_x|^2$, $w=\sqrt\alpha\,u$ solving $(b-JA)w-w^3=0$; $I_b\le b^2$ and $\sum|u_x|^4\ge(1-4J/b)^2$; the two tail estimates for $a\ge1$. No computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (Cauchy–Schwarz bound Σ|u_x|⁴ ≥ 1/N, the half-space probability, positive ground eigenray, the printed cubic): CORRECT; no change.
