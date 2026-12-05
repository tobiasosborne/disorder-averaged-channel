# EXP2 · SAMPLED escape times at fixed Gaussian disorder

## Summary

1. **NUMERICS · SAMPLED.** I used 16,720 primary Gaussian fields across five disorders and 4,736 additional fields for independent sampling comparisons. The paired controls add 2,196 second-patch evaluations. The table gives the last distances in initial sequences that pass the precision or volume criteria below.
2. **NUMERICS · SAMPLED.** The median on the side-81 benchmark rejects all four tested two-parameter laws on $d=4$–26. The logarithm survives through $d=10$ for $Q$ and $d=13$ for $P$ when the fit is restricted by the paired volume test. At 4 the logarithm is the sole surviving half-plane law on the sampling-precision window of side 43. The paired volume test there covers $d=1$–3.
3. **NUMERICS · SAMPLED.** At 6 and 12 all four median laws survive on the primary half-plane fit windows. At 24, the usable distances $d=4,5,7$ favor the linear law in the bootstrap ranking, and all four survive the goodness-of-fit check. The gap at $d=6$ persists after targeted sampling.
4. **NUMERICS · SAMPLED.** The strict $\ell\sqrt d$ bridge normalization and the bridge ratios after median rescaling fail in all five cells on their reported fit distances. A distance-specific affine log-time fit has substantially less power and remains compatible at 4, 6, 12 and 24 at the 1% level.
5. **NUMERICS · SAMPLED.** The path-and-endpoint estimator agrees with ordinary sampling where both have adequate precision. At $\sigma/J=24$, it resolves the half-plane plateau at $d=7$ to $1.08\times10^{-6}$ with an effective contribution count of 72 and a 12% relative SE. The outer $d=10$ point has only four effective contributions and a material size and time-resolution dependence.

| $\sigma/J$ | Primary / paired side | Primary fields | Stored $d_{\max}$ | Precision through $d$, Q / P | Volume agreement through $d$, Q / P |
| --- | --- | --- | --- | --- | --- |
| 2.309 | 81 / 65 | 16 | 26 | 26 / 26 | 10 / 13 |
| 4 | 43 / 53 | 128 | 17 | 14 / 13 | 3 / 4 |
| 6 | 33 / 41 | 384 | 12 | 9 / 9 | 6 / 7 |
| 12 | 23 / 29 | 7,232 | 11 | 7 / 7 | 8 / 8 |
| 24 | 21 / 27 | 8,960 | 10 | 5 / 5 | 8 / 8 |

At 24, $d=7$ also individually meets the sampling-precision criterion for both observables. The initial precision sequence ends at five because $d=6$ fails the concentration tests.

**Sharpest finite-patch test.** At $\sigma/J=2.309$, $d=6$, the sampled half-plane relative width $(y_{.9}-y_{.1})/y_{.5}$ on side 81 is **1.121 [1.083, 1.163]**. The bridge value is 0.5657 under any multiplicative scale. At $d=10$ the same width falls to **0.824 [0.785, 0.862]**. Both distances pass the stated side-65/81 plateau and median equivalence test. Within the 12 matched fields at $d=6$, the relative width is 1.115 on side 81 and 1.069 on side 65, with paired change $-0.046$ and interval $[-0.094,0.003]$. At $d=10$ the corresponding widths are 0.840 and 0.771, with paired change $-0.069$ and interval $[-0.125,-0.010]$. Both patch sizes give a wider log-time profile than the multiplicative bridge reference at these two distances. An asymptotic fixed-disorder time law remains open.

## Notation

The units and observables follow the dictionary. I use $J$ as the numerical energy unit, so $E_i$ in the code means $E_i/J$, and the plotted time is $JT$. A patch is an open square of odd side $L$ with the particle launched at its center. $Q_d$ is the probability to reach $x_1\ge d$ and $P_{d-1}$ the probability to reach $\lVert x\rVert_\infty\ge d$. The time averages are ordinary windows from zero. The Gaussian field is independent across sites under the target law.

| Local notation | Meaning |
|---|---|
| $W_x=\sigma v_x/J$ | Onsite potential in hopping units. |
| $y_f=\log(JT_f)$ | First upward crossing of level $f$ for the ensemble fraction, resolved on the sampled time grid. |
| $(r,k)$ | Landing orbit under the eight symmetries of a square, with $r\ge k\ge0$. |
| $q_{\rm rect},q_{\rm end}$ | Sampling densities for the landing rectangle and the endpoint, conditional on the variables already drawn. |

The comparison is with the bridge reference in [`w-window`](../../nodes/w-window.tex) and [`g-joint`](../../nodes/g-joint.tex). The fixed-disorder question in [`g-open`](../../nodes/g-open.tex) concerns mark-weighted spectral rows in growing volume. The conjectures in [`b-conjectures`](../../nodes/b-conjectures.tex) address a larger joint window and very small fixed hopping. The sampled cells here have $h=1/(\sigma/J)$ and $\ell$ between 0.837 and 3.178. The disorder condition of `w-window` is $h\le\exp[-\exp(10000)]$. The reference is a shape and normalization to compare against at finite distance.

