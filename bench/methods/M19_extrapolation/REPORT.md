# M19 · Short-time extrapolation of Anderson escape

## 1. Method in one paragraph

I train on disorder-averaged trajectories through $T=1, 2, 4, 8$ and continue the translation-covariant channel with transfer tensors. One projection keeps site populations, and the other adds the imaginary nearest-neighbor bond coherences. Linear prediction and matrix pencil fit the time increments of each box escape separately. A complementary calculation uses the exact short-time series from M04 for rational Padé in time, conformally mapped Borel–Laplace continuation, and positive Gauss quadrature of the return spectrum via its Stieltjes Padé transform. All predictions are saved before the reference is loaded.

- Javier Cerrillo and Jianshu Cao, *Non-Markovian dynamical maps: numerical processing of open quantum trajectories* (2014). [Physical Review Letters](https://pubmed.ncbi.nlm.nih.gov/24702332/)
- Thomas Barthel, Ulrich Schollwöck and Steven R. White, *Spectral functions in one-dimensional quantum systems at finite temperature* (2009). [arXiv](https://arxiv.org/abs/0901.2342)
- Yingbo Hua and Tapan K. Sarkar, *Matrix pencil method for estimating parameters of exponentially damped/undamped sinusoids in noise* (1990). [IEEE paper](https://escholarship.org/uc/item/2n45r2z5)

## 2. What is computed exactly and what is approximated

Training uses sampling from the shared uniform-disorder implementation, a Chebyshev stencil on a square of half-width 45, and a time step of 0.25. Each draw holds its potential fixed throughout the trajectory. The numerical Chebyshev orders range from 70 to 143. The displacement kernel retains anchors to half-width 27. The two initial site waves are reused to sample populations and the projected channel, including positive-axis imaginary bonds. The map averages over square symmetries and uses reciprocity from real symmetric Hamiltonians. Conjugation followed by the bipartite sign transformation and the disorder sign symmetry preserve the sector containing these coordinates and the diagonal initial state.

For each momentum, set Γ₀ = I and extract Tₙ = Γₙ − Σⱼ₌₁ⁿ⁻¹ TⱼΓₙ₋ⱼ. Beyond the training endpoint use the same convolution with all lags above the cutoff set to zero. The Fourier sum uses a 256×256 grid with fourfold reflection reduction, checked against 128×128, and reproduces the observed startup trace. I retain signed raw forecasts. Scalar fits use autoregression with singular-value ridge regularization or a low-rank Hankel pencil on the increments. Order is chosen by withholding the final quarter of the increments within each training window, then refitting the chosen order on that window. Signal poles are capped at modulus 0.9995 before integration of the predicted increments. The discrete-time Nyquist frequency is 12.6. The spectral difference bound exceeds it at $W=8,16$. The fits predict only times on the sampled time grid.

Time Padé factors the leading power in s=t² and uses the highest available near-balanced rational order. The two spectrum-based fits use normalized moments of x=ω²/Ω² with Ω=8+W. At the origin the measure is positive. Its Stieltjes Padé quadrature replaces it with a finite set of point frequencies. The conformal Borel–Laplace method expands B(z)=∫(1+Ω²zx)⁻¹ dμ(x) after substituting Ω²z=4w/(1−w)². Inverting B(1/s²)/s uses the functions gₙ(t)=2n∫₀^{Ωt}J₂ₙ(u) du/u for positive n, with constant term one. The measure for an extended box can be signed. It comes from spectral amplitude measures at each site and has total variation at most the number of sites in the box.

The independent clean wave and box checks differ by 3.9e-16 and 1.9e-15. The matched-disorder comparison with the shared Chebyshev implementation differs by 8.9e-16. The clean analytic check on all bond-channel entries differs by 3.3e-16. After Fourier phase changes the largest discarded imaginary part is 1.2e-10. The Laplace Padé moment residual is at most 4.2e-81, and the short clean conformal check differs by 5.9e-16.

## 3. Error control

In exact arithmetic, embed a systematic input as a disorder-independent vector in the disorder direct integral of Hilbert–Schmidt operators. A time step is a unitary A on this space. With P projecting on the chosen disorder-independent output space and Q=I−P, the renewal tensors are PA(QA)ʲ⁻¹P. An exact zero tail would give an exact forecast given exact startup data. More generally, if the retained kernels and startup are exact, the difference at step n is the convolution of the exact maps with the omitted forcing, which is the sum of omitted tensors applied to the predicted past. Each exact map is a contraction in the momentum fiber. Thus the cumulative norm of the omitted forcing bounds the state error. Orthogonality also gives Σⱼ ‖Tⱼu‖² ≤ ‖u‖². The next-step proxy inserts sampled tensors into this energy budget and integrates its square-root remainder against the absolute box weight. It is an upper-bound formula in the ideal calculation. The sampled substitution and Fourier quadrature make the table entries diagnostics.

The Hermitian part of the tilted generator bounds the norm of the propagation conjugated by exp(sX) by exp(2t sinh(s)) for either coordinate X. Summing over the four boundary faces in Duhamel gives 4t exp(2t sinh(s) − (L−1)s) for the training wave norm difference on the square, at most 2.5e-13 through the training endpoint before floating-point error. The Chebyshev contour tail is at most 9.2e-14 in the same arithmetic. These training controls leave open the finite-memory bias and noise propagation. The tensor, scalar and Padé CSV entries have empty interval fields.

The conformal series gives a deterministic interval at short times. Its nth coefficient for spectral point x is −4x Uₙ₋₁(1−2x), bounded in magnitude by 4nx. The integrated Bessel function obeys |gₙ(t)| ≤ (Ωt/2)²ⁿ/(2n)!. This majorant permits termwise Laplace transformation for real s>Ω/2. Uniqueness of the transform identifies the resulting locally uniformly convergent time series with the in-box probability. The error estimate uses the exact first moment for the positive origin measure and the box volume for signed measures. The majorant has decreasing consecutive ratios beginning at (Ωt/2)²/[2n(2n+1)], which gives a geometric tail enclosure where the ratio is below one. Arb encloses each integrated Bessel function via a generalized hypergeometric function, the tail and the outward endpoints. The physical range tightens the interval. Beyond this bound's useful regime, the numerical inverse yields a point estimate. All certificates concern finite time.

## 4. Results

Errors use the production reference mean. Across the forecast cells the largest reference SE is 0.0096 and the largest reported interval half-width is 0.082. Benchmark errors near the target should be read with that uncertainty.

Training sample diagnostics. The split forecast change is the largest absolute difference between independent half-batch forecasts at $T=8$ across methods, times and boxes. The worst training standard error is 0.0013.

| W | Draws | Chebyshev K | Training wall s | Largest training SE | Largest crop mass deficit | Largest split forecast change |
|---|---|---|---|---|---|---|
| 1 | 32768 | 70 | 283.3 | 5.4e-05 | 1.5e-10 | 0.002 |
| 2 | 32768 | 76 | 662.4 | 0.00013 | 8e-11 | 0.0074 |
| 4 | 16384 | 86 | 401.6 | 0.00039 | 8.4e-12 | 0.0025 |
| 8 | 24576 | 105 | 521.3 | 0.00068 | 1e-14 | 0.094 |
| 16 | 24576 | 143 | 397.4 | 0.0013 | 5.8e-15 | 0.11 |

Representative true forecasts for $T=8$ and $R=3$.

| W | t | Reference | Reference SE | Population tensors | Coherence tensors | Linear prediction | Matrix pencil |
|---|---|---|---|---|---|---|---|
| 1 | 16 | 0.98212 | 5.3e-05 | 0.98243 | 0.98445 | 0.9573 | 1.0088 |
| 1 | 64 | 0.99558 | 4.6e-05 | 0.99509 | 0.99805 | 0.95727 | 1.0095 |
| 2 | 16 | 0.94755 | 0.00016 | 0.96068 | 0.95757 | 0.90087 | 0.90893 |
| 2 | 64 | 0.98310 | 0.0002 | 0.99077 | 0.99149 | 0.90088 | 0.90895 |
| 4 | 16 | 0.82504 | 0.00055 | 0.86002 | 0.85828 | 0.8234 | 0.7719 |
| 4 | 64 | 0.92270 | 0.00081 | 0.96774 | 0.96696 | 0.85617 | 0.77437 |
| 8 | 16 | 0.45945 | 0.0016 | 0.50621 | 0.53086 | 0.42896 | 0.43046 |
| 8 | 64 | 0.59137 | 0.0035 | 0.83874 | 0.85675 | 0.44496 | 0.51455 |
| 16 | 16 | 0.08946 | 0.0013 | 0.10005 | 0.1127 | 0.087318 | 0.084781 |
| 16 | 64 | 0.13339 | 0.0047 | 0.30432 | 0.39538 | 0.098739 | 0.092875 |

Every genuine future cell at $T=8$, pooled across radii and disorders.

| Method | Median / max error | Within 0.01 | Cells | Outside physical range |
|---|---|---|---|---|
| Population tensors | 0.016 / 0.25 | 18 | 45 | 0 |
| Coherence tensors | 0.014 / 0.27 | 20 | 45 | 0 |
| Linear prediction | 0.03 / 6 | 14 | 45 | 7 |
| Matrix pencil | 0.027 / 4 | 17 | 45 | 8 |

At $R=0$, all four trajectory methods stay within 0.01 through $t=64$ for $W=1, 2, 4$ with $T=8$. The largest error in that subset is 0.0091. The large-radius transitions are much harder to continue.

Absolute error by horizon factor $t/T$ and disorder regime. Each cell gives median / maximum. weak uses $W=1,2$, mid uses $W=4$, strong uses $W=8,16$.

| Method | Disorder | (1, 2] | (2, 4] | (4, 8] | (8, inf] |
|---|---|---|---|---|---|
| Population tensors | weak | 0.0067 / 0.15 | 0.0098 / 0.37 | 0.01 / 0.59 | 0.016 / 0.59 |
| Population tensors | mid | 0.01 / 0.06 | 0.029 / 0.079 | 0.036 / 0.096 | 0.03 / 0.11 |
| Population tensors | strong | 0.0087 / 0.17 | 0.057 / 0.28 | 0.13 / 0.29 | 0.28 / 0.7 |
| Coherence tensors | weak | 0.0022 / 0.029 | 0.012 / 0.17 | 0.013 / 0.2 | 0.0086 / 0.19 |
| Coherence tensors | mid | 0.0067 / 0.033 | 0.018 / 0.052 | 0.043 / 0.091 | 0.049 / 0.12 |
| Coherence tensors | strong | 0.0071 / 0.16 | 0.065 / 0.27 | 0.14 / 0.29 | 0.29 / 0.67 |
| Linear prediction | weak | 0.095 / 0.8 | 0.31 / 2.5 | 0.58 / 6 | 0.54 / 2.8 |
| Linear prediction | mid | 0.047 / 0.5 | 0.14 / 0.59 | 0.23 / 1.3 | 0.47 / 0.83 |
| Linear prediction | strong | 0.013 / 0.17 | 0.028 / 0.29 | 0.061 / 0.88 | 0.096 / 4.9 |
| Matrix pencil | weak | 0.11 / 1.1 | 0.41 / 3.2 | 0.67 / 7.9 | 0.84 / 16 |
| Matrix pencil | mid | 0.07 / 0.64 | 0.092 / 0.59 | 0.23 / 0.75 | 0.56 / 5.1 |
| Matrix pencil | strong | 0.012 / 0.22 | 0.032 / 0.39 | 0.051 / 1.1 | 0.096 / 2.7 |

![Median error versus prediction horizon](horizon.png)

The in-range tensor forecasts have maximum mesh sensitivity 0.0016. 0/528 change by more than 0.01. The maximum across all tensor forecasts is 0.0016. The largest physical range violation has estimate 17 for Matrix pencil at $W=1$, $R=3$, $T=4$, $t=64$. For the noise-free clean check at $T=8$ the population and bond forecasts have maximum out-of-window errors 0.057 and 0.046 on the same core times.

Series continuations by target time band. Short includes times through 1, intermediate reaches 16, and long starts at 32. Each error cell gives median / maximum.

| Series method | Disorder | Short | Intermediate | Long | Out-of-range cells |
|---|---|---|---|---|---|
| Time Padé | weak | 4.9e-10 / 0.00013 | 0.47 / 5.3e+04 | 1 / 6.3e+10 | 18 |
| Time Padé | mid | 7.8e-10 / 0.00044 | 0.54 / 5.8e+03 | 0.94 / 6.6e+09 | 7 |
| Time Padé | strong | 8.6e-09 / 0.015 | 0.11 / 1.4e+02 | 0.8 / 1.5e+08 | 13 |
| Laplace Padé | weak | 2.8e-05 / 0.00013 | 0.21 / 0.75 | 0.26 / 0.6 | 6 |
| Laplace Padé | mid | 0.00015 / 0.00044 | 0.19 / 0.25 | 0.46 / 0.68 | 2 |
| Laplace Padé | strong | 0.00018 / 0.00062 | 0.5 / 0.95 | 0.5 / 1 | 7 |
| Conformal Borel | weak | 4.9e-10 / 0.00013 | 0.01 / 0.87 | 0.37 / 0.97 | 0 |
| Conformal Borel | mid | 7.8e-10 / 0.00044 | 0.032 / 0.65 | 0.57 / 0.75 | 0 |
| Conformal Borel | strong | 7.7e-09 / 0.0087 | 0.024 / 0.44 | 0.073 / 0.57 | 0 |

The conformal method provides 44 nontrivial grid intervals. 38 have width at most 0.001. The reference sample means fall outside 28 of the conformal intervals, and 44 of the conformal intervals overlap the corresponding reference confidence intervals.

The continuous column rounds down the crossing of the monotone analytic width budget before clipping or numerical evaluation.

| W | R | Last t, width ≤ 0.001 | Last t, width ≤ 0.02 | Last nontrivial t | Width there | Continuous width budget ≤ 0.001 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 2 | 0.73 | 1.482695 |
| 1 | 3 | 1 | 1 | 1 | 3.73e-05 | 1.146330 |
| 1 | 10 | 1 | 2 | 2 | 0.00205 | 1.923453 |
| 2 | 0 | 1 | 1 | 1 | 7.7e-07 | 1.346114 |
| 2 | 3 | 1 | 1 | 1 | 0.000472 | 1.031697 |
| 2 | 10 | 1 | 1 | 2 | 0.0923 | 1.731108 |
| 4 | 0 | 1 | 1 | 1 | 4.33e-05 | 1.138817 |
| 4 | 3 | 0.5 | 0.5 | 1 | 0.0232 | 0.859747 |
| 4 | 10 | 1 | 1 | 1 | 9.05e-10 | 1.442590 |
| 8 | 0 | 0.5 | 0.5 | 1 | 0.0256 | 0.874686 |
| 8 | 3 | 0.5 | 0.5 | 0.5 | 2.19e-06 | 0.644810 |
| 8 | 10 | 1 | 1 | 1 | 2.91e-05 | 1.081942 |
| 16 | 0 | 0.5 | 0.5 | 0.5 | 1.08e-05 | 0.603008 |
| 16 | 3 | 0.25 | 0.5 | 0.5 | 0.0191 | 0.429873 |
| 16 | 10 | 0.5 | 0.5 | 0.5 | 9.05e-10 | 0.721295 |

Indicator checks on genuine future cells and uncertified series cells. A small change is at most 0.01. A large miss exceeds that absolute error against the reference. The training-window indicator compares the same method to the preceding window, and the order indicator compares to the runner-up or the lower series order. Split uses half-to-half forecasts.

| Method | Indicator | Cells | Spearman ρ | Large misses among small changes | Large misses flagged |
|---|---|---|---|---|---|
| Population tensors | train | 180 | 0.69 | 22/75 | 89/111 |
| Coherence tensors | train | 180 | 0.68 | 44/104 | 63/107 |
| Population tensors | split | 270 | 0.68 | 169/269 | 1/170 |
| Coherence tensors | split | 270 | 0.65 | 159/269 | 1/160 |
| Linear prediction | order | 270 | 0.54 | 77/131 | 134/211 |
| Matrix pencil | order | 270 | 0.54 | 84/137 | 128/212 |
| Time Padé | order | 135 | 0.91 | 17/75 | 59/76 |
| Laplace Padé | order | 45 | 0.83 | 0/14 | 26/26 |
| Conformal Borel | order | 91 | 0.36 | 25/44 | 37/62 |

The lag entries give RMS Frobenius norms over momentum without dividing by the block dimension. Last-lag split is half the RMS difference between independently extracted kernels. The last-lag maximum is over momentum in the pooled fit. The stationary residual is the smallest singular value of I−ΣⱼTⱼ(q) at q=(π/4,0) and the full training depth.

| W | Projection | lag 0.25 | lag 1 | lag 2 | lag 4 | lag 6 | lag 8 | Last-lag split/2 | Last-lag max | Next-step ceiling proxy at R=0 | Stationary residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Population tensors | 0.78 | 0.063 | 0.021 | 0.011 | 0.0053 | 0.0041 | 0 | 0.009 | 0.52 | 0.32 |
| 0 | Coherence tensors | 1.6 | 0.063 | 0.024 | 0.0077 | 0.0049 | 0.0029 | 0 | 0.0067 | 0.18 | 0.19 |
| 1 | Population tensors | 0.78 | 0.06 | 0.02 | 0.0089 | 0.0044 | 0.0028 | 8.1e-06 | 0.0068 | 0.52 | 0.31 |
| 1 | Coherence tensors | 1.6 | 0.06 | 0.022 | 0.0062 | 0.0036 | 0.0019 | 5.2e-05 | 0.0044 | 0.18 | 0.18 |
| 2 | Population tensors | 0.78 | 0.054 | 0.018 | 0.0056 | 0.0024 | 0.0013 | 1.3e-05 | 0.004 | 0.52 | 0.27 |
| 2 | Coherence tensors | 1.5 | 0.055 | 0.018 | 0.0039 | 0.0017 | 0.00094 | 0.00012 | 0.0037 | 0.19 | 0.17 |
| 4 | Population tensors | 0.79 | 0.036 | 0.011 | 0.003 | 0.002 | 0.0016 | 3.7e-05 | 0.0022 | 0.54 | 0.17 |
| 4 | Coherence tensors | 1.5 | 0.047 | 0.012 | 0.0038 | 0.0029 | 0.0022 | 0.00032 | 0.0034 | 0.21 | 0.13 |
| 8 | Population tensors | 0.79 | 0.02 | 0.017 | 0.0083 | 0.0056 | 0.0037 | 6.7e-05 | 0.0046 | 0.55 | 0.045 |
| 8 | Coherence tensors | 1.3 | 0.09 | 0.022 | 0.017 | 0.013 | 0.011 | 0.00072 | 0.012 | 0.27 | 0.05 |
| 16 | Population tensors | 0.82 | 0.023 | 0.031 | 0.00064 | 0.0045 | 0.0006 | 0.00082 | 0.001 | 0.54 | 0.0056 |
| 16 | Coherence tensors | 1 | 0.079 | 0.073 | 0.022 | 0.023 | 0.014 | 0.0042 | 0.018 | 0.39 | 0.0085 |

At lag 8, the pooled RMS norms span 0.0006 to 0.014 and range from 0.73 to 3.4e+02 times the split-based noise diagnostic. The measured decay and the next-step ceiling leave the safe truncation depth undetermined. The clean case already has lag-8 RMS norms of 0.0041 and 0.0029. Projecting away coherent motion generates memory even in this exactly unitary case.

Largest tensor forecast absolute error on held-out training times through $t=8$. The clean row uses the same held-out times.

| W | Projection | T=1 | T=2 | T=4 |
|---|---|---|---|---|
| 0 | Population tensors | 0.72 | 0.47 | 0.15 |
| 0 | Coherence tensors | 0.31 | 0.14 | 0.048 |
| 1 | Population tensors | 0.6 | 0.38 | 0.11 |
| 1 | Coherence tensors | 0.2 | 0.085 | 0.029 |
| 2 | Population tensors | 0.37 | 0.21 | 0.051 |
| 2 | Coherence tensors | 0.11 | 0.041 | 0.0089 |
| 4 | Population tensors | 0.099 | 0.044 | 0.038 |
| 4 | Coherence tensors | 0.06 | 0.05 | 0.024 |
| 8 | Population tensors | 0.18 | 0.12 | 0.052 |
| 8 | Coherence tensors | 0.16 | 0.098 | 0.06 |
| 16 | Population tensors | 0.3 | 0.22 | 0.025 |
| 16 | Coherence tensors | 0.3 | 0.24 | 0.1 |

For a stationary nonzero mode, the finite-memory continuation needs an eigenvalue at one in the sum of its tensors. Static disorder can retain a zero-frequency component of the exact return spectrum. This is compatible with individually decaying tensors because the stationary condition constrains their sum. The finite-box diagonal ensemble illustrates the plateau at strong disorder. These are sample means with one standard error, and the paired size change uses the same 48 disorder fields per $W$. Their finite-volume bias against the infinite system is unknown.

| W | R | ED L=12 | ED L=16 | Paired size change | Reference change t=32 to 64 |
|---|---|---|---|---|---|
| 8 | 0 | 0.9364 | 0.9440 ± 0.0045 | 0.00764 ± 0.0021 | 0.00299 |
| 8 | 3 | 0.5865 | 0.6292 ± 0.013 | 0.0427 ± 0.0058 | 0.0539 |
| 8 | 10 | 0.0985 | 0.2123 ± 0.0075 | 0.114 ± 0.0063 | 0.0618 |
| 16 | 0 | 0.6779 | 0.6783 ± 0.026 | 0.00047 ± 0.00046 | 0.00966 |
| 16 | 3 | 0.1228 | 0.1241 ± 0.013 | 0.00128 ± 0.0019 | 0.0167 |
| 16 | 10 | 0.0037 | 0.0040 ± 0.001 | 0.000292 ± 0.0013 | 0.000858 |

## 5. Complexity

For N fields, a fixed number of seeded waves, square side L, crop side C, m training times and Chebyshev degree K, training uses O(NK[L²+mC²]) work. For fixed propagation error K grows roughly with (4+W/2)T and the spatial extent must grow with hopping time. Tighter tolerances raise the order and padding. Training standard errors scale as N⁻¹ᐟ² at fixed variance. At fixed W, radius count and time spacing, increasing the training span grows both the stencil degree and its covered area. All radii use the same waves. On an M×M Fourier mesh with block dimension d, kernel extraction costs O(M²d³k²) and prediction costs O(M²d²kn) for memory depth k and n forecast steps. The Fourier readout adds one weight per box. Mesh size, usable memory depth and statistical amplification govern the extrapolation error.

Training took 2265.9 single-thread wall seconds summed across $W$. Measured kernel time per method/window, sharing extraction and excluding the diagnostic reruns, ranges from 0.237 to 3.89 seconds. Scalar fitting and forecast over all radii per method/window ranges from 0.00121 to 0.0811 seconds. Scalar order selection uses small SVDs with at most cubic cost in the sample count, then a linear-in-horizon evaluation at fixed order. With exact moments supplied, rational fit cost is dominated by polynomial-degree linear algebra and coefficient bit growth. Doubling the horizon at fixed memory and mesh approximately doubles recurrence work. Doubling both mesh side and horizon would multiply it by eight. These work estimates concern the numerical recurrence alone.

## 6. Trustable regime

For each method and training window, the table gives the longest consecutive prefix of unseen core times with absolute error at most 0.01 at every radius and disorder in that group. A multiplier of one means the first unseen time fails. The largest time tested is 64. These are retrospective accuracy windows on the given grid. The conformal intervals in the previous section are the deterministic results.

| Method | Disorder | T=1 | T=2 | T=4 | T=8 |
|---|---|---|---|---|---|
| Population tensors | weak | 1× | 1× | 1× | 1× |
| Population tensors | mid | 1× | 1× | 1× | 1× |
| Population tensors | strong | 1× | 1× | 1× | 1× |
| Coherence tensors | weak | 2× | 1× | 1× | 1× |
| Coherence tensors | mid | 1× | 1× | 1× | 1× |
| Coherence tensors | strong | 1× | 1× | 1× | 1× |
| Linear prediction | weak | 1× | 1× | 1× | 1× |
| Linear prediction | mid | 1× | 1× | 1× | 1× |
| Linear prediction | strong | 1× | 1× | 1× | 1× |
| Matrix pencil | weak | 1× | 1× | 1× | 1× |
| Matrix pencil | mid | 1× | 1× | 1× | 1× |
| Matrix pencil | strong | 1× | 1× | 1× | 1× |

At $W=16$ alone, the full-window horizon factors are 1× for population tensors, 1× for coherence tensors, 1× for linear prediction, 2× for matrix pencil.

The same prefix criterion applied separately to each radius with $T=8$.

| W | R | Population tensors | Coherence tensors | Linear prediction | Matrix pencil |
|---|---|---|---|---|---|
| 1 | 0 | 8× | 8× | 8× | 8× |
| 1 | 3 | 8× | 8× | 1× | 1× |
| 1 | 10 | 1× | 2× | 1× | 1× |
| 2 | 0 | 8× | 8× | 8× | 8× |
| 2 | 3 | 1× | 1× | 1× | 1× |
| 2 | 10 | 1× | 2× | 1× | 1× |
| 4 | 0 | 8× | 8× | 8× | 8× |
| 4 | 3 | 1× | 1× | 2× | 1× |
| 4 | 10 | 2× | 2× | 1× | 1× |
| 8 | 0 | 1× | 1× | 1× | 8× |
| 8 | 3 | 1× | 1× | 1× | 1× |
| 8 | 10 | 2× | 2× | 1× | 1× |
| 16 | 0 | 1× | 1× | 1× | 2× |
| 16 | 3 | 1× | 1× | 2× | 2× |
| 16 | 10 | 8× | 8× | 8× | 8× |

## 7. Strengths / weaknesses / failure modes

- The tensor experiment directly tests whether nearest-neighbor coherences reduce the memory burden. The conserved population mode can coexist with instabilities at other Fourier vectors.
- A small measured tensor at the last lag gives limited information about its future accumulation. Independent extraction checks distinguish late memory from its sample variability.
- Scalar stabilization controls individual pole growth. Order dependence and inaccurate mode weights can still give incorrect plateaus, especially before the box has appreciable escape.
- Time Padé can have poles and excess numerator degree after the leading power is restored. Laplace Padé can preserve physical range and still sustain spurious oscillations from placing spectral weight at discrete frequencies. Conformal continuation has a usable short-time certificate and loses it as the frequency-time product increases. Its basis functions all tend to one, so its long-time plateau is determined by the finite coefficient sum.

## 8. Generalisation

Transfer tensors can handle other linear observables by enlarging the input and measured output bases, with the projected-channel construction remaining exact if the entire memory is kept. Other lattices change the displacement transform and the bond basis. Scalar continuation requires evenly spaced training values and can be adapted to other observables. The conformal certificate uses bounded spectral differences and a measure with controlled variation. In an interacting many-body system, the channel representation and global spectral width can become prohibitive. A local spectral bound or a smaller observable algebra would be needed to retain similar costs.

## 9. Open ideas

Speculation. Estimate a stationary spectral atom separately, then extrapolate an increment signal constrained by that atom and by a positive continuum where positivity applies. For the tensor route, a constrained model could use the contraction and energy budget of the unitary realization to force stable recurrences while fitting longer displacements. A moment optimization that puts upper and lower polynomial envelopes around cosine would quantify the ambiguity left by the same short-time data.
