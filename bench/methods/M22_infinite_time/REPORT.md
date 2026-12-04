# M22_infinite_time — dephased escape, spatial scaling, and late-time fits

## 1. Method in one paragraph

All runs use the origin launch and the benchmark uniform disorder. I computed the finite-square diagonal ensemble with a symmetric-band reduction that accumulates only the rows of the orthogonal factor touching the observation box. Matched central disorder on nested Dirichlet squares measures how the plateau responds to moving the boundary. An independent strip transfer calculation supplies energy-dependent localization lengths. A shared radial profile calibrated at stronger disorder predicts held-out widths, with and without energy mixing. Finally I compared several candidate dephasing laws against held-out production-reference times and independently propagated trajectories. The strip method follows MacKinnon and Kramer, *One-Parameter Scaling of Localization Length and Conductance in Disordered Systems* (1981). The weak-localization motivation is Abrahams, Anderson, Licciardello and Ramakrishnan, *Scaling Theory of Localization: Absence of Quantum Diffusion in Two Dimensions* (1979). [MacKinnon–Kramer](https://doi.org/10.1103/PhysRevLett.47.1546) · [Scaling theory](https://doi.org/10.1103/PhysRevLett.42.673)

## 2. What is computed exactly and what is approximated

**Finite-volume diagonal ensemble.** For real orthonormal eigenvectors $u_j$, let $b_j=u_j(0)$. The exact finite-volume probability at time $t$ is $1-\sum_{x\in\Lambda_R}|\sum_j e^{-itE_j}b_j u_j(x)|^2$. Its exact dephased value is $1-\sum_{x\in\Lambda_R}\sum_j b_j^2 u_j(x)^2$ for a simple spectrum. The finite problem has simple spectrum almost surely because the discriminant is a nonzero polynomial in the continuous diagonal random variables. Adjacent Givens rotations reduce the banded matrix to tridiagonal form and apply the same changes to the requested rows of the transformation. A tridiagonal eigensolve followed by a multiplication recovers the required rows of $u$. This uses the whole spectrum and evaluates the finite problem in binary64. Each sample gives all radii simultaneously. The multilevel mean sums an average on the smallest volume and paired estimates of the difference at successive volumes. Independent groups of draws are used across most levels. The largest W=8 comparisons reuse one set of nested fields so an eigensolve can serve the two adjacent increments. The total on that group is a single paired correction from its smallest to its largest volume. The accumulated mean is unbiased for the largest finite square in exact arithmetic.

**Spatial scaling.** Periodic transverse strips have width $M$ and measured length $\lambda_M(E)$ equal to the inverse smallest positive Lyapunov exponent. The default length is $\lambda_{32}(E)$. Four alternative fits use the asinh and log interpolation forms in M12 with either the two widest or all three widths. Interpolation across energy is linear in log length and symmetric about zero, with the length held constant past the last sampled energy. I approximate the expected local spectral measure by the trace density of states of independent small squares. I tested a scalar length equal to the geometric DOS mean, and a mixture of the same shared profile $F(s)=\exp[-(a s)^b]$ evaluated at $s=(R+1/2)/\xi(E)$. The two shape constants are fitted at the calibration widths across all integer radii through the largest measurement box, with inverse-variance weights using sampling and size sensitivity. The primary variant uses the mixture and the width-32 lengths, fixed before the target plateaux were computed. [M12 transfer method](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M12_sct_scaling/REPORT.md)

**Long-time trajectories.** Successive Chebyshev steps independently propagate matched Dirichlet squares. These trajectories extend time coverage beyond the reference and measure volume sensitivity at each time. This comparison involves repeated short steps, the same uniform disorder law, and no fit to the diagonal ensemble. Separately, the eigenvector formula gives the deficit from the diagonal ensemble on identical draws, which cancels much of the disorder noise. The production M01 table anchors the lattice comparison at its available times. [M01 reference](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/reference/reference.csv)

## 3. Error control

**Definition and one-sided result.** I use the infinite-time Cesàro value, including any escape carried by continuous spectrum. With the finite spectral measure $\mu_{x0}(dE)=\langle x|P(dE)|0\rangle$, dominated convergence on its finite product measure removes unequal energies in the Cesàro limit, also after expectation over disorder. This definition applies even if ordinary pointwise dephasing of the disorder average requires a separate argument. The finite rectangular Cesàro window has the signed kernel $\sin(T\omega)/(T\omega)$. At $R=0$, the spectral-pair law for $\omega=E-E'$ is nonnegative, since it is obtained from the probability measure $\mu_{00}$ twice. An Abel average with density $e^{-t/T}/T$ multiplies it by $[1+(T\omega)^2]^{-1}$. Thus the Abel-averaged escape is a monotone lower bound on the dephased return escape and converges to it. Its deficit is exactly the off-diagonal integral of that kernel. A finite-time truncation of the Abel integral omits at most the mass of its tail. For larger $R$, the sum of off-diagonal spectral coefficients can have either sign, so this argument gives neither inequality.

The CSV includes the M11 moment floor for $R=0$. Shifting $H$ by the origin potential leaves $\omega$ unchanged. Its spectral second moment at the origin is $4$, and its fourth is $36+\sum_{y\sim0}(v_y-v_0)^2$, from the norm of $(H-v_0)^2\delta_0$. The disorder-averaged spectral-pair moments are therefore $\mathbb E\omega^2=8$ and $\mathbb E\omega^4=168+4W^2/3$. Applying Cauchy–Schwarz on the event $\omega\ne0$ gives the rigorous escape floor $64/(168+4W^2/3)$. The code takes a downward decimal truncation of the rational value. The floors are 0.33802 at $W=4$, 0.25263 at $W=8$, 0.12565 at $W=16$. [M11 bounds](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M11_rigorous_bounds/REPORT.md)


**Numerical Abel floor.** The block of $H$ coupling the origin to its complement has norm $2$, the Euclidean norm of the four bonds from the origin. Consequently $|P_{\rm esc}'(t)|\le4\sqrt{P_{\rm esc}(t)[1-P_{\rm esc}(t)]}$, using Cauchy–Schwarz to average the state-wise estimate. The angle $\arcsin\sqrt{P_{\rm esc}(t)}$ is therefore $2$-Lipschitz. The conclusion at endpoint probabilities follows by integrating the derivative with the denominator regularized by adding a positive constant to both factors, then taking the constant to zero. I use the M01 lower endpoints through $t=8$ to bound the angle below on dyadic time cells, then integrate the resulting probability lower bound against the exponential kernel with ball arithmetic. The omitted integrand is nonnegative. Maximizing over the prescribed mean times uses the same simultaneous input event. The lower endpoints are 0.38851 at $W=4,T=1$, 0.30389 at $W=8,T=1$, 0.18421 at $W=16,T=1$. The union bound over 6 input rows gives failure probability at most 0.006 per disorder under the M01 sampling and arithmetic assumptions. [M01 reference](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/reference/reference.csv)

**Plateau estimates.** The tables quote ordinary Monte Carlo standard errors for finite-volume means, adding variances across independent groups and retaining the covariance of increments on the reused fields. For the headline ED uncertainty I add twice the sampling SE to the larger of the last two estimates of $\mathbb E|P_L-P_{L'}|$, each increased by two SEs. Absolute per-draw changes detect cancellations in the signed increment. This is a volume sensitivity indicator. Correlated finite boxes can share a bias, and a larger box can introduce a distant resonance absent from every sampled increment. To get a useful certified two-sided interval would require explicit spectral-correlation stability under changing the boundary, or a gap-weighted Abel remainder controlled uniformly in volume. Arithmetic for numerical samples is checked by comparison, without interval enclosures. The deterministic moment and probabilistic Abel floors give one-sided intervals.

**Scaling and time-fit uncertainty.** The scaling indicator adds the largest leave-one-calibration-width-out error of the primary model to the largest deviation from the primary prediction across length and energy-mixing variants. The weak-disorder headline also includes the measured size indicator of the comparison ED. Extrapolating the calibration residual assumes some continuity of model discrepancy across disorder. The time-fit envelope takes the union of each shape's conditional bootstrap interval. Local resampling uses whole disorder trajectories, with disjoint training and validation draws for the within-run forecasts. The reference bootstrap treats the quoted SEs as independent Gaussian errors because joint sample data are unavailable to this fit. Neither error estimate covers undetected bias from the box, a failed time dependence, or an unmodelled spectral component. Fitting time histories is distinct from bounding a running time average.

**Time stepping.** The Chebyshev propagator uses a Cauchy-contour Bessel tail with $z=(4+W/2)\Delta t$ and $\Delta t=8$. In exact arithmetic a step loses at most $2e^{z\sinh\mu-(K+1)\mu}/(1-e^{-\mu})$ in norm for any $\mu>0$. I choose $K$ so the floating-point evaluation of that analytic expression is below $2\times10^{-15}$. $W=4$ uses order 89, $W=8$ uses order 109, $W=16$ uses order 147. Measured norm drift was at most 1.21e-12. No floating-point enclosure is applied, and the large-time domain error has only a paired-box diagnostic. Using exact polynomial locality directly at the longest times would need boxes reaching a distance proportional to polynomial order.

## 4. Results

**Headline dephased values.** The ± column gives the method's absolute indicator in probability units.

| W | R | Plateau ± indicator | Method | Grade |
|---|---|---|---|---|
| 4 | 0 | 0.9961 ± 0.0083 | matched-box ED, L=36 | guess |
| 4 | 3 | 0.9030 ± 0.2511 | energy-mixed scaling | guess |
| 4 | 10 | 0.7629 ± 0.7808 | energy-mixed scaling | guess |
| 8 | 0 | 0.9418 ± 0.0114 | matched-box ED, L=56 | plausible |
| 8 | 3 | 0.6630 ± 0.0357 | matched-box ED, L=56 | plausible |
| 8 | 10 | 0.3049 ± 0.0602 | matched-box ED, L=56 | plausible |
| 16 | 0 | 0.6807 ± 0.0254 | matched-box ED, L=24 | plausible |
| 16 | 3 | 0.1392 ± 0.0271 | matched-box ED, L=24 | plausible |
| 16 | 10 | 0.0082 ± 0.0135 | matched-box ED, L=24 | plausible |

**Validation and matched ED.** The maximum plateau discrepancy against shared dense ED was 8.99e-15. The two independent tridiagonal solvers agreed on finite-time escape to 7.05e-14. The C Chebyshev propagator agreed with the spectral trajectory to 1.92e-13, and the free Bessel check was within 0.00e+00 in the evaluated grid. The entries at the first size are its mean and SE. Later entries are paired increments and their SEs. The absolute-increment diagnostic and all accumulated estimates are in the volume CSV.

| W | L low | L high | N | R = 0 | R = 3 | R = 10 |
|---|---|---|---|---|---|---|
| 16 | 0 | 12 | 320 | 0.68001 ± 0.00984 | 0.13717 ± 0.00557 | 0.00361 ± 0.00052 |
| 16 | 12 | 18 | 96 | -0.00036 ± 0.00123 | -0.00043 ± 0.00258 | 0.00170 ± 0.00145 |
| 16 | 18 | 24 | 32 | 0.00110 ± 0.00104 | 0.00251 ± 0.00223 | 0.00290 ± 0.00223 |
| 12 | 0 | 12 | 160 | 0.81924 ± 0.00830 | 0.29418 ± 0.00859 | 0.02144 ± 0.00177 |
| 12 | 12 | 18 | 40 | -0.00184 ± 0.00361 | 0.00184 ± 0.00788 | 0.01755 ± 0.00743 |
| 12 | 18 | 24 | 12 | -0.00002 ± 0.00083 | 0.00257 ± 0.00299 | 0.00119 ± 0.00604 |
| 12 | 24 | 30 | 4 | 0.00003 ± 0.00003 | 0.00156 ± 0.00136 | 0.00235 ± 0.00140 |
| 10 | 0 | 12 | 160 | 0.87756 ± 0.00722 | 0.42907 ± 0.00886 | 0.04634 ± 0.00184 |
| 10 | 12 | 20 | 36 | 0.00402 ± 0.00212 | 0.02509 ± 0.00790 | 0.06338 ± 0.00758 |
| 10 | 20 | 28 | 12 | -0.00075 ± 0.00113 | 0.00062 ± 0.00278 | 0.00755 ± 0.00260 |
| 10 | 28 | 36 | 4 | 0.00011 ± 0.00010 | 0.00053 ± 0.00035 | -0.00084 ± 0.00201 |
| 8 | 0 | 12 | 192 | 0.93123 ± 0.00431 | 0.59424 ± 0.00718 | 0.10087 ± 0.00243 |
| 8 | 12 | 20 | 40 | 0.00821 ± 0.00210 | 0.05357 ± 0.00588 | 0.16227 ± 0.00963 |
| 8 | 20 | 28 | 16 | 0.00158 ± 0.00143 | 0.01177 ± 0.00772 | 0.03283 ± 0.01356 |
| 8 | 28 | 36 | 8 | 0.00117 ± 0.00111 | 0.00676 ± 0.00555 | 0.01546 ± 0.01013 |
| 8 | 36 | 44 | 3 | -0.00064 ± 0.00027 | -0.00575 ± 0.00285 | -0.01144 ± 0.00354 |
| 8 | 44 | 52 | 3 | -0.00020 ± 0.00024 | -0.00132 ± 0.00197 | -0.00405 ± 0.00521 |
| 8 | 52 | 56 | 3 | 0.00047 ± 0.00033 | 0.00378 ± 0.00240 | 0.00897 ± 0.00538 |
| 4 | 0 | 12 | 80 | 0.98888 ± 0.00055 | 0.85445 ± 0.00248 | 0.24908 ± 0.00153 |
| 4 | 12 | 24 | 16 | 0.00599 ± 0.00045 | 0.08083 ± 0.00266 | 0.46623 ± 0.00482 |
| 4 | 24 | 36 | 5 | 0.00125 ± 0.00015 | 0.02092 ± 0.00161 | 0.10868 ± 0.00305 |

The final $W=8$ level includes 3 pairs. Its signed changes from $L=52$ to $L=56$ are $R=0$ 0.00047 ± 0.00033, $R=3$ 0.00378 ± 0.00240, $R=10$ 0.00897 ± 0.00538. The two-level absolute indicators are $R=0$ 0.0011, $R=3$ 0.0079, $R=10$ 0.0188. Small late means combined with a low number of pairs limit what can be inferred about the residual tail. The $W=4$ comparisons remain finite-box diagnostics even when late-time curves agree well across larger propagation domains.

**Calibration and blind spatial predictions.** The SEs here describe the finite-volume means. The last column is the maximum absolute size indicator over the calibration radii.

| W | Largest L | R = 0 | R = 3 | R = 10 | Max size indicator |
|---|---|---|---|---|---|
| 16 | 24 | 0.6807 ± 0.0100 | 0.1392 ± 0.0065 | 0.0082 ± 0.0027 | 0.0145 |
| 12 | 30 | 0.8174 ± 0.0091 | 0.3002 ± 0.0121 | 0.0425 ± 0.0098 | 0.0216 |
| 10 | 36 | 0.8809 ± 0.0076 | 0.4553 ± 0.0122 | 0.1164 ± 0.0085 | 0.0133 |

The length table shows the last strip width at band center, the DOS-geometric mean, the range across length prescriptions, and DOS weight in bins meeting the M12 saturation criteria $\lambda_{32}/32\le0.8$ and extrapolation spread at most a factor of $1.5$.

| W | λ₃₂(0) | λ₃₂(0)/32 | Geometric DOS ξ | Length-model spread | DOS weight in stable bins |
|---|---|---|---|---|---|
| 16 | 1.85 | 0.06 | 1.66 | 1.66–1.79 | 100.0% |
| 12 | 3.08 | 0.10 | 2.68 | 2.68–3.05 | 100.0% |
| 10 | 4.58 | 0.14 | 3.92 | 3.92–4.84 | 100.0% |
| 8 | 8.04 | 0.25 | 6.70 | 6.70–9.99 | 100.0% |
| 4 | 46.45 | 1.45 | 42.65 | 42.65–3347502.09 | 0.7% |

The scalar and energy-mixture leave-one-disorder-out RMS errors are 0.0260 and 0.0254. Their maximum validation errors are 0.0652 and 0.0679. The corresponding in-sample RMS errors are 0.0174 and 0.0170. The mixture errors below compare against independent finite-volume ED. At weaker disorder, even bounding the difference between that comparison value and the lattice plateau would require further information.

| W | R | Scalar prediction | Energy mixture ± indicator | ED L | Finite-box ED ± SE | Mixture − ED |
|---|---|---|---|---|---|---|
| 4 | 3 | 0.9098 | 0.9030 ± 0.1649 | 36 | 0.9562 ± 0.0040 | -0.0532 |
| 4 | 10 | 0.7722 | 0.7629 ± 0.3050 | 36 | 0.8240 ± 0.0059 | -0.0611 |
| 8 | 3 | 0.5979 | 0.5950 ± 0.1365 | 56 | 0.6630 ± 0.0139 | -0.0681 |
| 8 | 10 | 0.2451 | 0.2506 ± 0.1519 | 56 | 0.3049 ± 0.0207 | -0.0543 |

The comparison across length prescriptions was also fixed before inspecting the target ensembles. Its validation RMS is computed only on held-out calibration widths.

| Profile | Length prescription | Validation RMS | W=8 R=3 | W=8 R=10 | W=4 R=3 | W=4 R=10 |
|---|---|---|---|---|---|---|
| scalar | strip32 | 0.0260 | 0.5979 | 0.2451 | 0.9098 | 0.7722 |
| scalar | asinh12 | 0.0193 | 0.6225 | 0.2741 | 0.9869 | 0.9645 |
| scalar | asinh20 | 0.0178 | 0.6338 | 0.2880 | 1.0000 | 1.0000 |
| scalar | log1p12 | 0.0114 | 0.6487 | 0.3076 | 0.9916 | 0.9774 |
| scalar | log1p20 | 0.0113 | 0.6635 | 0.3273 | 1.0000 | 1.0000 |
| mixture | strip32 | 0.0254 | 0.5950 | 0.2506 | 0.9030 | 0.7629 |
| mixture | asinh12 | 0.0189 | 0.6185 | 0.2805 | 0.9687 | 0.9273 |
| mixture | asinh20 | 0.0175 | 0.6291 | 0.2949 | 0.9818 | 0.9601 |
| mixture | log1p12 | 0.0124 | 0.6435 | 0.3146 | 0.9753 | 0.9429 |
| mixture | log1p20 | 0.0122 | 0.6570 | 0.3346 | 0.9852 | 0.9672 |

The lowest calibration RMS belongs to scalar with log1p20 lengths. Its locked $W=8$ predictions miss the largest finite-box means by 0.0005 at $R=3$ and 0.0224 at $R=10$. The final $W=4,R=10$ finite-box change is 0.10868 ± 0.00305, with sampling SE, and the headline scaling indicator covers the entire probability range.

**What the time laws model.** A two-state resonant pair with coupling $J(r)\sim J_0e^{-r/\xi}$ and detuning $\varepsilon$ has splitting $\omega=(\varepsilon^2+4J^2)^{1/2}$. If one center is inside the box and one outside, its escape deficit relative to its own plateau is $2J^2\cos(\omega t)/\omega^2$. The pairs able to remain below a frequency cutoff $\Omega$ lie beyond $r_\Omega\sim\xi\log(J_0/\Omega)$. For a smooth detuning density, integrating the pair weight near zero gives a factor of order $J$. Integrating that factor against the shell volume $r^{d-1}dr$ beyond $r_\Omega$ gives an idealized near-zero spectral mass of order $\Omega\log^{d-1}(J_0/\Omega)$. A cruder count of the volume at the Mott scale gives a $\log^d(t)/t$ scale. Oscillatory Fourier cancellation can reduce the logarithmic power. For example, the cosine transform of a low-gap logarithm with smooth cutoff can give a $1/t$ leading term by integration by parts. These motivate fit shapes without fixing the asymptotic law of the signed box deficit. Klein, Lenoble and Müller, *On Mott's formula for the ac-conductivity in the Anderson model* (2007), prove an upper bound on the frequency-averaged conductivity of order $\omega^2\log^{d+2}(1/\omega)$ in the localization regime, compared with Mott's $d+1$ prediction. The conductivity uses current matrix elements and an energy window at the Fermi level. The return and box observables sum over the launch site's whole spectrum. [Klein–Lenoble–Müller](https://doi.org/10.4007/annals.2007.166.549) · [Ivanov, Skvortsov, Ostrovsky and Fominov, *Hybridization of wave functions in one-dimensional localization* (2012)](https://doi.org/10.1103/PhysRevB.85.035109)

In a diffusive approximation the central square retains an erf-squared fraction with scale $\sqrt{D(t)t}$. Expanding the weak-localization correction $D(t)\simeq D_0[1-\alpha\log(t/t_0)]$ while the correction is small gives a logarithmic correction to a $1/t$ diffusion law at fixed radius. I fit $\log(1+t)/t$ as a shape, since continuing the linearized $D(t)$ to arbitrary times would make it negative. The log-normal alternative is motivated by rare anomalously localized states in current relaxation and conductance, dynamics that involve coupling to external leads in the cited treatments. A direct derivation for this closed infinite model's escape probability is unavailable here. [Altshuler, Kravtsov and Lerner, *Current relaxation and mesoscopic fluctuations in disordered conductors* (1988)](https://jetp.ras.ru/cgi-bin/dn/e_067_04_0795.pdf) · [Muzykantskii and Khmelnitskii, *Nearly localized states in weakly disordered conductors* (1995)](https://doi.org/10.1103/PhysRevB.51.5480) · [Mirlin, *Statistics of energy levels and eigenfunctions in disordered systems* (2000)](https://doi.org/10.1016/S0370-1573(99)00091-5)

**Temporal holdouts.** Each form fits $P_\infty-Ah(t)$ with $A\ge0$ and $0\le P_\infty\le1$. The log-normal shape is $\exp[-\gamma(\log t)^2]$ with a fixed grid of rates. All forecasts in this table used only M01 data at $t=16,32,64$. The $t=256$ observations are M01 where present, and independent local holdout trajectories otherwise. M01's own confidence endpoints can be wider than its SEs. Their exact endpoints, the $t=128$ validation, and separate forecasts trained on local trajectories through the same cutoff are in the temporal CSV.

| W | R | 1/t | log²(t)/t | log(1+t)/t | Log-normal | Observed ± SE | Validation source | Max absolute miss |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0.99610 | 0.99744 | 0.99710 | 0.99615 | 0.99648 ± 0.00084 | own holdout L=112 | 0.00096 |
| 4 | 3 | 0.94453 | 0.95924 | 0.96235 | 0.94588 | 0.95065 ± 0.00408 | own holdout L=112 | 0.01170 |
| 4 | 10 | 0.70623 | 0.82845 | 0.77115 | 0.85272 | 0.82348 ± 0.00531 | own holdout L=112 | 0.11725 |
| 8 | 0 | 0.93795 | 0.94632 | 0.94058 | 0.93396 | 0.93516 ± 0.00735 | own holdout L=80 | 0.01116 |
| 8 | 3 | 0.61544 | 0.69819 | 0.64082 | 0.61807 | 0.65656 ± 0.01127 | own holdout L=80 | 0.04163 |
| 8 | 10 | 0.12616 | 0.19464 | 0.14595 | 0.24068 | 0.24848 ± 0.00763 | own holdout L=80 | 0.12232 |
| 16 | 0 | 0.70369 | 0.71972 | 0.70853 | 0.70431 | 0.68125 ± 0.01434 | M01 | 0.03847 |
| 16 | 3 | 0.14183 | 0.17362 | 0.15128 | 0.14311 | 0.12661 ± 0.00687 | M01 | 0.04700 |
| 16 | 10 | 0.00131 | 0.00211 | 0.00155 | 0.00264 | 0.00255 ± 0.00040 | M01 | 0.00124 |

The next fits use independent local training draws at $t=64,96,128,192,256$. Here the model range is the spread of the central fitted plateaux, and the envelope includes the conditional bootstrap intervals. The $t=1024$ column compares further predictions with the unused half of the trajectories. Each plateau from ED still has the volume uncertainty described above.

| W | R | Plateau model range | Model and bootstrap envelope | Finite-box ED ± SE | t = 1024 model range | t = 1024 holdout |
|---|---|---|---|---|---|---|
| 4 | 0 | 0.99774–0.99987 | 0.99627–1.00000 | 0.99612 ± 0.00073 | 0.99758–0.99852 | 0.99741 |
| 4 | 3 | 0.96902–0.98671 | 0.95856–1.00000 | 0.95619 ± 0.00397 | 0.96615–0.97591 | 0.96481 |
| 4 | 10 | 0.88909–0.98226 | 0.87996–0.99258 | 0.82399 ± 0.00590 | 0.87398–0.92549 | 0.90039 |
| 8 | 0 | 0.95060–0.96118 | 0.93992–0.99935 | 0.94182 ± 0.00513 | 0.95060–0.95767 | 0.94645 |
| 8 | 3 | 0.68015–0.71632 | 0.64397–0.79090 | 0.66305 ± 0.01389 | 0.67437–0.69449 | 0.67266 |
| 8 | 10 | 0.27592–0.41929 | 0.25729–0.64226 | 0.30491 ± 0.02071 | 0.26655–0.33469 | 0.31770 |
| 16 | 0 | 0.67142–0.67142 | 0.64549–0.72172 | 0.68075 ± 0.00997 | 0.67142–0.67142 | 0.72352 |
| 16 | 3 | 0.12962–0.13755 | 0.11760–0.18528 | 0.13925 ± 0.00653 | 0.12962–0.13508 | 0.14689 |
| 16 | 10 | 0.00349–0.01125 | 0.00234–0.01788 | 0.00821 ± 0.00271 | 0.00334–0.00572 | 0.00526 |

At $W=8,R=10$, fits through $t=256$ yield plateaux from 0.2759 to 0.4193. The largest-box ED estimate is 0.3049, and its finite-volume sensitivity indicator is 0.0188. The following plateaux use the longer M01 window where all of its times are available. They provide a separate check on the local training runs.

| W | R | 1/t | log²(t)/t | log(1+t)/t | Log-normal | Conditional envelope |
|---|---|---|---|---|---|---|
| 16 | 0 | 0.69058 | 0.69058 | 0.69058 | 0.69058 | 0.67795–0.72486 |
| 16 | 3 | 0.12757 | 0.12757 | 0.12757 | 0.12757 | 0.12008–0.15513 |
| 16 | 10 | 0.00279 | 0.00335 | 0.00299 | 0.00607 | 0.00197–0.00866 |

Using the headline ED indicator as a tolerance, the counts of fitted plateaux within that tolerance are as follows. $W=8$ has 1/4 at $R=0$, 3/4 at $R=3$, 3/4 at $R=10$. $W=16$ has 4/4 at $R=0$, 4/4 at $R=3$, 4/4 at $R=10$. Agreement at this resolution measures consistency with finite-box data.

**Direct temporal diagnostics.** $W=4$ uses $L=72,112$ with 80 draws, $W=8$ uses $L=48,80$ with 160 draws, $W=16$ uses $L=24,40$ with 320 draws. The changes $\Delta$ are larger minus smaller half-width estimates on identical disorder, with one SE.

| W | R | P(64) ± SE | P(256) ± SE | P(1024) ± SE | Δ(64) ± SE | Δ(256) ± SE | Δ(1024) ± SE |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 0.99411 ± 0.00076 | 0.99688 ± 0.00048 | 0.99758 ± 0.00046 | 0.00000 ± 0.00000 | 0.00000 ± 0.00001 | 0.00007 ± 0.00011 |
| 4 | 3 | 0.91902 ± 0.00289 | 0.95502 ± 0.00267 | 0.96849 ± 0.00273 | 0.00000 ± 0.00000 | 0.00000 ± 0.00001 | 0.00078 ± 0.00014 |
| 4 | 10 | 0.64592 ± 0.00331 | 0.82821 ± 0.00341 | 0.90458 ± 0.00341 | 0.00000 ± 0.00000 | 0.00002 ± 0.00002 | 0.00437 ± 0.00032 |
| 8 | 0 | 0.92784 ± 0.00638 | 0.94307 ± 0.00539 | 0.94946 ± 0.00535 | 0.00000 ± 0.00000 | 0.00000 ± 0.00000 | 0.00003 ± 0.00008 |
| 8 | 3 | 0.58608 ± 0.00836 | 0.65758 ± 0.00810 | 0.67520 ± 0.00800 | 0.00000 ± 0.00000 | 0.00000 ± 0.00000 | -0.00009 ± 0.00015 |
| 8 | 10 | 0.13402 ± 0.00360 | 0.24765 ± 0.00552 | 0.31366 ± 0.00645 | 0.00000 ± 0.00000 | 0.00000 ± 0.00001 | -0.00007 ± 0.00020 |
| 16 | 0 | 0.68508 ± 0.01225 | 0.68229 ± 0.01244 | 0.69969 ± 0.01245 | 0.00000 ± 0.00000 | 0.00000 ± 0.00000 | 0.00000 ± 0.00001 |
| 16 | 3 | 0.12936 ± 0.00591 | 0.13939 ± 0.00626 | 0.13979 ± 0.00629 | 0.00000 ± 0.00000 | 0.00000 ± 0.00000 | 0.00002 ± 0.00003 |
| 16 | 10 | 0.00128 ± 0.00020 | 0.00370 ± 0.00054 | 0.00530 ± 0.00081 | 0.00000 ± 0.00000 | 0.00000 ± 0.00000 | 0.00001 ± 0.00001 |

At $t=64$, the largest absolute discrepancy over the three radii between local propagation and M01 is 0.0048 at $W=4$, 0.0056 at $W=8$, 0.0147 at $W=16$.

The next table measures $P_L(\infty)-P_L(t)$ within the same realization from the largest ED draws, with paired SEs. A slope fit to central deficits whose magnitude approaches the paired SE does not resolve a decay law.

| W | R | t = 64 | t = 256 | t = 1024 | t = 4096 |
|---|---|---|---|---|---|
| 8 | 0 | -0.00458 ± 0.02026 | -0.01098 ± 0.01922 | -0.01484 ± 0.02087 | -0.00674 ± 0.03399 |
| 8 | 3 | 0.03862 ± 0.03751 | -0.05838 ± 0.00187 | 0.01651 ± 0.05192 | -0.00180 ± 0.02471 |
| 8 | 10 | 0.15602 ± 0.03593 | 0.05789 ± 0.01468 | 0.00575 ± 0.02527 | -0.00844 ± 0.01631 |
| 16 | 0 | -0.01667 ± 0.02599 | 0.03954 ± 0.02774 | 0.03917 ± 0.02021 | 0.01556 ± 0.02390 |
| 16 | 3 | 0.00837 ± 0.01134 | 0.00186 ± 0.00898 | 0.00281 ± 0.00590 | 0.01469 ± 0.00623 |
| 16 | 10 | 0.00940 ± 0.00671 | 0.00830 ± 0.00648 | 0.00311 ± 0.00212 | 0.00238 ± 0.00118 |

[Matched-size diagnostics](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M22_infinite_time/volume.csv) · [Temporal validation and uncertainty](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M22_infinite_time/temporal_fits.csv) · [Locked spatial predictions](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M22_infinite_time/data/scaling_locked.json) · [Diagnostic plots](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M22_infinite_time/diagnostics.png)

## 5. Complexity

For $n=(2L+1)^2$ sites, bandwidth $b=2L+1$ and $m=(2R_{\max}+1)^2$ recorded rows, Givens chasing takes $O(n^2(b+m))$ work and $O(n(b+m))$ working storage. Solving for all tridiagonal eigenvectors still requires an $n^2$ array. On large boxes MRRR has nominal quadratic work, with additional cost possible for difficult eigenvalue clusters. Applying the selected rows costs $O(mn^2)$. The smaller divide-and-conquer solver uses additional quadratic workspace. Adding further radii within the same recorded square costs only a radial reduction. Plateaux computed by ED have no cost in $t$. Variance-limited sampling scales approximately as $\epsilon^{-2}$, depending on the variance of each level, with no established volume scaling for target total error $\epsilon$.

| W | Largest L | Reduction (s) | Tridiagonal solve (s) | Backtransform (s) | All ED wall (s) | All ED CPU (s) |
|---|---|---|---|---|---|---|
| 16 | 24 | 5.53 | 1.99 | 0.69 | 684.9 | 610.7 |
| 12 | 30 | 12.93 | 5.67 | 1.61 | 421.1 | 371.1 |
| 10 | 36 | 13.60 | 6.78 | 1.19 | 526.5 | 516.7 |
| 8 | 56 | 59.42 | 26.96 | 2.72 | 1053.7 | 1053.1 |
| 4 | 36 | 5.67 | 4.21 | 0.74 | 98.4 | 98.3 |

At $W=8,L=56$ the tridiagonal eigenvector array alone holds a spectrum of 12769 sites and consumes 1.30 GB. Extrapolating the measured reduction as $L^5$ and the remaining large-box calculation as $L^4$ gives roughly 18.6 minutes per draw at $L=96$, with 11.1 GB for that array. Neither the per-run compute limit nor the memory budget accommodates such a calculation.

Using the empirical level variances $V_\ell$ and per-pair CPU costs $C_\ell$, ideal independent sample allocation gives a cost $\epsilon^{-2}(\sum_\ell\sqrt{V_\ell C_\ell})^2$ for a sampling SE of $\epsilon$. For $R=10$ and $\epsilon=0.001$, this extrapolates to 1.2 CPU hours at $W=16$ and 79.8 CPU hours at $W=8$. The allocation model controls neither volume bias nor missed rare-event variance.

At fixed propagation domain, time stepping takes $O(n(4+W/2)t)$ stencil work up to tail-order overhead, and linear storage. Its exact-locality counterpart would require area growing quadratically in $t$. $W=4$ took 159.1 s, $W=8$ took 389.8 s, $W=16$ took 318.3 s. Fixed-radius observation changes are cheap. The strip implementation reorthogonalizes a $2M\times M$ basis and has cubic work per QR step. The production stages used 60.8 CPU minutes and 63.5 elapsed minutes in aggregate, excluding pilots, analysis and orchestration. The run script sets one numerical thread and caps time and memory per invocation.

## 6. Trustable regime

The benchmark supports an empirical plateau estimate at strong disorder, with uncertainty best interpreted in absolute units, especially when $R=10$ escape is small. At $W=16,R=10$, the uncertainty indicator is 164.2% of the estimate. A plausible grade describes finite-box and sampling diagnostics that resolve the scale of the estimate. A guess grade denotes persistent volume effects or extrapolation across an unvalidated range of localization lengths. At $W=8$ the grade rule treats an absolute size indicator above $0.04$ as unresolved. At $W=4$ all headline values are guesses. The matched-volume results and the late-time holdouts give direct evidence of scale and trend, without certifying a lattice plateau or identifying a universal time law. The rigorous return floor applies to the dephased value at each tested disorder, with the endpoint given in the CSV.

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

Reproduce with [run.sh](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M22_infinite_time/run.sh). Split runs use the same fixed seeds and cache completed sample batches under the method directory.
