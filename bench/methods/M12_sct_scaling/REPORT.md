# M12 — Self-consistent theory, scaling, and transfer matrices

## 1. Method in one paragraph

For a particle initially at the origin, I used the self-consistent Born approximation (SCBA) for the lattice density of states and bare transport, then solved the Vollhardt–Wölfle self-consistency equation at complex Laplace frequencies. I integrated the resulting probability kernel over the square box and inverted it in time. Its low-frequency pole gives a stationary lattice profile. Independently, I calculated long-strip Lyapunov exponents with the actual uniform potential, tested finite-width scaling, and used the lengths from strips that approach saturation to calibrate the stationary kernel. The one-parameter scaling logarithm identifies where interference is predicted to become large.

- D. Vollhardt and P. Wölfle, *Anderson Localization in d ≤ 2 Dimensions: A Self-Consistent Diagrammatic Theory* (1980), and *Self-Consistent Theory of Anderson Localization* (1992). [PRL](https://doi.org/10.1103/PhysRevLett.45.842), [1992 review](https://publikationen.bibliothek.kit.edu/141792).
- E. Abrahams, P. W. Anderson, D. C. Licciardello, and T. V. Ramakrishnan, *Scaling Theory of Localization: Absence of Quantum Diffusion in Two Dimensions* (1979). [PRL](https://doi.org/10.1103/PhysRevLett.42.673).
- A. MacKinnon and B. Kramer, *One-Parameter Scaling of Localization Length and Conductance in Disordered Systems* (1981) and *The scaling theory of electrons in disordered solids: Additional numerical results* (1983). [PRL](https://doi.org/10.1103/PhysRevLett.47.1546), [Z. Phys. B](https://doi.org/10.1007/BF01578242).
- S. E. Skipetrov, A. Minguzzi, B. A. van Tiggelen, and B. Shapiro, *Anderson localization of a Bose-Einstein condensate in a 3D random potential* (2008), and R. C. Kuhn, O. Sigwarth, C. Miniatura, D. Delande, and C. A. Müller, *Coherent matter wave transport in speckle potentials* (2007). The first uses SCT for expansion in three dimensions. The second develops microscopic transport inputs for speckle. [Skipetrov et al.](https://arxiv.org/abs/0801.3631), [Kuhn et al.](https://doi.org/10.1088/1367-2630/9/6/161).
- C. A. Müller and D. Delande, *Disorder and interference: localization phenomena* (2010 preprint, 2011 chapter), and B. Shapiro, *Cold atoms in the presence of disorder* (2012). [Müller and Delande](https://academic.oup.com/book/6426/chapter-abstract/150271091), [Shapiro](https://doi.org/10.1088/1751-8113/45/14/143001).
- J. Abate and W. Whitt, *The Fourier-series method for inverting transforms of probability distributions* (1992). [Queueing Systems](https://www.columbia.edu/~ww2040/FourierSeries1992.pdf).

## 2. What is computed exactly and what is approximated

**Single-particle inputs.** Write `z=E-Σ(E)` on the upper-half-plane branch. I solved `Σ=(W²/12)g(z)`, where `g(z)` is the exact clean square-lattice diagonal resolvent. This SCBA equation retains the uniform law's variance and discards higher cumulants and crossing diagrams. The input DOS is `ν=-Im g(z)/π`, the lifetime is `τ=1/(2 Im z)`, and the SCBA transport bubble is

```text
D₀(E) = (πν)⁻¹ ∫BZ d²k/(2π)² vₓ(k)² [Im (z-εk)⁻¹]²,
ℓ = √(2D₀τ),  εk = -2(cos kₓ + cos kᵧ),  vₓ = 2 sin kₓ.
```

The current-weighted clean DOS obeys `Φ′(ε)=-ερclean(ε)/2` by integration by parts in the Brillouin zone and square symmetry. I used its elliptic-integral expression and integrated in `atan((ε-Re z)/Im z)` to resolve the Lorentzian. The local spectral weight for initial A is the DOS by translation invariance after disorder averaging. Here it is approximated by the normalized SCBA DOS on its own support, so real spectral tails missing from SCBA are also missing from the result. Particle-hole symmetry halves the energy integral.

**Interference and time.** Put `λ(q)=4-2cos(qₓ)-2cos(qᵧ)` and `y=s/D(s)`, where `s=-iω` with positive real part for the inversion. I solved

```text
s = y [D₀ - I(y)/(πν)],
I(y) = ∫₀^λc ρλ(λ)/(y+λ) dλ,
λc = min(2, (c/ℓ)²),  c = 1 (baseline), ½, or 2.
```

Here `ρλ` is the exact square-lattice Laplacian DOS. I integrated its constant term `1/(4π)` analytically. The cutoff and the scalar `D(s)` are modeling choices. The cutoff applies to the interference integral. For the observable I extended the same pole to every external lattice momentum; this fixes normalization and defines the on-site prediction, while exposing it to uncontrolled ultraviolet error. The transformed in-box probability is the DOS average of `s⁻¹∫BZ D_R(qₓ) D_R(qᵧ) y/(y+λ(q)) d²q/(2π)²`, with `D_R(q)=1+2∑_{j=1}^R cos(jq)`. I eliminated one momentum analytically, used a one-dimensional quadrature for the other, and inverted the Laplace transform by Euler acceleration of the Fourier series on a vertical contour. I evaluated the pole at `s=0` separately. The positive solution `y₀` of `I(y₀)=πνD₀` gives `D(s)~s/y₀` and the stationary probability kernel `y₀/(y₀+λ(q))`. The usual length is `ξ_SCT=1/√y₀`, with continuum profile proportional to `K₀(r/ξ_SCT)` at long wavelengths. The lattice decay length along an axis is `[2 asinh(√y₀/2)]⁻¹`. Bare SCBA diffusion, with `D(s)=D₀`, provides a comparison at finite times.

**Transfer matrices.** The product propagates `(ψₙ,ψₙ₋₁)` to `((Vₙ-E-A_per)ψₙ-ψₙ₋₁,ψₙ)` with transversely periodic hopping adjacency `A_per`. Every five slices I used thin QR on the leading `M` columns. The reciprocal of the smallest positive Lyapunov exponent is `λ_M`. The strip model uses the exact uniform law, up to random sampling, finite length and floating-point effects. Width extrapolation uses two interpolants with the expected limits. For `x=bξ/M` they are `λ_M/M=asinh(x)/b` and `log(1+x)/b`, each fit with minimum widths 4, 8 and 12. The primary fit uses `asinh` and widths 8–32. I require `λ₃₂/32≤0.8` and at most a factor 1.5 spread over the six fits before using an energy for calibration. These cutoffs are empirical. The calibrated variant log-interpolates the primary `ξ_TM(E)`, holds the final length beyond the sampled energies, retains the SCBA energy weights, and uses the mass `4 sinh²(1/(2ξ_TM))` to match axial decay. A second variant halves the length, testing sensitivity to using a typical amplitude length for an averaged intensity kernel.

**One-parameter scaling.** For `t≫t₀=1/(D₀λc)`, perturbative evaluation of the same low-momentum return integral gives `ΔD/D₀≈-α log(t/t₀)`, where `α=(4π²νD₀)⁻¹`. This is the `1/(π kℓ)` coefficient on a spinless isotropic continuum band, for which `4πνD₀=kℓ`. I used the product `4πνD₀` on the square lattice, where there is no unique isotropic `k`. The extrapolated order-one time is `t_WL=t₀ exp(1/α)`. It marks the breakdown of the leading logarithm. Its amplitude and the prediction of an exponentially large `ξ` are sensitive to transport inputs.

## 3. Error control

Every estimate in the results CSV has blank endpoints and `bound_type=none`. Refining energy and momentum quadrature, changing the inversion contour, and comparing the complex root solver with a scalar bracket measure numerical sensitivity within the closure. The cutoff sweep, the transfer fit spread, and residuals against independent references diagnose **model** sensitivity. They supply neither coverage probabilities nor a reliable error bar against the exact dynamics. The cutoff range can miss the reference even when its spread is tiny. The error bars in the comparisons are reference sampling standard errors. For finite Dirichlet ED they do not include finite-volume bias. A rigorous error enclosure would require an explicit bound on the difference between the exact two-particle resolvent and its SCBA/SCT closure across the energies, frequencies and momenta entering the box integral, along with validated numerical inversion. A direct Chebyshev and concentration calculation can independently bound a finite-time value, but confers no bound on SCT outside the checked points.

Large-disorder and spectral-edge localization have established rigorous results, including Aizenman and Molchanov, *Localization at large disorder and at extreme energies: An elementary derivation* (1993), and Hurtado's two-dimensional extension of edge localization (2026). For arbitrarily weak uniform disorder at all energies, OpenAI's manuscript dated 23 September 2026 claims almost-sure pure-point spectrum for this same model, with the hopping sign related by the bipartite gauge transformation. I treat this as an unrefereed claim. The linked Lean artifact formalizes the spectral set. The manuscript's claimed spectral type would give no quantitative localization length, no dynamical-localization theorem, and no SCT error bound. In the numerical comparisons, `t=inf` means the stationary SCT kernel or the diagonal ensemble for finite ED. The diagonal ensemble is a time average. A pointwise limit after disorder averaging also requires dephasing of the off-diagonal terms. [Aizenman–Molchanov](https://doi.org/10.1007/BF02099767), [Hurtado](https://doi.org/10.1007/s00220-026-05559-8), [2026 manuscript and formalization scope](https://math20.org/f/261/), [independent status summary](https://www.secsig.org/research-library/ideas/simon-s-problems/).

## 4. Results

### Finite-time escape

The SCT and bare-diffusion series cover all 165 finite grid points. The table shows representative SCT comparisons to the shared M01 Chebyshev reference. The uncertainty printed here is one sampling standard error. The reference's probabilistic intervals are available in its own CSV and are generally wider. The full joined table is in `comparison.csv`. The time series and cutoff sensitivity are plotted in `escape.png`.

| W | R | t | SCT | Reference | SCT − reference |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.25 | 0.983778 | 0.224136 ± 0.000001 | +0.759642 |
| 1 | 3 | 0.25 | 0.549667 | 1.0353e−7 ± 1.1e−13 | +0.549667 |
| 1 | 3 | 1 | 0.846534 | 0.00476872 ± 6.5e−8 | +0.841765 |
| 1 | 10 | 8 | 0.83090 | 0.65837 ± 0.00010 | +0.17253 |
| 1 | 10 | 64 | 0.97358 | 0.96870 ± 0.00012 | +0.00488 |
| 2 | 10 | 8 | 0.53658 | 0.43499 ± 0.00052 | +0.10158 |
| 4 | 0 | 0.25 | 0.79597 | 0.22136 ± 0.00003 | +0.57461 |
| 4 | 3 | 8 | 0.74456 | 0.72369 ± 0.00103 | +0.02086 |
| 4 | 10 | 64 | 0.65979 | 0.65166 ± 0.00188 | +0.00813 |
| 8 | 0 | 64 | 0.92607 | 0.94324 ± 0.00405 | −0.01717 |
| 8 | 3 | 64 | 0.45225 | 0.59304 ± 0.00700 | −0.14080 |
| 8 | 10 | 64 | 0.05148 | 0.13776 ± 0.00297 | −0.08628 |
| 16 | 0 | 8 | 0.60934 | 0.68063 ± 0.00731 | −0.07129 |
| 16 | 3 | 64 | 0.02330 | 0.10356 ± 0.01174 | −0.08027 |
| 16 | 10 | 64 | 9.564e−6 | 0.001035 ± 0.000228 | −0.001026 |

At `W=1,R=0,t=0.25`, the bare-diffusion answer is 0.983786, and the three SCT cutoffs span only 0.983755–0.983784. The 0.76 error persists because all variants discard the ballistic propagation. At `W=8,R=10,t=64`, bare diffusion overshoots at 0.52013 and baseline SCT undershoots at 0.05148. The cutoff sweep spans 0.04346–0.17876, with the factor-of-two changes regulating much of the late-time error. At `W=16` the lattice cap makes the three cutoffs coincide across the sampled spectrum. The error in the `R=3` time series persists, and the small absolute error at `R=10` corresponds to a large error in a small escaped mass.

### Transfer lengths and stationary escape

The transfer run used widths 4, 8, 12, 16, 24 and 32. Each point used five independent 20,000-slice products after discarding 3,000 slices per product. The common energies were 0, 2 and 3.5. At stronger disorder I added energies 5 and 6 for `W=8` and 5, 7 and 9 for `W=16`. These additional points shorten the extrapolation in the energy integral.

| W | λ₃₂ at E=0 | λ₃₂/32 | SCT axial ξ at E=0 | Primary TM extrapolation | Max/min fit length | Accepted |
|---:|---:|---:|---:|---:|---:|:---:|
| 1 | 618.2 | 19.32 | 1.92e25 | 4.37e5 | 1.19e16 | No |
| 2 | 173.8 | 5.43 | 1.88e8 | 1.71e5 | 10.92 | No |
| 4 | 47.27 | 1.48 | 504 | 379 | 3.73 | No |
| 8 | 8.00 | 0.250 | 3.89 | 9.26 | 1.34 | Yes |
| 16 | 1.85 | 0.058 | 0.939 | 1.86 | 1.10 | Yes |

The wide-strip ratios show saturation at `W=8,16`. SCT underestimates the band-center axial length by factors of about 2.4 and 2.0 there. At `W=4`, changing the fit function or excluding the smallest widths moves the fit substantially and `λ₃₂` is still larger than the width. Some weak-disorder fits hit the optimizer's upper bound. The rejected length entries illustrate extrapolation sensitivity. The fit allows `b` to vary with energy and disorder, so its outputs test approach to saturation rather than a universal scaling collapse. The raw `λ_M` measurements, repeat estimates and all fits are retained in `strip_lengths.csv` and `length_fits.csv`.

The stationary reference averages 36 independent diagonal ensembles with paired potentials on Dirichlet squares of half-width 14 and 20. The numbers after ± are one sampling standard error. The last column measures the size change with the same disorder field in the overlapping sites.

| W | R | SCT | TM length | Half TM length | ED L=20 | Paired ED change, L=20 minus L=14 |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 0 | 0.92898 | 0.98338 | 0.94978 | 0.93319 ± 0.01372 | +0.00544 ± 0.00350 |
| 8 | 3 | 0.48403 | 0.78788 | 0.56506 | 0.64329 ± 0.02028 | +0.03887 ± 0.00805 |
| 8 | 10 | 0.08269 | 0.40020 | 0.13225 | 0.26088 ± 0.01213 | +0.09782 ± 0.00948 |
| 16 | 0 | 0.61250 | 0.86295 | 0.64348 | 0.68058 ± 0.02767 | +0.00001 ± 0.00011 |
| 16 | 3 | 0.02330 | 0.20511 | 0.02794 | 0.13242 ± 0.01414 | +0.00088 ± 0.00089 |
| 16 | 10 | 9.565e−6 | 0.004557 | 1.304e−5 | 0.008670 ± 0.003567 | +0.001541 ± 0.001107 |

The calibration holds the highest measured length over 0.63% of the SCBA spectral weight at `W=8` and 4.16% at `W=16`. Replacing the SCT length improves some boxes, including `W=16,R=3`, and worsens others, including the on-site escape at the same disorder. At `W=8,R=10`, the full calibrated length gives 0.40020 and the half-length choice gives 0.13225. The diagonal-ensemble result increases by 0.09782 from `L=14` to `L=20`. Both profile convention and finite-size bias therefore matter for interpreting the calibration. The stationary benchmark gives no independently validated infinite-volume error at weaker disorder.

### Weak-localization scale

The band-center inputs and the DOS-weighted spread distinguish the weak-disorder transport regime from the strong-disorder regime. The last column extrapolates the leading logarithm to order one before `t=256` for each energy and sums its normalized SCBA weight.

| W | D₀(0) | ℓ(0) | α(0) | log₁₀ t_WL(0) | DOS median log₁₀ t_WL | DOS weight with t_WL < 256 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10.307 | 11.99 | 0.0090 | 49.55 | 73.58 | 0.056% |
| 2 | 4.134 | 4.28 | 0.0284 | 15.94 | 19.15 | 0.793% |
| 4 | 1.820 | 1.65 | 0.0870 | 5.17 | 5.32 | 6.80% |
| 8 | 0.871 | 0.69 | 0.270 | 1.37 | 1.29 | ≈100% |
| 16 | 0.433 | 0.32 | 0.921 | 0.53 | 0.50 | ≈100% |

The strong-disorder order-one time is a formal extrapolation at a lattice-scale mean free path. At exact band center, the optional M06 CPA transport values of `D₀` were 10.219, 4.054, 1.751, 0.817, and 0.398 in order of increasing `W`. The two approximations differ by about 0.9–8.9% there. Even percent-level uncertainty in `νD₀` shifts the very large weak-disorder localization lengths by large factors. Conversely, the SCT averages need not be controlled by the band-center length. For example, `P_esc(inf; W=1,R=10)=0.999172` while the SCBA-weighted median of `log₁₀ ξ_SCT` is 37.5. The retained probability is dominated by the shorter lengths of the band-edge energies.

### Numerical checks

The clean lattice Green function and its derivative agree with an independent Brillouin-zone sum to `5.6e-17`, and the SCBA transport bubble agrees with a separate momentum sum to `8.4e-14`. The shared Chebyshev propagator reproduces the free Bessel probability at all radii to `1.2e-15`. The Euler inversion of the constant-`D` case reproduces the analytic Bessel heat kernel to `2.9e-10`. Clean-strip Lyapunov exponents agree with the exact transverse-mode exponents to `9.3e-14`, and the finite ED diagonal ensemble agrees with the shared implementation on the same small samples to `3.4e-16`. For SCBA/SCT on the grid, refining energy and transport quadrature changes escape by at most about `2.2e-6`. Changing the inversion contour and increasing its order changes it by at most `3.0e-10`. Doubling the loop quadrature and increasing the spatial quadrature changes it by at most `2.9e-9`. The full sweep is in `numerical_stability.csv`. The results round near-zero negative inversion artifacts to zero and record the original values in the affected rows.

The two independent 80-sample Chebyshev checks at `W=8,16` give 42 comparisons with M01 up to `t=16`. For points above the roundoff floor, the largest discrepancy was 2.96 times the combined sampling standard error. The real-axis SCT solver also agrees with a separate bracketed root to `1.2e-14` relative. These checks are recorded or reproducible in `reference_short.csv` and `./run.sh checks`.

## 5. Complexity

Let `N_E` be the positive-energy quadrature size, `N_t` the number of requested times, `N_ω` the number of Laplace points per time, `N_λ` the loop quadrature size, and `N_q` the remaining spatial quadrature size. The finite-time calculation costs approximately `O(N_E N_t N_ω [N_Newton N_λ + N_q Rmax])` for the fixed set of radii. Peak work arrays store one energy at a time and are proportional to `N_t N_ω max(N_λ,N_q)`. The pole calculation adds one scalar root per energy and uses no propagation to large times. The number of inversion frequencies need not grow linearly in the largest time since each contour is rescaled by `1/t`. Extreme scales can require extra precision in the difference that defines the renormalized diffusion constant. Tightening quadrature only improves precision within the closure. There is no cost law for attaining a prescribed error against the quantum problem.

A strip of width `M`, length `L` and QR interval `q` costs `O(LM²+(L/q)M³)` and the implementation uses `O(LM+M²)` memory. At fixed width and away from exceptionally small Lyapunov exponents, averaging independent products reduces sampling error approximately as the inverse square root of the total slice count. More slices do not resolve transverse finite-size bias. Dense ED uses quadratic storage and cubic work in the number of sites, so doubling the box side costs about 16 times the memory and 64 times the work.

The baseline calculation took 3.1–11.1 seconds per disorder strength for 36 outputs. The complete SCT phase, including two alternative cutoffs and three numerical refinements, took 261 seconds elapsed, 140 seconds of CPU time, and 95 MiB peak resident memory. The complete transfer phase took 268 seconds elapsed, 149 seconds of CPU time, and 254 MiB peak resident memory, including compilation. The `W=4,E=0,M=32` run took 3.05 seconds for five repeats. Cubic QR extrapolation at fixed length from that measurement gives about 3.3 minutes for `M=128` and 26 minutes for `M=256` for one energy and disorder. These are illustrative estimates, and at `W=4` even `M=256` may not reach saturation. Longer products to resolve smaller exponents would further increase cost. No widths above 32 were run.

The two independent 80-sample Chebyshev short-time runs took 12 and 55 seconds at `W=8` and 16. The shared M01 run covered all late core points. The paired ED phase took 318 seconds elapsed and 243 CPU seconds, including finite-time checks using the same eigenvectors. It used 178 MiB peak resident memory. The primary numerical phases and local reference runs consumed about ten CPU minutes in total.

Reproduce the calculation with `./run.sh` from this directory. The script runs the phases serially at niceness 19 with one numerical thread, a memory limit and a timeout per phase. It uses shared finite-time references where available and regenerates local Chebyshev and paired finite-volume ED checks. To rerun parts separately, use `./run.sh sct`, `transfer`, `reference short`, `reference long`, `reference ed`, `checks`, `compare` or `plot`. The latter subcommands take the same form as `./run.sh sct`.

## 6. Trustable regime

For `W∈{1,2,4}`, all three radii, and the two late core times `t∈{32,64}`, the largest absolute difference from the M01 sample means is 0.01391. This supports a roughly 0.015 absolute-error benchmark at those grid points only. It gives little information about relative error in the probability retained in the box when escape is near one. At earlier times the error reaches 0.842. At `W=8` or `16`, there is no comparable late-time accuracy across all three radii. The stationary comparison is limited to the two finite ED sizes and to these two disorder strengths.

The theoretical motivation is strongest at small `1/(4π²νD₀)`, long times compared with the scattering time, and momenta smaller than the inverse mean free path. Box escape mixes all energies and momenta, so these conditions cannot turn the observed agreement into an error bound. No interval of guaranteed accuracy against the exact observable is established.

## 7. Strengths / weaknesses / failure modes

- The calculation is deterministic once the approximate transport inputs are fixed. It uses no sampled disorder for the SCT time series and returns an energy-resolved crossover, a stationary profile and a direct bare-diffusion control.
- The strip calculation independently tests localization lengths using the uniform law, including its higher moments. Independent strip repeats give a sampling diagnostic while changing fit windows probes finite-width sensitivity.
- All cutoff variants use the same diffusive pole from zero to lattice momenta. At early times SCT predicts the shortest-hop power `t^(R+1)`, with coefficient `4⟨D₀^(R+1)⟩/(R+1)!`. The unitary model has power `t^(2R+2)` with coefficient `4/[(R+1)!]²`, from the four shortest paths to outside the box at initial A. Thus even a nearly exact numerical inversion retains the wrong ballistic onset.
- At weak disorder the calculated length is exponentially sensitive to `νD₀`, and the width-limited fit can extrapolate far beyond the observations. At strong disorder the loss of a large conductance parameter removes the diagrammatic motivation for the closure. A localization length alone does not determine the short-distance diagonal ensemble.

## 8. Generalisation

The same scalar propagator can predict other spatial observables that depend on the averaged density after a localized launch. Broad incoherent sources can be convolved with this translation-invariant kernel. A coherent source generally requires momentum or energy-dependent vertices. The scalar pole also lacks the information required for off-diagonal density matrix elements or arbitrary channels. Other single-particle lattices require new DOS and velocity integrals, and anisotropic systems require tensor diffusion. Time-reversal breaking or spin-orbit scattering changes the interference channel. Interacting many-body transport and localization require separate models of scattering, conservation laws and typical versus averaged correlation functions.

## 9. Open ideas (speculation)

- A frequency- and momentum-dependent vertex matched to the exact first few density moments could restore the short-time propagation law. Comparing against two box sizes would test whether a better ultraviolet kernel improves beyond matching one observable.
- The typical Lyapunov length and the decay length of the averaged eigenfunction correlator may differ materially. Measuring the latter as a function of distance and energy would test whether the calibration needs a separate return weight or a different asymptotic length.
- In the weak-disorder regime where the SCT plateau is indistinguishable from one at ordinary precision, benchmarking the mass retained in the box, conditional on energy, may be more informative than absolute escape error.
