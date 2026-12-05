# sp-numerics

## Verdict

NUMERICS; reproduced to roundoff; not refereed as mathematics. REVIEW45 verdict table, rows 5 and 7 (lines 13 and 15): row 5 "CORRECT for the enclosure. NUMERICS for the finite-patch estimates"; row 7 "CORRECT for the identities and bounds. NUMERICS for the occupations | Include the sample count with each quotation of occupations or derived dimensions." Section 8 (lines 179 to 217), "Numerical replay and labeling": "The sampled standard errors are $s/\sqrt{96}$ or $s/\sqrt{32}$, with $s$ the corresponding sample standard deviation. They describe Monte Carlo dispersion on the specified patch." The referee requires (line 196): "Attach 'sampled, 96 paired draws' or 'sampled, 32 draws' to each corresponding table or standalone quotation. Keep the $0.02714\pm0.00182$ size shift beside the smallest-width $43^2$ sampled value. The localization example's floating-point profile summaries and the clean soft-mode counts should retain their deterministic floating-point labels". No theorem is accepted from these numbers.

## Repairs

The labelling requirements of section 8 (line 196) are applied in the node: the sample count on every table and quotation (96 paired draws; 32 draws), the size shift $0.02714\pm0.00182$ next to $0.161434\pm0.006812$, and the deterministic floating-point labels on the bare Gaussian, the infinite clean column and the Poisson-quantile table.

## Gaps

Everything that is a number from a sampled experiment: no certificate, no statement about the infinite lattice at $\eta/J=0.1$ or $0.01$, no uniformity in the patch size; the paired shift at the smallest width is "a finite-patch effect, so the quoted $43^2$ sample standard error alone cannot serve as infinite-lattice uncertainty" (line 192). The frame occupations optimize and evaluate on the same 32 draws and "provide sample estimates rather than dimension certificates for the exact state" (line 194); they do not measure the discarded Schmidt spectrum. The gap table, the derived ratios, the off-diagonal means and the derived frame dimension figures "do not all carry their counts where quoted" in the report (line 196); the node attaches them.

## Checked

Section 8 (lines 181 to 194): "Rerunning the programs reproduced the author escape and gap CSVs byte for byte. The gap script checks per draw that the three off-diagonal bins plus the sample plateau equal the direct spectral sum within $10^{-10}$. The frame program uses a separate 32-draw sample on $31^2$. Its aggregates reproduced to floating-point roundoff." The frame replay used two BLAS threads against one for the author, "producing roundoff-level differences." The referee's excerpt (96 paired samples, open patches, $\sigma/J=2.309$, $R=10$): sampled $31^2$ and $43^2$ values $0.0000163065\pm0.0000008958$ (both), $0.0193721\pm0.0009107$ and $0.0198265\pm0.0009329$, $0.134293\pm0.005620$ and $0.161434\pm0.006812$, plateau $0.205113\pm0.007864$ and $0.295317\pm0.011224$; paired changes $(-2.95\pm37.75)\cdot10^{-11}$, $0.0004544\pm0.0000543$, $0.02714\pm0.00182$, $0.09020\pm0.00488$; clean-to-sampled ratios $174.0,22.99,4.43$; gap bins at the smallest width $-0.10458,-0.02788,-0.001419$ with the shares $78\%$ and $21\%$; at $Jt=10$ on 32 draws the occupations $32.4861$, $18.8242$, $328.1451$, squeezed $5.22155$, $3.86740$, $17.62167$, dimensions $5222$, $3868$, $17622$. The commands of the replay are in section 8.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (parameter reading: σ/J = 2.309, midpoint t/2 in profile.py, centre 0.9217720862874706 t in frame.py; the deterministic Poisson-quantile table replayed with the survival probability on both sides of each count): CORRECT (parameter reading); no change. A floating-point replay of a parameter reading, with no sample and no new error certificate.