## Design and derivation of the estimators

**⟨1⟩1. Compute ordinary windows from the signed spectrum.** For a landing $x$, let $b_i(x)=u_i(o)u_i(x)$ for the real eigenvectors of the full open square in hopping units. The finite-patch site plateau is $\sum_i b_i(x)^2$. Expanding the amplitude square pairs complex conjugate terms. Integrating their cosines yields

$$
\bar p_T(x;v)=\sum_i b_i(x)^2+2\sum_{i<j}b_i(x)b_j(x)\,\mathrm{sinc}((E_j-E_i)JT).
$$

The first term is also the infinite-window limit for the computed simple spectrum. Region weights are sums of the signed products over the landing sites. Ordinary draws use the arithmetic mean across fields. I average all four orientations of the half-plane within each field, so its coefficient is $(\mathbf 1_{|x_1|\ge d}+\mathbf 1_{|x_2|\ge d})/4$. The square uses the indicator for the union. Symmetry of the Gaussian law and centered square makes the rotated average target $Q_d$. Each field is the sampling unit. The independent random input to the whole procedure comes from a stated seed and a common square, whose central crop supplies the patch. The paired comparisons use the same seed and share every unmodified central site.

**⟨1⟩2. Sample the strong-disorder landing orbits over the entire patch.** I stratify by $r=1,\ldots,D_{\rm split}$, with one additional stratum for all $r>D_{\rm split}$ up to the largest paired radius. The split is 9 at $\sigma/J=12$ and 8 at 24. The outer-stratum samples also estimate the escape at distances between the split and the primary patch radius, so the distance tables extend beyond the split. In that last stratum I draw $r$ with mass proportional to $e^{-0.85r}$. In each stratum I draw $k\in\{0,\ldots,r\}$ with mass proportional to $e^{-0.85k}$. I evaluate the site $(r,k)$ and use zero if it lies outside a particular patch. To reconstruct the half-plane, the multiplicity is $\mathbf1_{r\ge d}$ for $k=0$, $2\mathbf1_{r\ge d}$ for $k=r$, and $2(\mathbf1_{r\ge d}+\mathbf1_{k\ge d})$ for other orbits. For the square the multiplicities are respectively $4,4,8$, all multiplied by $\mathbf1_{r\ge d}$. These counts follow by enumerating the signed coordinate swaps with first coordinate at least $d$ or sup norm at least $d$. Every orbit in either patch has positive sampling mass, including the corners and the outermost shell. This design handles the transversely displaced landings without replacing either escape observable by the probability of reaching the axis.

**⟨1⟩3. Draw interior potentials with a geodesic tilt.** Conditional on the chosen landing, draw the steps of an axial geodesic in a uniformly random order and retain the original Gaussian launch potential $W_o$. The path tilt mixes three product densities for the strictly interior sites. With mass $0.18$ use the independent target Gaussians $p=\rho_{\sigma/J}$. With masses $0.41$ and $0.41$ each site has density $0.25p+0.75\,c_{W_o,s}$ with Cauchy center $W_o$ and scale $s=2$ or $6$ in hopping units. Integrate out the shared mixture index and the geodesic in the likelihood denominator. For each mixture component, assign each interior site the ratio $[0.25p(W_z)+0.75c_{W_o,s}(W_z)]/p(W_z)$. Starting with unit weight at $o$, update a site by multiplying this ratio by the sum of incoming weights from its two monotone predecessors. Use unit ratio at the landing. Divide the accumulated landing weight by $\binom{r+k}{k}$ to average the product over all monotone paths. This gives the mixture density relative to the product Gaussian on the whole landing rectangle. The endpoint proposal depends on the realized field and landing, so this averaging leaves its density as drawn. The other sites still come from the target law, except for the landing. The endpoint-only comparison uses the unmodified Gaussian interiors. The path and orbit probabilities are known from the design, and the same random path and base draws are used in each pair of patch sizes.

**⟨1⟩4. Tune the landing potential conditional on its cavity.** Delete the landing site and diagonalize the remaining matrix. Write $e_j$ for its eigenvalues, $a_j$ for the eigenvector component at launch, and $b_j^{\rm cav}$ for the coupling to the deleted site. Eliminating the cavity in the eigenvalue equation at a trial energy $z$ gives the scalar equation $W_x-z-\sum_j (b_j^{\rm cav})^2/(e_j-z)=0$. Omitting the pole at $e_j$ and evaluating the regular part there gives a center $e_j+\sum_{i\ne j}(b_i^{\rm cav})^2/(e_i-e_j)$. Use the eight largest scores $a_j^2|b_j^{\rm cav}|$ for the centers and normalize their scores to choose one. The conditional proposal has an 8% Gaussian component, plus a Cauchy mixture with three scale factors $1.2,8,48$ times $\max(|b_j^{\rm cav}|,2\cdot10^{-13})$ with component masses $0.65,0.25,0.10$. The actual landing potential is sampled from this mixture. Recompute the full Hamiltonian and diagonalize it. The cavity parameters propose samples only. They place no restriction on the spectral weights that enter the result.

