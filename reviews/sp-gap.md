# sp-gap

## Verdict

CORRECT for the kernel, fixed-patch result and conditional implication. REVIEW45 verdict table, row 10 (line 18): "CORRECT for the kernel, fixed-patch result and conditional implication | The local Hölder estimate and any nonzero benchmark leading equivalent remain NOT PROVED." Section 7 steps 4 to 6 (lines 161 to 177); step 5 (line 167) is headed "Precisely conditional". Accepted statement 10 (section 9, line 239): "For arbitrary $J,\sigma>0$ and fixed finite $R$ on the Gaussian square lattice, the physical signed escape density satisfies $\|\psi\|_1\le m$ and the exact Lorentzian representation in 7.4, with outer tail bounded by $m\eta^2/\delta^2$. Under the explicit hypothesis $|\psi(g)-c|\le H|g|^{1/2}$ a.e. on $0<|g|\le\delta$, the error after $\pi c\eta$ is at most $\sqrt2\pi H\eta^{3/2}+(m/\delta^2+2|c|/\delta)\eta^2$. On a fixed finite $N$-site open patch the expected absolute difference from the sample plateau is $o(\eta)$ at fixed disorder and bounded by $\eta(N-1)m^{3/4}M/(2\sigma)$. Earlier nodes used: p-gap-measure (c) for the measure and variation, p-moments (a) for the escape-measure notation, and f-cut (b) for the finite open patch. The Hölder hypothesis at the benchmark has no accepted proof."

## Repairs

None required. The node states (b) as an implication ("If ... then ..."), keeps the Hölder hypothesis and a nonzero leading equivalent at the benchmark as NOT PROVED, and names the Hölder constant $C_{\rm H}$ (the report's $H$, a reserved symbol for the Hamiltonian).

## Gaps

Not proved (the referee): the local Hölder estimate for the signed density $\psi$ and any nonzero benchmark leading equivalent. "The p-gap-measure (b) and cu-gap (b) interval bounds exclude the neighbourhood $|g|<1/n$, with constants deteriorating as its radius decreases. Their absolute continuity results do not prove the local Hölder estimate on the signed density. The p-rate theorem gives an effective instantaneous estimate for $\sigma/J\ge11.85$, which can be integrated against the Abel clock but does not apply at $2.309$ or yield the specified leading coefficient. The p-moments (b) conditional Fourier result uses a different, global hypothesis [...] Formula (15) is a new elementary conditional Abel implication. The benchmark density hypothesis is open." The finite-patch estimate grows with $N$, and "Neither bound transfers here to the infinite lattice at fixed benchmark disorder"; the higher fixed-box power from f-gap has nonuniform, nonexplicit constants.

## Checked

Hand verification in section 7 steps 4 to 6 (lines 161 to 175): the variation bound $\|\psi\|_1\le m$ by domination of the signed measure by the mean of two return measures, the evenness by interchange of the two spectral variables, Fubini with the finite variation and the normalized clock, the beta integral $\int|u|^{1/2}/(1+u^2)du=\sqrt2\pi$ (parameters $3/4$, $1/4$), the cut count $(N-1)m^{3/4}M/\sigma$ from f-cut (b), Eq. (2), the bound $\eta^2/(\eta^2+g^2)\le\eta/(2|g|)$ and dominated convergence for $o(\eta)$. The sampled gap bins of the report's section 4.3 are not part of this node (sp-numerics).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (split of step 3, local change of variables with ∫|u|^{1/2}/(1+u²) du = √2 π, step 4.2 cuts, the factor two): CORRECT; no change.
