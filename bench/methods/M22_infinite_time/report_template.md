# M22_infinite_time — dephased escape, spatial scaling, and late-time fits

## 1. Method in one paragraph

All runs use the origin launch and the benchmark uniform disorder. I computed the finite-square diagonal ensemble with a symmetric-band reduction that accumulates only the rows of the orthogonal factor touching the observation box. Matched central disorder on nested Dirichlet squares measures how the plateau responds to moving the boundary. An independent strip transfer calculation supplies energy-dependent localization lengths. A shared radial profile calibrated at stronger disorder predicts held-out widths, with and without energy mixing. Finally I compared several candidate dephasing laws against held-out production-reference times and independently propagated trajectories. The strip method follows MacKinnon and Kramer, *One-Parameter Scaling of Localization Length and Conductance in Disordered Systems* (1981). The weak-localization motivation is Abrahams, Anderson, Licciardello and Ramakrishnan, *Scaling Theory of Localization: Absence of Quantum Diffusion in Two Dimensions* (1979). [MacKinnon–Kramer](https://doi.org/10.1103/PhysRevLett.47.1546) · [Scaling theory](https://doi.org/10.1103/PhysRevLett.42.673)

## 2. What is computed exactly and what is approximated

**Finite-volume diagonal ensemble.** For real orthonormal eigenvectors $u_j$, let $b_j=u_j(0)$. The exact finite-volume probability at time $t$ is $1-\sum_{x\in\Lambda_R}|\sum_j e^{-itE_j}b_j u_j(x)|^2$. Its exact dephased value is $1-\sum_{x\in\Lambda_R}\sum_j b_j^2 u_j(x)^2$ for a simple spectrum. The finite problem has simple spectrum almost surely because the discriminant is a nonzero polynomial in the continuous diagonal random variables. Adjacent Givens rotations reduce the banded matrix to tridiagonal form and apply the same changes to the requested rows of the transformation. A tridiagonal eigensolve followed by a multiplication recovers the required rows of $u$. This uses the whole spectrum and evaluates the finite problem in binary64. Each sample gives all radii simultaneously. The multilevel mean sums an average on the smallest volume and paired estimates of the difference at successive volumes. Independent groups of draws are used across most levels. The largest W=8 comparisons reuse one set of nested fields so an eigensolve can serve the two adjacent increments. The total on that group is a single paired correction from its smallest to its largest volume. The accumulated mean is unbiased for the largest finite square in exact arithmetic.

**Spatial scaling.** Periodic transverse strips have width $M$ and measured length $\lambda_M(E)$ equal to the inverse smallest positive Lyapunov exponent. The default length is $\lambda_{32}(E)$. Four alternative fits use the asinh and log interpolation forms in M12 with either the two widest or all three widths. Interpolation across energy is linear in log length and symmetric about zero, with the length held constant past the last sampled energy. I approximate the expected local spectral measure by the trace density of states of independent small squares. I tested a scalar length equal to the geometric DOS mean, and a mixture of the same shared profile $F(s)=\exp[-(a s)^b]$ evaluated at $s=(R+1/2)/\xi(E)$. The two shape constants are fitted at the calibration widths across all integer radii through the largest measurement box, with inverse-variance weights using sampling and size sensitivity. The primary variant uses the mixture and the width-32 lengths, fixed before the target plateaux were computed. [M12 transfer method]({{BENCH}}/methods/M12_sct_scaling/REPORT.md)

**Long-time trajectories.** Successive Chebyshev steps independently propagate matched Dirichlet squares. These trajectories extend time coverage beyond the reference and measure volume sensitivity at each time. This comparison involves repeated short steps, the same uniform disorder law, and no fit to the diagonal ensemble. Separately, the eigenvector formula gives the deficit from the diagonal ensemble on identical draws, which cancels much of the disorder noise. The production M01 table anchors the lattice comparison at its available times. [M01 reference]({{BENCH}}/reference/reference.csv)

## 3. Error control

**Definition and one-sided result.** I use the infinite-time Cesàro value, including any escape carried by continuous spectrum. With the finite spectral measure $\mu_{x0}(dE)=\langle x|P(dE)|0\rangle$, dominated convergence on its finite product measure removes unequal energies in the Cesàro limit, also after expectation over disorder. This definition applies even if ordinary pointwise dephasing of the disorder average requires a separate argument. The finite rectangular Cesàro window has the signed kernel $\sin(T\omega)/(T\omega)$. At $R=0$, the spectral-pair law for $\omega=E-E'$ is nonnegative, since it is obtained from the probability measure $\mu_{00}$ twice. An Abel average with density $e^{-t/T}/T$ multiplies it by $[1+(T\omega)^2]^{-1}$. Thus the Abel-averaged escape is a monotone lower bound on the dephased return escape and converges to it. Its deficit is exactly the off-diagonal integral of that kernel. A finite-time truncation of the Abel integral omits at most the mass of its tail. For larger $R$, the sum of off-diagonal spectral coefficients can have either sign, so this argument gives neither inequality.

The CSV includes the M11 moment floor for $R=0$. Shifting $H$ by the origin potential leaves $\omega$ unchanged. Its spectral second moment at the origin is $4$, and its fourth is $36+\sum_{y\sim0}(v_y-v_0)^2$, from the norm of $(H-v_0)^2\delta_0$. The disorder-averaged spectral-pair moments are therefore $\mathbb E\omega^2=8$ and $\mathbb E\omega^4=168+4W^2/3$. Applying Cauchy–Schwarz on the event $\omega\ne0$ gives the rigorous escape floor $64/(168+4W^2/3)$. The code takes a downward decimal truncation of the rational value. The floors are {{FLOORS}}. [M11 bounds]({{BENCH}}/methods/M11_rigorous_bounds/REPORT.md)


**Numerical Abel floor.** The block of $H$ coupling the origin to its complement has norm $2$, the Euclidean norm of the four bonds from the origin. Consequently $|P_{\rm esc}'(t)|\le4\sqrt{P_{\rm esc}(t)[1-P_{\rm esc}(t)]}$, using Cauchy–Schwarz to average the state-wise estimate. The angle $\arcsin\sqrt{P_{\rm esc}(t)}$ is therefore $2$-Lipschitz. The conclusion at endpoint probabilities follows by integrating the derivative with the denominator regularized by adding a positive constant to both factors, then taking the constant to zero. I use the M01 lower endpoints through $t=8$ to bound the angle below on dyadic time cells, then integrate the resulting probability lower bound against the exponential kernel with ball arithmetic. The omitted integrand is nonnegative. Maximizing over the prescribed mean times uses the same simultaneous input event. The lower endpoints are {{ABEL}}. The union bound over {{ABEL_N}} input rows gives failure probability at most {{ABEL_DELTA}} per disorder under the M01 sampling and arithmetic assumptions. [M01 reference]({{BENCH}}/reference/reference.csv)

**Plateau estimates.** The tables quote ordinary Monte Carlo standard errors for finite-volume means, adding variances across independent groups and retaining the covariance of increments on the reused fields. For the headline ED uncertainty I add twice the sampling SE to the larger of the last two estimates of $\mathbb E|P_L-P_{L'}|$, each increased by two SEs. Absolute per-draw changes detect cancellations in the signed increment. This is a volume sensitivity indicator. Correlated finite boxes can share a bias, and a larger box can introduce a distant resonance absent from every sampled increment. To get a useful certified two-sided interval would require explicit spectral-correlation stability under changing the boundary, or a gap-weighted Abel remainder controlled uniformly in volume. Arithmetic for numerical samples is checked by comparison, without interval enclosures. The deterministic moment and probabilistic Abel floors give one-sided intervals.

**Scaling and time-fit uncertainty.** The scaling indicator adds the largest leave-one-calibration-width-out error of the primary model to the largest deviation from the primary prediction across length and energy-mixing variants. The weak-disorder headline also includes the measured size indicator of the comparison ED. Extrapolating the calibration residual assumes some continuity of model discrepancy across disorder. The time-fit envelope takes the union of each shape's conditional bootstrap interval. Local resampling uses whole disorder trajectories, with disjoint training and validation draws for the within-run forecasts. The reference bootstrap treats the quoted SEs as independent Gaussian errors because joint sample data are unavailable to this fit. Neither error estimate covers undetected bias from the box, a failed time dependence, or an unmodelled spectral component. Fitting time histories is distinct from bounding a running time average.

**Time stepping.** The Chebyshev propagator uses a Cauchy-contour Bessel tail with $z=(4+W/2)\Delta t$ and $\Delta t=8$. In exact arithmetic a step loses at most $2e^{z\sinh\mu-(K+1)\mu}/(1-e^{-\mu})$ in norm for any $\mu>0$. I choose $K$ so the floating-point evaluation of that analytic expression is below $2\times10^{-15}$. {{CHEB_ORDERS}}. Measured norm drift was at most {{DYNAMIC_NORM}}. No floating-point enclosure is applied, and the large-time domain error has only a paired-box diagnostic. Using exact polynomial locality directly at the longest times would need boxes reaching a distance proportional to polynomial order.

## 4. Results

**Headline dephased values.** The ± column gives the method's absolute indicator in probability units.

{{HEADLINE}}

**Validation and matched ED.** {{CHECKS}} The entries at the first size are its mean and SE. Later entries are paired increments and their SEs. The absolute-increment diagnostic and all accumulated estimates are in the volume CSV.

{{VOLUME}}

The final $W=8$ level includes {{W8_LAST_N}} pairs. Its signed changes from $L={{W8_LAST_TWO}}$ to $L={{LAST_W8}}$ are {{W8_DRIFT}}. The two-level absolute indicators are {{W8_END_INDICATORS}}. Small late means combined with a low number of pairs limit what can be inferred about the residual tail. The $W=4$ comparisons remain finite-box diagnostics even when late-time curves agree well across larger propagation domains.

**Calibration and blind spatial predictions.** The SEs here describe the finite-volume means. The last column is the maximum absolute size indicator over the calibration radii.

{{CALIBRATION}}

The length table shows the last strip width at band center, the DOS-geometric mean, the range across length prescriptions, and DOS weight in bins meeting the M12 saturation criteria $\lambda_{32}/32\le0.8$ and extrapolation spread at most a factor of $1.5$.

{{LENGTHS}}

{{SCALE_METRICS}} The mixture errors below compare against independent finite-volume ED. At weaker disorder, even bounding the difference between that comparison value and the lattice plateau would require further information.

{{SCALE_TABLE}}

The comparison across length prescriptions was also fixed before inspecting the target ensembles. Its validation RMS is computed only on held-out calibration widths.

{{SCALE_VARIANTS}}

{{SCALE_BEST}} The final $W=4,R=10$ finite-box change is {{W4_DRIFT}}, with sampling SE, and the headline scaling indicator covers the entire probability range.

**What the time laws model.** A two-state resonant pair with coupling $J(r)\sim J_0e^{-r/\xi}$ and detuning $\varepsilon$ has splitting $\omega=(\varepsilon^2+4J^2)^{1/2}$. If one center is inside the box and one outside, its escape deficit relative to its own plateau is $2J^2\cos(\omega t)/\omega^2$. The pairs able to remain below a frequency cutoff $\Omega$ lie beyond $r_\Omega\sim\xi\log(J_0/\Omega)$. For a smooth detuning density, integrating the pair weight near zero gives a factor of order $J$. Integrating that factor against the shell volume $r^{d-1}dr$ beyond $r_\Omega$ gives an idealized near-zero spectral mass of order $\Omega\log^{d-1}(J_0/\Omega)$. A cruder count of the volume at the Mott scale gives a $\log^d(t)/t$ scale. Oscillatory Fourier cancellation can reduce the logarithmic power. For example, the cosine transform of a low-gap logarithm with smooth cutoff can give a $1/t$ leading term by integration by parts. These motivate fit shapes without fixing the asymptotic law of the signed box deficit. Klein, Lenoble and Müller, *On Mott's formula for the ac-conductivity in the Anderson model* (2007), prove an upper bound on the frequency-averaged conductivity of order $\omega^2\log^{d+2}(1/\omega)$ in the localization regime, compared with Mott's $d+1$ prediction. The conductivity uses current matrix elements and an energy window at the Fermi level. The return and box observables sum over the launch site's whole spectrum. [Klein–Lenoble–Müller](https://doi.org/10.4007/annals.2007.166.549) · [Ivanov, Skvortsov, Ostrovsky and Fominov, *Hybridization of wave functions in one-dimensional localization* (2012)](https://doi.org/10.1103/PhysRevB.85.035109)

In a diffusive approximation the central square retains an erf-squared fraction with scale $\sqrt{D(t)t}$. Expanding the weak-localization correction $D(t)\simeq D_0[1-\alpha\log(t/t_0)]$ while the correction is small gives a logarithmic correction to a $1/t$ diffusion law at fixed radius. I fit $\log(1+t)/t$ as a shape, since continuing the linearized $D(t)$ to arbitrary times would make it negative. The log-normal alternative is motivated by rare anomalously localized states in current relaxation and conductance, dynamics that involve coupling to external leads in the cited treatments. A direct derivation for this closed infinite model's escape probability is unavailable here. [Altshuler, Kravtsov and Lerner, *Current relaxation and mesoscopic fluctuations in disordered conductors* (1988)](https://jetp.ras.ru/cgi-bin/dn/e_067_04_0795.pdf) · [Muzykantskii and Khmelnitskii, *Nearly localized states in weakly disordered conductors* (1995)](https://doi.org/10.1103/PhysRevB.51.5480) · [Mirlin, *Statistics of energy levels and eigenfunctions in disordered systems* (2000)](https://doi.org/10.1016/S0370-1573(99)00091-5)

**Temporal holdouts.** Each form fits $P_\infty-Ah(t)$ with $A\ge0$ and $0\le P_\infty\le1$. The log-normal shape is $\exp[-\gamma(\log t)^2]$ with a fixed grid of rates. All forecasts in this table used only M01 data at $t=16,32,64$. The $t=256$ observations are M01 where present, and independent local holdout trajectories otherwise. M01's own confidence endpoints can be wider than its SEs. Their exact endpoints, the $t=128$ validation, and separate forecasts trained on local trajectories through the same cutoff are in the temporal CSV.

{{HOLDOUTS}}

The next fits use independent local training draws at $t=64,96,128,192,256$. Here the model range is the spread of the central fitted plateaux, and the envelope includes the conditional bootstrap intervals. The $t=1024$ column compares further predictions with the unused half of the trajectories. Each plateau from ED still has the volume uncertainty described above.

{{LATE}}

{{W8_TAIL_R10}} The following plateaux use the longer M01 window where all of its times are available. They provide a separate check on the local training runs.

{{REFERENCE_LATE}}

Using the headline ED indicator as a tolerance, the counts of fitted plateaux within that tolerance are as follows. {{TAIL_COUNTS}} Agreement at this resolution measures consistency with finite-box data.

**Direct temporal diagnostics.** {{DYNAMIC_BOXES}}. The changes $\Delta$ are larger minus smaller half-width estimates on identical disorder, with one SE.

{{DYNAMICS}}

At $t=64$, the largest absolute discrepancy over the three radii between local propagation and M01 is {{REFERENCE_CHECK}}.

The next table measures $P_L(\infty)-P_L(t)$ within the same realization from the largest ED draws, with paired SEs. A slope fit to central deficits whose magnitude approaches the paired SE does not resolve a decay law.

{{DEFICITS}}

[Matched-size diagnostics]({{METHOD_DIR}}/volume.csv) · [Temporal validation and uncertainty]({{METHOD_DIR}}/temporal_fits.csv) · [Locked spatial predictions]({{METHOD_DIR}}/data/scaling_locked.json) · [Diagnostic plots]({{METHOD_DIR}}/diagnostics.png)

## 5. Complexity

For $n=(2L+1)^2$ sites, bandwidth $b=2L+1$ and $m=(2R_{\max}+1)^2$ recorded rows, Givens chasing takes $O(n^2(b+m))$ work and $O(n(b+m))$ working storage. Solving for all tridiagonal eigenvectors still requires an $n^2$ array. On large boxes MRRR has nominal quadratic work, with additional cost possible for difficult eigenvalue clusters. Applying the selected rows costs $O(mn^2)$. The smaller divide-and-conquer solver uses additional quadratic workspace. Adding further radii within the same recorded square costs only a radial reduction. Plateaux computed by ED have no cost in $t$. Variance-limited sampling scales approximately as $\epsilon^{-2}$, depending on the variance of each level, with no established volume scaling for target total error $\epsilon$.

{{TIMINGS}}

At $W=8,L={{LAST_W8}}$ the tridiagonal eigenvector array alone holds a spectrum of {{LAST_W8_N}} sites and consumes {{LAST_W8_MEMORY}} GB. Extrapolating the measured reduction as $L^5$ and the remaining large-box calculation as $L^4$ gives roughly {{EXTRAP_TIME}} minutes per draw at $L={{EXTRAP_L}}$, with {{EXTRAP_MEM}} GB for that array. Neither the per-run compute limit nor the memory budget accommodates such a calculation.

Using the empirical level variances $V_\ell$ and per-pair CPU costs $C_\ell$, ideal independent sample allocation gives a cost $\epsilon^{-2}(\sum_\ell\sqrt{V_\ell C_\ell})^2$ for a sampling SE of $\epsilon$. For $R=10$ and $\epsilon={{SAMPLING_TARGET}}$, this extrapolates to {{SAMPLING_COST}}. The allocation model controls neither volume bias nor missed rare-event variance.

At fixed propagation domain, time stepping takes $O(n(4+W/2)t)$ stencil work up to tail-order overhead, and linear storage. Its exact-locality counterpart would require area growing quadratically in $t$. {{DYNAMIC_WALL}}. Fixed-radius observation changes are cheap. The strip implementation reorthogonalizes a $2M\times M$ basis and has cubic work per QR step. The production stages used {{PRODUCTION_CPU}} CPU minutes and {{PRODUCTION_WALL}} elapsed minutes in aggregate, excluding pilots, analysis and orchestration. The run script sets one numerical thread and caps time and memory per invocation.

## 6. Trustable regime

The benchmark supports an empirical plateau estimate at strong disorder, with uncertainty best interpreted in absolute units, especially when $R=10$ escape is small. At $W=16,R=10$, the uncertainty indicator is {{W16_RELATIVE}} of the estimate. A plausible grade describes finite-box and sampling diagnostics that resolve the scale of the estimate. A guess grade denotes persistent volume effects or extrapolation across an unvalidated range of localization lengths. At $W=8$ the grade rule treats an absolute size indicator above $0.04$ as unresolved. At $W=4$ all headline values are guesses. The matched-volume results and the late-time holdouts give direct evidence of scale and trend, without certifying a lattice plateau or identifying a universal time law. The rigorous return floor applies to the dephased value at each tested disorder, with the endpoint given in the CSV.

## 7. Strengths / weaknesses / failure modes

- The multilevel calculation puts most draws in cheap boxes while using matched disorder where changes can be measured. It yields the same finite-box expectation as sampling the largest volume directly.
- Local eigenvector backtransformation saves memory and work, while a full tridiagonal eigensystem preserves even small contributions dispersed over the spectrum.
- Long rare resonances can evade both the matched-volume test and a narrow SE. A small escaped mass may have large relative uncertainty.
- The typical strip decay length need not govern a disorder-averaged correlator. Energy mixing represents which energies participate, while retaining this distinction.
- A smooth temporal curve can extrapolate successfully for one radius and fail for another. Both short-time diffusion and late near-degeneracies enter the same box measurement.
- Certified finite-volume arithmetic alone would leave the infinite-volume and finite-time-to-plateau uncertainties unresolved.

## 8. Generalisation

The spectral method extends to any finite observation projection and initial state whose needed eigenvector entries can be retained. Changing lattice geometry changes the bandwidth and the spatial truncation costs. A compact initial state with narrow energy support can reduce the range of localization lengths relevant to the scaling test. In many-body systems the tridiagonal eigenvector storage inherits the exponential dimension of the Hilbert space, and the strip scaling assumption has no immediate analogue.

## 9. Open ideas

- A useful next test would compare energy-resolved diagonal-ensemble profiles to the transfer lengths directly. This could distinguish failure of DOS energy mixing from a mismatch between typical and averaged spatial tails.
- A smooth Abel window combined with a validated local spectral-pair gap estimate could give practical complementary bounds. The measured matched-volume drift identifies where such an estimate would need to control distant resonances.
- A positive-definite spatial weight that majorizes the box indicator could extend the one-sided Abel idea to larger radii. On a torus, the Fourier-transformed disorder-averaged transition kernel is the trace correlation of a spatial phase operator. Its frequency weights are squared matrix elements. A nonnegative Fourier transform of the spatial weight preserves this positivity, while the pointwise majorization yields a lower estimate for box escape. The price is extra retained mass outside the box. I did not optimize or measure this price.
- An open-system resonance-width calculation could help test whether the fitted log-normal shape has a counterpart in a scattering setup. It was outside the compute used here.

Reproduce with [run.sh]({{METHOD_DIR}}/run.sh). Split runs use the same fixed seeds and cache completed sample batches under the method directory.