**⟨1⟩5. Reweight the field and the orbit before taking ratios.** For each orbit and randomized path, multiply the selected site observable by

$$
\frac{\prod_{z\in\mathcal R^\circ}p(W_z)}{q_{\rm rect}(W_{\mathcal R^\circ}\mid W_o,r,k)}\,
\frac{p(W_x)}{q_{\rm end}(W_x\mid W_{\ne x})}\,
\frac{\text{orbit multiplicity}}{\Pr(r,k\mid\text{stratum})}.
$$

Here $\mathcal R^\circ$ is the landing rectangle with launch and landing removed. Integrating the proposal density against the first two factors reinstates the independent Gaussian law. The third factor removes the discrete sampling probability. Summing the stratum means then reconstructs the region's plateau or finite window. Marginalization averages the conditional importance weight given the drawn field. Earlier archives retain the conditional weights, and seed replay converts them to the marginal weights without recomputing the site spectra. Under reflection or coordinate exchange the target expectation agrees with the representative used. The plateau and the time curve use the same fields and weights. $\bar Q_d(T)/Q_d(\infty)$ and its square counterpart are estimated by ratios of these region means. At a paired size the resonance center can change with the cavity, so the endpoint potential is coupled by the same mixture uniforms, Gaussian draw and Cauchy draw. Its density is evaluated at that size's cavity. Both marginal estimators therefore target their respective finite patches. Neither the Gaussian draws nor the importance sampler condition on a near-degeneracy detected in the final Hamiltonian.

**⟨1⟩6. Fit and check the same grid at each distance.** Use the unbinned signed pair kernel at the logarithmic grid, with 0.10 spacing in $\log(JT)$ from $-6$ to $15$, then 0.25 to $29$ for tilted runs. Ordinary runs use the same 0.10 spacing from $-2$ to $10$ and thinner sampling in the early and late tails, keeping the final $29$ node. The early extension resolves some first crossings below $JT=1$. Evaluate one extra time per field at $JT=\min(1/g_{\min},T_{\rm phase})$, where $g_{\min}$ is the minimum adjacent gap in hopping units and $T_{\rm phase}=0.02/[8\epsilon\max(1,\max_i|E_i|)]$ is a floating-point phase diagnostic for machine epsilon $\epsilon$. At late times the absolute envelope from all pairs obeys $|\bar p_T-\Pi|\le 2\sum_{i<j}|b_i b_j|/(g_{ij}JT)$. For ordinary regions we sum the envelopes of the shells covering the region. For the site calculation I skip marks only when their possible cross-term contribution is at most $4\times10^{-15}$ of the site diagonal. I add their exact diagonal and include the omitted cross-term bound divided by $g_{\min}JT$ in the late envelope. This cutoff is at the roundoff scale. Early diagnostic blocks summed every pair.

For each distance and both observables, I record the plateau, all five $y_f$, the last grid time below the phase cap, the relative late envelope there, the sensitivity to doubling the grid step, repeated upward grid crossings, the bootstrap fraction with resolved crossings, the effective contribution count and largest contribution share. The first crossing is estimated by linear interpolation of the first upward bracket in $\log(JT)$. The grid can miss within-cell oscillations. This crossing estimator is distinct from a monotone fit. The phase cap is a numerical diagnostic for the computed eigenpairs, and the envelope controls the exact sinc tail of those pairs even between grid nodes. Neither corrects statistical errors from resonances missing from the ensemble.

## Statistical comparisons

Use independent bootstrap resampling within each orbit stratum, or across fields for ordinary Monte Carlo. Use the same multinomial counts for all distances, all times and both observables, and for both sides of any paired control. Confidence intervals are 95% pointwise bootstrap percentile intervals. The precision window is the initial sequence of distances with relative plateau SE at most 15%, effective contribution count at least 50, largest observed contribution at most 10%, at least 99% finite bootstrap crossings at every threshold, and relative tail envelope at most 1% at the final usable time. The effective count is $(\sum_i c_i)^2/\sum_i c_i^2$ with $c_i$ each field's nonnegative plateau contribution after normalization by its stratum size. It is a concentration diagnostic. For short ordinary ensembles I require at least 12 fields, reduce the effective-count floor to $\min(50,0.75N)$, and set the largest-contribution cutoff to $\max(0.10,2/N)$ for $N$ fields. The volume equivalence criterion is that the **paired** 95% intervals lie inside $\pm10\%$ for the plateau change and $\pm0.35$ for the half-time log change. The CSV includes all five paired crossing differences so the reader can impose a stricter tolerance for a specific fraction.

