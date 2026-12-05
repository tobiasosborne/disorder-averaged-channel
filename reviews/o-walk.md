# o-walk

## Verdict

REVIEW24 verdict table, row 2 (line 8): "**CORRECT**. All finite orders of the normalized walk diffusivity, with a matching-order bound on the inverse annealed walk symbol up to the hydrodynamic pole." Detailed audit: §2 (lines 39 to 58): "⟨1⟩1" (line 41), "⟨1⟩2" (line 43), "⟨1⟩3" (line 45), "⟨1⟩4, ⟨2⟩1–2" (line 47), "⟨1⟩5" (line 49), "⟨1⟩6" (line 51), "⟨1⟩7" (line 58). Accepted statement 2 (lines 107 to 117). The referee consulted the Andres–Deuschel–Slowik full text (§1, Assumption 1.1, Theorem 1.3, Remark 1.4).

## Repairs

None required in the mathematics. Two points where the node follows the referee's wording rather than the report's summary: the bound is stated for every $q\ge0$ with the explicit constant $C_m=2\,8^m\sqrt{(2m+1)!}$ and the first slot adjoint recursion for $\operatorname{Re}z>0$ (REVIEW24 line 117); the relative bound $\delta=(1+2q)C_mq^{m+1}$ is asserted on the positive real axis only (REVIEW24 line 47). The inverse fourth moment is $1+8q+72q^2+480q^3+1680q^4$ (REVIEW24 line 41).

## Gaps

- The theorem concerns the bond walk with the prescribed two-hop rates; the microscopic elimination contains higher-hop and frequency terms ("remain relevant to the microscopic problem", REVIEW24 line 89). The all-order microscopic diffusivity is not identified (REPORT24 §8, §9 item 2).
- The expansion is asymptotic: "No summation in $m$ or exchange of an infinite expansion with the hydrodynamic limit occurs" (REVIEW24 line 49).
- The invariance principle is the cited theorem of Andres–Deuschel–Slowik, not proved here; the referee verified its hypotheses against the full text.

## Checked

- REVIEW24 line 51 (⟨1⟩6): Gaussian squared-gap covariance $2(\operatorname{Cov}(g_0,g_x))^2$, giving $8+4\cos\theta_1$; projection norm $6-2\int\lambda_1^2/(\lambda_1+\lambda_2)$; integrating the second angle gives $1/\sqrt{\lambda_1(\lambda_1+4)}$; the remaining average is $\frac8\pi\int_0^1\frac{1-u^2}{\sqrt{2-u^2}}du=\frac4\pi$, an antiderivative being $u\sqrt{2-u^2}/2$. Hence $6-8/\pi$ and the coefficient $6+8/\pi$.
- REVIEW24 §5 (lines 86 to 87): the author's script returned the inverse entry $1/16$, the Gaussian moments $2,12$ and the rational margin; the referee's script gave deterministic quadrature $\mathcal I(0)=3.45352091052967462769786$ certified by the closed form, and on the open square at $z=1/3$, by product quadrature exact through degree four in each Gaussian site variable, inverse-form coefficients $-20$ and $6120/91$ on $\varphi=(1,2,-1,0)$, agreeing with the centred energy calculation. Formula checks, no disorder sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
