# EXP2 · SAMPLED escape times at fixed Gaussian disorder

## Summary

<!-- The numbered findings and headline tables are filled from the production analysis. -->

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

For each fraction I fit $y_f=a_f+b_f s(d)$ with $s(d)\in\{\log d,d^{1/3},\sqrt d,d\}$ over the precision window starting at $d=4$. Fit sensitivities start at $7$, remove the last distance, and vary the covariance shrinkage for the median from its main value of 10% toward 2.5% and 25%. Fits use generalized least squares with the corresponding joint bootstrap covariance. The fixed-form goodness-of-fit probability compares the observed residual norm to the residual under recentered bootstrap fluctuations refit to the candidate. A bootstrap winning share records how often the candidate has the least residual across draws. It is a measure of model ranking stability conditional on the sampled patch and fit window. Within one fit of four candidates I use 0.0125 as the reference threshold. These fits include an intercept, so their exponent labels describe finite-distance curvature. A candidate can win the ranking while failing its goodness-of-fit test. For median fits with at least five distances I also profile a free exponent over $[-1.5,1.5]$ in steps of 0.01 using $(d^\chi-1)/\chi$ and its continuous logarithmic value at zero. Its interval describes curvature over the stated range. The JSON also includes explicitly exploratory fits through the initial run of distances starting at four that satisfy weaker concentration cutoffs of 35% relative SE, 12 effective contributions and a 25% maximum contribution. The finite-time controls are retained.

The strict bridge comparison uses $y_f/(\ell\sqrt d)$ at all five fractions. A second comparison uses $y_f/y_{.5}$, which removes a multiplicative scale and yields the bridge ratios $(0.7580,0.8622,1,1.1610,1.3238)$. I test for distance-independent median-normalized profiles and for constant signed widths $(y_f-y_{.5})/s(d)$ across distances, for each candidate power and for $s(d)=1$. Constant widths allow the curve to translate in log time without changing its local shape. I also test the three interior crossing locations after mapping the 10% and 90% crossings to 0 and 1, which removes a distance-specific affine change of log time. The bridge comparisons use the same bootstrap correlations as the distance fits. These are finite-grid profile checks at the five requested levels.

## Checks and reproducibility

The independent check uses five Gaussian $7\times7$ patches, direct time-domain Gauss–Legendre quadrature, a NumPy sinc contraction, and a second LAPACK driver. The largest sampled absolute discrepancies were $1.44\times10^{-15}$, $3.75\times10^{-16}$ and $1.04\times10^{-14}$ for the quadrature, NumPy regional sum and alternate driver respectively. The unbinned site calculation agreed with the independent NumPy window to $2.22\times10^{-16}$. A sampled test of 65,536 sine phases in $[e^{-25},e^{39}]$ found a maximum absolute sinc error of $3.33\times10^{-16}$. The bridge constants from the series in `w-window` are $1.07094201,1.21812767,1.41276228,1.64021446,1.87015702$. The geodesic likelihood also agrees with direct enumeration of all ten shortest paths for $(3,2)$. The one-dimensional check integrates a test function against the Gaussian and against a defensive Cauchy mixture with its Gaussian importance correction. The geometry audit also counted all 65 landing orbits through radius 10 by enumerating the square symmetries. It caught an early ordinary-run half-plane factor of two. The archive loader divides those early fields' half-plane windows, diagonals and spectral diagnostics by two before analysis. The factor cancels in each crossing fraction. [Check code](exp2/check.py)

<!-- Production tables, sample comparison, and numerical controls follow. -->

### Files and archive format

The sampler depends on NumPy and SciPy, the analysis also uses Matplotlib, and the sinc library builds with a C++17 compiler. The run used Python 3.15.2, NumPy 2.5.5, SciPy 1.18.1, and Matplotlib 3.11.2. The runner sets one BLAS thread per worker and uses `nice -n 10`. Restart a command with the same block size to reuse completed archives by filename. Each block is written to a temporary file before its atomic rename. The analysis deduplicates overlapping blocks by seed index and prefers a paired record when one exists.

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
nice -n 10 python3 analyze.py --draws 2400
```

A paired ordinary run reuses an existing unpaired primary record for the same seed block and recomputes only the second patch. On a clean run the pair is built in one step. The extra strong-disorder strata use new seed indices and concentrate the computation where the initial run found the largest variance. Bootstrap intervals use the realized allocation.

## What failed and what is there instead

<!-- Fill after sampling. -->

## What to do next

<!-- Fill after sampling. -->