For each fraction I fit $y_f=a_f+b_f s(d)$ with $s(d)\in\{\log d,d^{1/3},\sqrt d,d\}$ over the precision window starting at $d=4$. Fit sensitivities start at $7$, remove the last distance, and vary the covariance shrinkage for the median from its main value of 10% toward 2.5% and 25%. Fits use generalized least squares with the corresponding joint bootstrap covariance. The fixed-form goodness-of-fit probability compares the observed residual norm to the residual under recentered bootstrap fluctuations refit to the candidate. A bootstrap winning share records how often the candidate has the least residual across draws. It is a measure of model ranking stability conditional on the sampled patch and fit window. Within one fit of four candidates I use 0.0125 as the reference threshold. These fits include an intercept, so their exponent labels describe finite-distance curvature. A candidate can win the ranking while failing its goodness-of-fit test. For median fits with at least five distances I also profile a free exponent over $[-1.5,1.5]$ in steps of 0.01 using $(d^\chi-1)/\chi$ and its continuous logarithmic value at zero. Its interval describes curvature over the stated range. The JSON also includes explicitly exploratory fits through the initial run of distances starting at four that satisfy weaker concentration cutoffs of 35% relative SE, 12 effective contributions and a 25% maximum contribution. The finite-time controls are retained. For strong cells with a precision gap I also report fits to the individually eligible distances and a diagnostic fit across $d=4$–8 that exposes sensitivity to high-weight fields.

The strict bridge comparison uses $y_f/(\ell\sqrt d)$ at all five fractions. A second comparison uses $y_f/y_{.5}$, which removes a multiplicative scale and yields the bridge ratios $(0.7580,0.8622,1,1.1610,1.3238)$. I test for distance-independent median-normalized profiles and for constant signed widths $(y_f-y_{.5})/s(d)$ across distances, for each candidate power and for $s(d)=1$. Constant widths allow the curve to translate in log time without changing its local shape. I also test the three interior crossing locations after mapping the 10% and 90% crossings to 0 and 1, which removes a distance-specific affine change of log time. The bridge comparisons use the same bootstrap correlations as the distance fits. These are finite-grid profile checks at the five requested levels.

## SAMPLED results

### Plateaux and crossings

The table shows the last distance in the initial sampling-precision sequence for each observable. Brackets give pointwise 95% bootstrap intervals. The time entries are natural logarithms of $JT_f$. The full distance table includes every plateau and crossing interval, patch margin, paired change, spectral concentration, late-time envelope and grid diagnostic. The lowest stored plateau is $Q_{10}(\infty)=3.77\times10^{-9}$ at 24, with a 50% relative SE. [All 152 distance and observable rows](exp2/distances.csv)

| $\sigma/J$ | Observable | $d$ | Plateau | $y_{.1}$ | $y_{.25}$ | $y_{.5}$ | $y_{.75}$ | $y_{.9}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.309 | Q | 26 | 0.0389 [0.0312, 0.0461] | 5.38 [5.31, 5.45] | 6.09 [6.02, 6.16] | 6.94 [6.86, 7.04] | 7.89 [7.73, 8.08] | 8.82 [8.62, 9.01] |
| 2.309 | P | 26 | 0.138 [0.112, 0.163] | 5.32 [5.25, 5.39] | 6.03 [5.96, 6.11] | 6.87 [6.78, 6.98] | 7.83 [7.68, 8.02] | 8.77 [8.56, 8.96] |
| 4 | Q | 14 | 0.00444 [0.00352, 0.00542] | 4.47 [4.27, 4.69] | 5.31 [5.09, 5.50] | 6.21 [6.04, 6.36] | 7.00 [6.74, 7.35] | 8.12 [7.65, 8.71] |
| 4 | P | 13 | 0.0213 [0.017, 0.0257] | 4.32 [4.16, 4.51] | 5.16 [4.93, 5.34] | 6.12 [5.94, 6.26] | 6.89 [6.67, 7.22] | 7.98 [7.57, 8.31] |
| 6 | Q | 9 | 0.00163 [0.00129, 0.00203] | 3.59 [3.37, 3.80] | 4.57 [4.32, 4.81] | 5.64 [5.33, 6.05] | 6.93 [6.41, 7.51] | 8.23 [7.33, 8.89] |
| 6 | P | 9 | 0.00634 [0.00498, 0.00792] | 3.57 [3.35, 3.79] | 4.55 [4.29, 4.81] | 5.64 [5.33, 6.06] | 6.98 [6.41, 7.56] | 8.24 [7.34, 8.92] |
| 12 | Q | 7 | 9.09e-05 [7.25e-05, 0.000111] | 3.49 [3.18, 3.96] | 4.52 [4.08, 5.03] | 5.79 [5.51, 6.07] | 6.83 [6.39, 7.62] | 8.92 [8.07, 9.39] |
| 12 | P | 7 | 0.000364 [0.00029, 0.000446] | 3.49 [3.18, 3.96] | 4.52 [4.08, 5.03] | 5.79 [5.51, 6.07] | 6.83 [6.39, 7.62] | 8.92 [8.07, 9.39] |
| 24 | Q | 5 | 2.97e-05 [2.55e-05, 3.46e-05] | 2.59 [2.38, 2.82] | 3.42 [3.11, 3.97] | 5.00 [4.51, 5.51] | 6.94 [6.57, 7.32] | 8.88 [8.08, 9.32] |
| 24 | P | 5 | 0.000118 [0.000101, 0.000138] | 2.58 [2.38, 2.82] | 3.41 [3.11, 3.96] | 4.98 [4.50, 5.49] | 6.92 [6.54, 7.32] | 8.88 [8.09, 9.31] |

