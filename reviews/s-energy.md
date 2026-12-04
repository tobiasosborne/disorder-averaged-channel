# s-energy

## Verdict

REVIEW2 table line 19 (section 7 steps 1--4, (17) and the numerical lower bound): ``Correct as written''. Reason: ``The tilted conditional moment gives $Q<1$, and the band mass and spatial allowance imply the asserted positive return.'' Argument in REVIEW2 section 6, lines 114--120.

## Repairs

None required by the referee. (The report's $Q$ is written $\Lambda_{\mathrm c}$ in the node; this is a renaming only.)

## Gaps

The central spectral band at the benchmark is not covered (report; open). The referee's argument that pure point type on $I$ needs no spectral-type hypothesis is recorded in the node remark.

## Checked

Recomputed by the referee (lines 116--120): $(1+|v|)^{3/4}\rho_{\sqrt2}/\rho_2=\sqrt2(1+|v|)^{3/4}e^{-v^2/8}<4$; the tilted tail prefactor below $19$; $1-20e^{-25/4}>.96$; $|v-z|\ge|E|-5$ on $|v|\le5$; $\Lambda_{\mathrm c}=0.6462533744$ at $h=1/2.309$; root variance exactly $4h^2$; $m=3.1186431\times10^{-33}\ge3.11834\times10^{-33}$ (Mills inequalities); spatial allowance at $l=177$: $8.98904\times10^{-34}<m/2$; $m^2/(4|B_l|)>1.8\times10^{-71}$ with $|B_l|=355^2$. Output: \texttt{review2\_scratch/scalar\_checks.out}.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