![SAMPLED distance dependence of the plateaux and crossing times and the median-normalized half-plane curves. Dotted curves in the profile column indicate distances outside the precision criterion.](exp2/fig/profiles.png)

### Distance laws and profile shapes

The first four entries in each fit row are goodness-of-fit probabilities. The last entry shows the candidate that wins most often and its bootstrap winning share. The probability floor is $1/2401\simeq 0.00042$. All five fractions, coefficients, covariance sensitivities and wider-range fits are available in the JSON. [Full fits](exp2/fits.json)

| $\sigma/J$ | Observable | Fit $d$ | $\log d$ | $d^{1/3}$ | $\sqrt d$ | $d$ | Rank and share |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.309 | Q | 4–26 | 0.000416 | 0.000416 | 0.000416 | 0.000416 | $\log d$ (100%) |
| 2.309 | Q | 4–10 (paired width) | 0.183 | 0.00208 | 0.000416 | 0.000416 | $\log d$ (100%) |
| 2.309 | P | 4–26 | 0.000416 | 0.000416 | 0.000416 | 0.000416 | $\log d$ (100%) |
| 2.309 | P | 4–13 (paired width) | 0.297 | 0.00125 | 0.000416 | 0.000416 | $\log d$ (100%) |
| 4 | Q | 4–14 | 0.0675 | 0.0025 | 0.000416 | 0.000416 | $\log d$ (100%) |
| 4 | P | 4–13 | 0.374 | 0.0121 | 0.00167 | 0.000416 | $\log d$ (99%) |
| 6 | Q | 4–9 | 0.884 | 0.872 | 0.77 | 0.232 | $\log d$ (48%) |
| 6 | P | 4–9 | 0.948 | 0.895 | 0.752 | 0.149 | $\log d$ (53%) |
| 12 | Q | 4–7 | 0.534 | 0.416 | 0.357 | 0.17 | $\log d$ (79%) |
| 12 | P | 4–7 | 0.59 | 0.479 | 0.432 | 0.233 | $\log d$ (74%) |
| 24 | Q | 4, 5, 7 | 0.117 | 0.177 | 0.208 | 0.362 | $d$ (84%) |
| 24 | Q | 4–7 (exploratory) | 0.235 | 0.316 | 0.364 | 0.559 | $d$ (81%) |
| 24 | P | 4, 5, 7 | 0.105 | 0.161 | 0.19 | 0.334 | $d$ (84%) |
| 24 | P | 4–7 (exploratory) | 0.22 | 0.287 | 0.334 | 0.512 | $d$ (82%) |

- **2.309.** The full side-81 median has more downward curvature than any of the four fixed forms. The free exponent for $Q$ is $-0.38$ with a 95% interval $[-0.47,-0.30]$. When the width comparison restricts the range to $d=4$–10, that exponent becomes $-0.26$ with interval $[-0.59,0.00]$, and the logarithmic fit has $p=0.183$. The square shows the same change in model assessment on its wider volume-agreement window.
- **4.** The logarithm has $p=0.067$ on side 43 through $d=14$. Removing $d=14$ raises the logarithm's $p$ to 0.482 and leaves the cube root compatible at $p=0.030$. Extending through $d=17$ in the exploratory analysis strains the logarithmic fit too ($p=0.0075$). The volume control at $d=14$ sees a large plateau and median increase. This is a finite-side curvature result.
- **6.** The four half-plane median laws survive through $d=9$, including the paired-volume subrange through six. The free exponent has interval $[-0.79,1.05]$. The log-time widths are compatible with a translated profile on this window. A square-root growth of those widths fails the sampled check.
- **12.** The precision- and volume-controlled range $d=4$–7 allows all four median laws. The logarithm wins 79% of bootstrap rankings on this range, falling to 36% when $d=7$ is removed. Of the width scalings, cube root and square root have $p=0.277$ and $0.210$ respectively, with constant log widths at $p=0.032$. The fit geometry and sample size give little power to separate these trends.
- **24.** The disjoint check uses $d=4,5,7$. A linear median trend wins 84% of its bootstrap rankings, with $p=0.362$ versus $0.117$–$0.208$ for the other laws. Including the lower-precision $d=6$–8 values still leaves all four laws compatible and reduces the linear winning share to 63%. The width fits on $d=4,5,7$ give $p=0.664$ for cube root, $0.493$ for square root and $0.0033$ for linear growth. The width test rejects the linear scaling on that disjoint window at the 1% level.

The scale-free profile comparison divides each crossing by the median at the same distance. The free-distance-independent column tests whether those four ratios can be common over the specified distances, without prescribing the bridge ratios. The affine bridge column standardizes each curve using its 10% and 90% crossings. The last column tests constant widths in log time, allowing a translation.

| $\sigma/J$ | Observable | $d$ | Strict bridge | Median-scaled bridge | Affine bridge | Free distance-independent ratios | Constant log widths |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.309 | Q | 4–10 | 0.000416 | 0.000416 | 0.000416 | 0.000416 | 0.000416 |
| 2.309 | P | 4–13 | 0.000416 | 0.000416 | 0.000416 | 0.000416 | 0.000833 |
| 4 | Q | 4–14 | 0.000416 | 0.000416 | 0.0537 | 0.000416 | 0.04 |
| 4 | P | 4–13 | 0.000416 | 0.000416 | 0.0371 | 0.000416 | 0.0237 |
| 6 | Q | 4–9 | 0.000416 | 0.000416 | 0.347 | 0.000416 | 0.347 |
| 6 | P | 4–9 | 0.000416 | 0.000416 | 0.21 | 0.000416 | 0.193 |
| 12 | Q | 4–7 | 0.000416 | 0.000416 | 0.587 | 0.00458 | 0.0317 |
| 12 | P | 4–7 | 0.000416 | 0.000416 | 0.64 | 0.00333 | 0.0262 |
| 24 | Q | 4, 5, 7 | 0.000416 | 0.000416 | 0.517 | 0.0129 | 0.192 |
| 24 | P | 4, 5, 7 | 0.000416 | 0.000416 | 0.458 | 0.0117 | 0.157 |

At 24 the flexible median-normalized shape is sensitive to distance selection. The disjoint precision sample gives $p=0.0129$ for $Q$, compared with $0.0171$ on $d=4$–7 and $0.0275$ on $d=4$–8 when less precise points enter. These data allow a range of finite-distance shapes. The affine checks at 4, 6, 12 and 24 permit the bridge's relative interior crossing positions after shifting and stretching the log-time axis. The benchmark even rejects this weaker check on the paired-volume range.

### Ordinary and tilted sampling comparison

At 12 the precision windows overlap through $d=3$. At 24 they overlap through $d=2$. In all of these rows, for both geometries, the independent bootstrap intervals for the difference between the path-and-endpoint and ordinary estimates contain zero for the plateau and all five crossings. This validates agreement at the measured precision. The table also includes distances where one or both estimators fail the precision rule. The three effective contribution counts are for path-and-endpoint, ordinary and endpoint-only respectively. The last two columns compare path-and-endpoint with ordinary. [All comparisons, including both estimators and five time differences](exp2/validation.csv)

| $\sigma/J$ | $d$ | Path + endpoint $Q_\infty$ | Ordinary $Q_\infty$ | Endpoint-only $Q_\infty$ | Effective counts | Plateau difference [95%] | Median log difference [95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 12 | 3 | 0.00674 | 0.00592 | 0.00843 | 140 / 112 / 24.6 | 0.000823 [-0.000513, 0.00224] | -0.105 [-0.544, 0.346] |
| 12 | 7 | 9.09e-05 | 7.16e-05 | 8.18e-05 | 81 / 12.7 / 11.3 | 1.93e-05 [-2.44e-05, 6.01e-05] | 0.651 [-1.16, 2.54] |
| 24 | 2 | 0.00619 | 0.00587 | 0.0066 | 286 / 82.8 / 23.3 | 0.000317 [-0.000999, 0.00155] | -0.105 [-0.502, 0.319] |
| 24 | 5 | 2.97e-05 | 6.72e-06 | 1.63e-05 | 161 / 7.53 / 24 | 2.3e-05 [1.65e-05, 2.94e-05] | 1.91 [-0.239, 2.75] |
| 24 | 7 | 1.08e-06 | 7.28e-07 | 3.26e-07 | 72.2 / 2.29 / 20.6 | 3.51e-07 [-7.41e-07, 1.09e-06] | 4.24 [0.321, 6.36] |

At 24 and $d=5$, ordinary and endpoint-only sampling have effective counts 7.5 and 24.0, versus 161 for the path tilt. The lower plateau estimates from those two ensembles have little support in their far tails. The field allocations here differ, so the counts compare the actual ensembles. At $d=6$, a single axial configuration accounted for 30.1% of the pre-extension estimate. In that earlier ensemble dropping just this draw and recomputing its stratum mean changed the median from 5.20 to 6.29 in log time. Extending stratum six to 2,496 draws yields a final median of 5.66 [3.35, 6.58], effective count 30.5 and a largest share of 16.3%. The precision gap remains visible in both observables. The neighbouring $d=7$ is resolved more precisely. These diagnostics expose both the gain from the estimator and its remaining rare-field problem.

![SAMPLED half-plane estimator comparison for the plateau and effective contribution count.](exp2/fig/sampling.png)

### Finite-volume and finite-time checks

For the selected half-plane points below, paired changes use the second patch relative to the primary patch in the summary table. Hence the benchmark row compares side 65 with side 81, while all other rows compare a larger square to a smaller one. The margin is $L/2$ rounded down minus $d$. A small margin appears explicitly at the last measured distances. The 95% intervals are paired. The late column is the upper envelope of the computed finite-window remainder after the last phase-resolved grid time, divided by the ensemble plateau. [All paired and time-resolution diagnostics](exp2/distances.csv)

| $\sigma/J$ | $d$ | Margin | Plateau change [95%] | Median log change [95%] | Effective count | Late fraction bound |
| --- | --- | --- | --- | --- | --- | --- |
| 2.309 | 6 | 34 | -2.8% [-4.9%, +0.0%] | -0.0674 [-0.118, +5.75e-05] | 15.2 | 2.84e-09 |
| 2.309 | 26 | 14 | -38.4% [-45.2%, -28.6%] | -0.397 [-0.514, -0.265] | 14 | 6.67e-09 |
| 4 | 14 | 7 | +124.4% [+25.7%, +251.7%] | +1.35 [+0.236, +2.31] | 50.1 | 8.25e-09 |
| 6 | 9 | 7 | +15.4% [+1.5%, +47.3%] | +0.193 [+0.022, +0.518] | 61.7 | 4.22e-09 |
| 12 | 8 | 3 | +0.9% [+0.2%, +2.5%] | +0.046 [-0.059, +0.0858] | 39.9 | 0.000177 |
| 12 | 11 | 0 | +58.1% [+42.4%, +1230.8%] | -0.0592 [-1.22, +6.58] | 3.36 | 0.000546 |
| 24 | 7 | 3 | +0.3% [-0.0%, +0.9%] | +0.0101 [-0.00368, +0.0552] | 72.2 | 0.0039 |
| 24 | 10 | 0 | +59.2% [-1.8%, +299.5%] | -4.32 [-5.54, +2.76] | 4.24 | 0.215 |

All five crossings are present in every bootstrap replicate. Some mean curves cross a threshold more than once, with up to three upward grid crossings. Doubling the spacing moves a precision-eligible crossing by at most 0.085 log units. The largest pointwise late bound over eligible rows is 0.00390, with a bootstrap 97.5th percentile of 0.00665. The outermost row at 24 has a late bound of 0.215 and a grid sensitivity of 0.697 log units, so its early crossing estimates require caution. The largest relative zero-time sum-rule residual over the five ensembles is $6.0\times 10^{-12}$. The observed minimum global gap ranges from $2.56\times10^{-7}J$ in the benchmark ensemble to $7.82\times10^{-14}J$ at 24. A global minimum gap can be much smaller than the gap of any pair that carries appreciable escape weight.

![SAMPLED paired volume changes for half-plane plateaux and median crossing times. Shading marks the equivalence tolerances.](exp2/fig/volume.png)

## Checks and reproducibility

The independent check uses five Gaussian $7\times7$ patches, direct time-domain Gauss–Legendre quadrature, a NumPy sinc contraction, and a second LAPACK driver. The largest sampled absolute discrepancies were $1.44\times10^{-15}$, $3.75\times10^{-16}$ and $1.04\times10^{-14}$ for the quadrature, NumPy regional sum and alternate driver respectively. The unbinned site calculation agreed with the independent NumPy window to $2.29\times10^{-16}$. A sampled test of 65,536 sine phases in $[e^{-25},e^{39}]$ found a maximum absolute sinc error of $3.33\times10^{-16}$. The bridge constants from the series in `w-window` are $1.07094201,1.21812767,1.41276228,1.64021446,1.87015702$. The geodesic likelihood also agrees with direct enumeration of all ten shortest paths for $(3,2)$. The one-dimensional check integrates a test function against the Gaussian and against a defensive Cauchy mixture with its Gaussian importance correction. The geometry audit also counted all 65 landing orbits through radius 10 by enumerating the square symmetries. It caught an early ordinary-run half-plane factor of two. The archive loader divides those early fields' half-plane windows, diagonals and spectral diagnostics by two before analysis. The factor cancels in each crossing fraction. For the unusually large contribution at $(\sigma/J,d)=(24,6)$, the two full-patch LAPACK drivers agree on the site plateau $0.03329837$ and leading gap $0.11346803J$. Their largest sampled window discrepancy divided by the site plateau is $3.1\times10^{-13}$. [Check code](exp2/check.py)

### Files and archive format

The recorded sampling and final analysis took about 94 minutes on the shared machine, using up to eight workers and one BLAS thread per worker. The sampler depends on NumPy and SciPy, the analysis also uses Matplotlib, and the sinc library builds with a C++17 compiler. The run used Python 3.15.2, NumPy 2.5.5, SciPy 1.18.1, and Matplotlib 3.11.2. The runner sets one BLAS thread per worker and uses `nice -n 10`. Restart a command with the same block size to reuse completed archives by filename. Each block is written to a temporary file before its atomic rename. The analysis deduplicates overlapping blocks by seed index and prefers a paired record when one exists.

Ordinary `fields` arrays have axes field, patch, observable (`Q`, `P`), distance, and value. Tilted `fields` arrays contain weighted site results with axes field, patch, and value. Their `meta` columns give the orbit coordinates, the discrete drawing probability, and the path likelihood ratio. The endpoint likelihood ratio is in `controls` along with the minimum gap and phase cap. The value axis stores the common-window nodes, the inverse-gap or phase-cap window, the diagonal population, the numerator of the $1/(JT)$ remainder envelope, the zero-time sum-rule residual, and the sum of absolute pair weights. `log_time` stores the common grid, and `evaluated` lists the nodes represented in a reduced-grid ordinary archive. Old full-grid archives have every node. The four-direction normalization flag identifies archives written with the audited convention.

[Build script](exp2/build.sh) · [Block runner](exp2/run.py) · [Window kernel](exp2/window.cpp) · [Bootstrap and figure code](exp2/analyze.py) · [Raw arrays](exp2/raw/)

From the repository root, with the dependencies available to `python3`:

```bash
cd theory/large_t/exp2
bash build.sh
nice -n 10 python3 check.py
nice -n 10 python3 run.py --workers 2 --block 1 s2309:plain:16:12
nice -n 10 python3 run.py --workers 4 --block 4 s4:plain:128:24 s6:plain:384:48 s12:plain:640:0 s24:plain:768:0
nice -n 10 python3 run.py --workers 4 --block 16 s12:tilt:320:96 s24:tilt:480:128 s12:endpoint:160:0 s24:endpoint:192:0
nice -n 10 python3 run.py --workers 4 --block 16 --start 320 s12:tilt:896:96 --strata 4 5 6 7 8 9 10
nice -n 10 python3 run.py --workers 4 --block 16 --start 480 s24:tilt:1136:128 --strata 5 6 7 8 9
nice -n 10 python3 run.py --workers 2 --block 16 --start 1136 s24:tilt:2496:128 --strata 6
nice -n 10 python3 analyze.py --draws 2400
```

A paired ordinary run reuses an existing unpaired primary record for the same seed block and recomputes only the second patch. On a clean run the pair is built in one step. The extra strong-disorder strata use new seed indices and concentrate the computation where the initial run found the largest variance. Bootstrap intervals use the realized allocation.

## What failed and what is there instead

Exact integration of the finite spectrum removes trajectory-counting noise. Sampling the rare Gaussian fields that carry the plateau is still the limiting task at strong disorder. The path and endpoint tilt lets the sample resolve much smaller absolute populations than ordinary draws under the stated sample allocations. The outermost distances can still be controlled by unusually large individual contributions. Treat the plateau precision and the paired size control as separate requirements. A paired difference can be very small when the same high-weight structures are present in both volumes, even if the absolute mean has a wide sampling interval.

At the benchmark, the far-plane probability and the time to reach a fraction of that probability change when the square grows. The earlier EXP1 comparison also found a further rise of the plateau going from side 81 to 91. The medians and profiles on the largest available squares describe those squares. The paired comparisons identify a shorter regime where quantitative finite-patch comparisons have a tighter spatial control. [EXP1 size comparison](EXP1.md#patch-size-and-numerical-checks)

The Brownian range test has two distinct level constraints. Fitting a free affine change of log time can match the relative positions of interior levels on a short window. The absolute joint-limit normalization and the median-normalized shape also constrain the full width relative to the median. A satisfactory affine fit alone provides no estimate of the distance scale. The simulation probes moderate finite $d$ at fixed $h$, whereas `g-joint` and `w-window` take a joint limit far outside these Gaussian cells. These results leave the infinite-volume fixed-disorder time scale open.

## What to do next

1. Pair side 81 with sides 97 and 113 at the benchmark and keep the launch field shared. Estimate all five crossings at each size, including at the existing benchmark distance $d=11$. I assign about 75% subjective odds that this resolves a larger useful width-controlled range than 65 versus 81.
2. At 12 and 24, integrate the endpoint draw over independent detuning strata and oversample transverse landing offsets using a separate pilot allocation. Preserve the exact marginal geodesic density and repeat the field-contribution concentration check. I assign about 55% subjective odds of gaining two precision-controlled distances at either strong disorder with a comparable diagonalization budget.
3. Compare the full signed spectral row on the resulting width-controlled range with its leading pair, while tracking the contribution of high-weight fields. I assign about 40% subjective odds that one pair gives a uniformly accurate finite-window profile across the five fractions at either strong disorder. This tests part of the gap mechanism in `g-open`.
