# M06 — coherent potential, conserving ladder, and a bare Cooperon

## 1. Method in one paragraph

This calculation uses a translation-invariant complex self-energy for the single-particle propagator, then sums the particle-hole ladder with the same self-energy in its Ward vertex. The resulting two-resolvent density is inverted by a double contour integral with all four analytic sectors. The method retains the square-lattice dispersion and box geometry at every time. A separate direct insertion of a maximally crossed ladder tests the leading interference channel and its failure to conserve total probability when used on its own. All calculations use the benchmark's uniform disorder and initial state A.

- Paul Soven, *Coherent-Potential Model of Substitutional Disordered Alloys* (1967). [Paper](https://doi.org/10.1103/PhysRev.156.809)
- Bedřich Velický, *Theory of Electronic Transport in Disordered Binary Alloys: Coherent-Potential Approximation* (1969). [Paper](https://doi.org/10.1103/PhysRev.184.614)
- Dieter Vollhardt and Peter Wölfle, *Diagrammatic, self-consistent treatment of the Anderson localization problem in d ≤ 2 dimensions* (1980). [Paper](https://doi.org/10.1103/PhysRevB.22.4666)
- Shinobu Hikami, *Anderson localization in a nonlinear-σ-model representation* (1981). [Paper](https://doi.org/10.1103/PhysRevB.24.2671)
- Peter Neu and Roland Speicher, *Rigorous mean-field model for coherent-potential approximation: Anderson model with free random variables* (1995). [Preprint](https://arxiv.org/abs/cond-mat/9410064), [published paper](https://doi.org/10.1007/BF02179871)

## 2. What is computed exactly and what is approximated

1. Set \(g_0(z)=2K(16/z^2)/(\pi z)\), with \(K\) using its parameter convention and the causal continuation from large \(z\). The disorder variance is \(s^2=W^2/12\). Born uses \(\Sigma=s^2g_0(z)\), SCBA solves \(\Sigma=s^2g_0(z-\Sigma)\), and CPA replaces the bath site by a single uniform variable with zero mean single-site \(T\)-matrix. For \(G=g_0(z-\Sigma)\), the impurity equation is \(G=G_{\rm imp}(a)\), where \(a=\Sigma+1/G\) and \(G_{\rm imp}(a)=2\,\operatorname{atanh}(W/(2a))/W\). The code uses a causal fixed point with residual-decreasing Newton steps.
2. The two-particle calculation uses the same discrete lattice for \(G\) and \(\chi_0\). Its Ward divided difference is \(\Lambda=(\Sigma_1-\Sigma_2)/(G_1-G_2)\). The continuum limit at coincident arguments is the derivative of \((W/2)\coth(WG/2)-1/G\). On the parity-symmetric torus, \(\chi_0(q)\) is the FFT of the product of the two position-space Green functions. The ladder is \(\Phi=\chi_0/(1-\Lambda\chi_0)\). At \(q=0\) the resolvent identity gives \(\Phi(0)=(G_2-G_1)/(z_1-z_2)\), so the double contour yields total probability one in exact arithmetic. The code measures this mass without rescaling it.
3. For each of \(z_1,z_2\), integrate counterclockwise around the spectrum with \(dz/(2\pi i)\) and time phases \(e^{-itz_1}\) and \(e^{itz_2}\). The real part of each ellipse extends to \(\pm(4.5+W/2)\). The imaginary semiaxis \(h\) replaces a real-axis regulator choice. Exact Cauchy integration is independent of \(h>0\). The trapezoid retains upper/upper, upper/lower, lower/upper, and lower/lower contributions. For the box, contract against the product of the two Dirichlet kernels over \(q\). Finite momentum sampling is equivalent to a periodic torus, and the contour trapezoid introduces a separate energy discretization error.
4. For the interference test, let \(L(k,q)=G_1(k+q)G_2(k)\) and \(C(Q)=\Lambda^2\Phi(Q)\). The bare contribution is \(\langle L(k,q) C(k+k'+q) L(k',q)\rangle_{k,k'}\). The power \(\Lambda^2\) starts the crossed contribution after the shared single rung. A second calculation subtracts the momentum average of \(C\) to remove its local projection. Both insertions use all four analytic sectors. These sums omit the companion self-energy and vertex terms that are needed to satisfy the Ward identity, including the terms represented by Hikami boxes in weak-localization calculations.
5. The transport table uses the infinite-lattice CPA self-energy at \(z=E+i10^{-8}\) and a 768-by-768 momentum quadrature. With \(\Gamma=-\operatorname{Im}\Sigma\), \(\nu=-\operatorname{Im}G/\pi\), \(\tau=1/(2\Gamma)\) and \(A=\langle v_x^2|G_k|^4\rangle\), the small-\(q\) coefficient is \(D=\Gamma A/\langle|G_k|^2\rangle\). It follows by combining \(\chi_0(q)=\chi_0(0)-q_x^2 A/2+O(q_x^4)\) with the Ward denominator \((2\eta-i\omega)/(2\Gamma)\). The reported \(\ell=\sqrt{4D\tau}\) is the two-dimensional effective transport mean free path. Rows with negligible \(\Gamma\) leave \(D,\tau,\ell\) blank. A resolution flag checks the bubble against the Ward identity and \(D\) against a half-size momentum grid at 1%.

## 3. Error control

- **Exact limits and orders.** The continuum CPA plus ladder is exact for the free-site model of Neu and Speicher, realized in the large-orbital limit by independently Haar-rotated site matrices with the specified limiting uniform eigenvalue distribution. It reduces to the clean dynamics at \(W=0\). At fixed complex energies away from the real axis, Born, SCBA, and CPA give the iid one-particle expansion through \(W^2\). The CPA ladder also reproduces the one disorder contraction joining the two lines. Odd terms vanish by symmetry. The first possible discrepancy for the box probability is fourth order in \(W\). For two centred site variables \(v_x,v_y\) with \(x\ne y\), the alternating fourth moment is \((W^2/12)^2\) under scalar independence and zero under freeness.
- **Short-time model bias.** Products of the two amplitudes in \(P_{\rm in}\) are closed lattice walks when concatenated at the measurement site. Walks with fewer than four hops have at most an out-and-back bond on the square lattice. After cyclically moving the start of the disorder word, all potentials at each visited site form one contiguous block, whose expectations agree under independence and freeness. Walks with fewer than four potential insertions also agree. Thus the time Taylor coefficients through degree seven coincide, and the leading escape term for each \(R\) is \(4t^{2(R+1)}/[(R+1)!]^2\) in both models.
- **A deterministic bound for the ideal CPA value.** Writing the generators for the probability as commutators gives trace-norm bounds \(8\) for the hopping generator and \(1\) for the disorder generator per unit \(W\). For real hopping and disorder coefficients the evolution is isometric. Ordered Duhamel integrals bound a mixed derivative of order \((p,q)\) by \((8|t|)^p|t|^q\) in each model. The vanishing coefficients just described allow a fourth-order Taylor remainder in each coefficient, as well as a fourth-order remainder in \(W\) alone. Consequently the ideal CPA error is at most \(\min\{1,\ 2(Wt)^4/4!,\ 2(8t)^4(Wt)^4/(4!)^2,\ 2((8+W)t)^8/8!\}\). The last term uses the time Taylor remainder and the full generator norm. For example, \(Wt\le0.33\) guarantees model bias below \(10^{-3}\). This argument applies to the infinite-lattice CPA value via the free-site unitary dilation.
- **Reported numerical values.** Grid refinement, clean validation and the Ward sum rule measure numerical errors. They give no certified quadrature or root enclosure. The ideal short-time model-bias bound therefore does not produce certified intervals for the CSV point estimates. Certification would also need a verified causal root and contour/torus error control, for example through interval enclosures and resolvent analyticity or a validated local moment evaluation. The CSV leaves its interval fields empty. It clips ladder excursions within \(5\times10^{-8}\) of the physical range and records the raw value in the notes. The crossed insertions have no error bound against the iid model.

## 4. Results

The clean-lattice check uses the exact Bessel formula. At \(n_k=64,\ n_\theta=320,\ h=0.31\), its maximum absolute probability discrepancy over all three boxes through \(t=16\) is \(3.31\times10^{-10}\). The independent Gauss quadrature of the uniform impurity equation has maximum residual \(3.72\times10^{-14}\). The Fourier implementation of the crossed contraction agrees with a direct double momentum sum to \(1.07\times10^{-18}\) on a six-by-six grid.

**One-particle checks.** The sampled quantities use 512 independent local Chebyshev moment sequences at each \(W\). The DOS table uses Lorentzian half-width \(0.5\) for both the sample and the approximations. The comparison files contain per-point sample standard errors and truncation estimates. The transport table uses the much smaller regulator described above.

| Observable | \(W\) | Sample ± SE | Born | SCBA | CPA |
|---|---:|---:|---:|---:|---:|
| DOS at \(E=0,\eta=0.5\) | 4 | 0.13634 ± 0.00171 | 0.12804 | 0.13563 | 0.13447 |
| DOS at \(E=0,\eta=0.5\) | 8 | 0.09462 ± 0.00306 | 0.07397 | 0.09844 | 0.09539 |
| DOS at \(E=0,\eta=0.5\) | 16 | 0.05366 ± 0.00352 | 0.02536 | 0.06036 | 0.05664 |
| Return amplitude at \(t=1\) | 8 | −0.08654 ± 0.01208 | −0.23094 | −0.06192 | −0.08764 |
| Return amplitude at \(t=0.5\) | 16 | −0.22405 ± 0.02319 | −0.55399 | −0.12899 | −0.18813 |

A good mean amplitude or DOS leaves the disorder-induced variance of the amplitude undetermined. This distinction matters at strong disorder, where the ladder's return probability is severely underestimated.

| \(W\) | \(\nu(0)\) | \(D(0)\) | \(\ell(0)\) | \(\tau(0)\) |
|---:|---:|---:|---:|---:|
| 1 | 0.27340 | 10.2188 | 16.7930 | 6.8991 |
| 2 | 0.21442 | 4.0544 | 5.9166 | 2.1585 |
| 4 | 0.15727 | 1.7511 | 2.2271 | 0.7081 |
| 8 | 0.10329 | 0.8171 | 0.9125 | 0.2548 |
| 16 | 0.05897 | 0.3977 | 0.4120 | 0.1067 |

DOS is per site. The lattice spacing, hopping and \(\hbar\) are one. The effective \(\ell(0)<1\) at \(W\ge8\) indicates that a picture based on long-distance propagation between collisions has already broken down there.

**Escape probabilities.** These rows use the shared M01 local Chebyshev reference, with sample counts between 192 and 2048 for the rows shown. The error bars in this report are sample standard errors. The full comparison file records the reference source per row.

| \(W\) | \(R\) | \(t\) | CPA | Chebyshev mean ± SE | CPA minus mean |
|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 32 | 0.94023 | 0.93704 ± 0.00014 | +0.00318 |
| 2 | 3 | 8 | 0.91111 | 0.90241 ± 0.00035 | +0.00870 |
| 2 | 10 | 32 | 0.83924 | 0.81981 ± 0.00056 | +0.01942 |
| 4 | 0 | 4 | 0.98867 | 0.97449 ± 0.00056 | +0.01417 |
| 4 | 3 | 8 | 0.78303 | 0.72369 ± 0.00103 | +0.05933 |
| 4 | 10 | 32 | 0.60196 | 0.49351 ± 0.00143 | +0.10845 |
| 8 | 3 | 8 | 0.54988 | 0.34593 ± 0.00203 | +0.20395 |
| 8 | 10 | 32 | 0.28186 | 0.07120 ± 0.00121 | +0.21066 |
| 16 | 3 | 8 | 0.28349 | 0.06416 ± 0.00189 | +0.21933 |
| 16 | 10 | 32 | 0.07125 | 0.00041 ± 0.00008 | +0.07085 |

The error depends on the box size and time. At \(W=4,t=32\), CPA overestimates escape by \(0.00654\) for \(R=0\) and \(0.10845\) for \(R=10\). Time-domain conservation does not diagnose this spreading error. Same-sign sectors can matter even when the escape is tiny. At \(W=4,R=10,t=4,h=0.23\), their contribution to \(P_{\rm in}\) is \(-0.001197\) and the opposite-sign pair contributes \(1.000501\). The combined escape is \(0.0006965\).

**Maximally crossed insertion.** At \(t=4\), the extra return probability is positive for all three tested \(W\). The raw total mass is \(1+\Delta M\). Removing the local projection reduces both effects. The cross terms still violate the Ward identity because the corresponding changes to the self-energy and other vertex diagrams are absent.

| \(W\) | Bare \(\Delta P_{\mathrm{in},R=0}\) | Bare \(\Delta M\) | Nonlocal \(\Delta P_{\mathrm{in},R=0}\) | Nonlocal \(\Delta M\) |
|---:|---:|---:|---:|---:|
| 2 | 0.002925 | 0.050098 | 0.002264 | 0.013651 |
| 4 | 0.009903 | 0.085986 | 0.008346 | 0.036794 |
| 8 | 0.026131 | 0.064422 | 0.015583 | 0.026558 |

For \(W=4,R=0,t=4\) the bare estimate moves from \(0.98867\) to \(0.97876\), towards the sampled \(0.97449\). The same insertion yields \(P_{\rm esc}=-0.14663\) at \(W=4,R=10,t=2\), where nearly all the added mass lies inside the box. Even with the local projection removed, that escape is \(-0.01985\). The CSV records these raw values to expose the conservation failure. They are diagram diagnostics.

Across the two crossed grids \((n_k,n_\theta,h)=(24,144,0.55)\) and \((28,224,0.40)\), the largest change in bare added mass was \(2.5\times10^{-7}\). The largest change in a bare box correction was \(0.00332\) at \(W=2,t=8,R=10\), where the smaller torus wraps appreciably. At \(W=8,t=1\) the bare total mass was \(1.40610\) and remained \(1.00895\) after removing the local projection.

**Dephased strong-disorder limit.** A separate paired diagonalization at \(W=16\) uses the same central disorder on Dirichlet squares of sides 27 and 37, with 96 independent disorder draws. The diagonal ensemble on each finite square gives its dephased escape for a nondegenerate spectrum.

| \(R\) | CPA infinite-lattice limit | ED side 37 ± SE | Mean absolute paired side change |
|---:|---:|---:|---:|
| 0 | 1 | 0.69440 ± 0.01719 | 0.00178 |
| 3 | 1 | 0.14751 ± 0.01033 | 0.00658 |
| 10 | 1 | 0.00657 ± 0.00145 | 0.00477 |

The ED check provides evidence of a plateau far below the CPA limit. At \(R=10\) the paired side change is comparable to the inferred escape, so a precise infinite-volume plateau cannot be read from these sizes. The ED comparison is an independent finite-domain diagnostic with sampling error and uncontrolled finite-volume bias.

**Numerical refinement.** Changing \((n_k,n_\theta,h)\) from \((64,320,0.31)\) to \((80,640,0.23)\) changed the escape estimates through \(t=16\) by at most \(6.0\times10^{-7}\) across the five disorders and three boxes. At \(W=8,R=3,t=8\) the reference's interval is \([0.3271,0.3648]\) at its stated per-point confidence, far from the refined ladder value \(0.5499\).

At \(t=64\), the disagreement persists as the CPA density moves outside the larger boxes. For \(W=16,R=10,t=64\) the independent ED mean \(0.00126\pm0.00024\) is close to the M01 estimate shown below. The paired ED mean absolute boundary change for this cell was \(0.00025\).

| \(W\) | \(R\) | \(t\) | CPA | Chebyshev mean ± SE |
|---:|---:|---:|---:|---:|
| 1 | 10 | 64 | 0.97179 | 0.96870 ± 0.00012 |
| 2 | 10 | 64 | 0.91609 | 0.89635 ± 0.00064 |
| 4 | 10 | 64 | 0.77342 | 0.65166 ± 0.00188 |
| 8 | 10 | 64 | 0.52546 | 0.13776 ± 0.00297 |
| 16 | 3 | 64 | 0.85469 | 0.10356 ± 0.01174 |
| 16 | 10 | 64 | 0.25684 | 0.00104 ± 0.00023 |

At \(W=1,R=10,t=64\), increasing the torus side from 112 to 160 at fixed contour changed \(P_{\rm esc}\) from \(0.95559\) to \(0.97179\), although both grids conserve mass to better than \(3\times10^{-12}\). The corresponding change at \(R=0\) was only \(3.5\times10^{-5}\). This is a finite-torus wraparound effect, with the largest box most sensitive to it. An independent grid of side 144 with a different contour agreed with the side-160 grid to \(3.25\times10^{-5}\) over all times and boxes through \(t=64\).

At \(W=16\), changing from \((64,1536,0.115)\) to \((72,2560,0.058)\) changed the escape probabilities through \(t=64\) by at most \(7.3\times10^{-10}\). The second grid reaches \(t=128\), where \(R=10\) has CPA escape \(0.50112\) versus the Chebyshev mean \(0.00269\pm0.00098\). The upper endpoint of the reference's interval is \(0.36268\). The independent paired ED mean is \(0.00258\pm0.00059\) for the same cell.

## 5. Complexity

Let \(n_k\) be the torus side, \(M=n_k^2\) the number of momentum points, and \(n_\theta\) the full contour count per resolvent. The CPA ladder uses \(O(n_\theta^2 M\log M)\) work and \(O(n_\theta M + N_R n_\theta^2)\) storage for \(N_R\) boxes. A single kernel serves every requested time. The DCT implementation uses the even quadrant of the lattice transform, and energy exchange and bipartite symmetry reduce the number of independent energy pairs. A bare Cooperon is substantially more expensive because the exact outer-momentum convolution costs \(O(n_\theta^2 M^2\log M)\) with \(O(M^2)\) additional workspace. Square-lattice point-group symmetry reduces this prefactor. The production scripts use one thread at nice 19, with a 10-minute limit and a virtual-memory cap below 2 GB.

For contour height \(h\) and semimajor axis \(B=4.5+W/2\), the largest energy step is about \(2\pi B/n_\theta\). The alias time is accordingly about \(n_\theta/B\). A pole-width estimate for the opposite-sign sectors gives an error factor of order \(\exp[-2h(n_\theta/B-t)]\). This estimate guides refinement. It does not bound the numerical error. Taking \(ht\) of order one makes the required \(n_\theta\) grow roughly like \(Bt\) times a tolerance-dependent logarithm. The momentum side must exceed \(2R+1\) and leave room for spreading. A conservative ballistic scale is \(R+2t\). If spread is already diffusive, \(R+O(\sqrt{Dt\log(1/\epsilon)})\) is a practical momentum-grid estimate at tolerance \(\epsilon\). These give rough \(t^4\log t\) and \(t^3\log t\) work laws, respectively, up to the tolerance factors. Increased \(W\) broadens the energy range and tends to reduce the required spatial radius for a fixed time in CPA.


| Run | \(n_k\) | \(n_\theta\) | \(t_{\max}\) | Wall seconds |
|---|---:|---:|---:|---:|
| Ladder, \(W=4\) | 64 | 320 | 16 | 2.55 |
| Ladder, \(W=4\) | 80 | 640 | 32 | 32.77 |
| Ladder, \(W=1\) | 112 | 896 | 64 | 47.27 |
| Ladder, \(W=1\) | 144 | 640 | 64 | 53.37 |
| Ladder, \(W=1\) | 160 | 896 | 64 | 106.00 |
| Ladder, \(W=16\) | 64 | 1536 | 64 | 74.68 |
| Ladder, \(W=16\) | 72 | 2560 | 128 | 228.97 |
| Bare and nonlocal crossed insertions, \(W=4\) | 24 | 144 | 8 | 21.49 |
| Bare and nonlocal crossed insertions, \(W=4\) | 28 | 224 | 8 | 77.04 |

The transport table took 1.09 seconds. The paired ED at \(W=16\) took 260.73 seconds for 96 realizations. Wall time varied with workstation load. At \(W=16,t=256\) the \(t=128\) run suggests roughly 15–31 minutes for doubled contour resolution and a fixed or diffusively enlarged torus. This exceeds the per-run limit. For weak disorder, a ballistic spatial grid and doubled contour resolution give roughly 28 minutes for \(W=1,t=128\) from the refined \(t=64\) timing. A ballistic extrapolation to \(t=256\) also puts the momentum-resolvent arrays above 2 GB. These estimates concern computing the CPA prediction. More resolution does not address the long-time model bias.

Run the following commands from this method directory. The CSV wall time is per disorder and grid, shared by that job's times and boxes. The shared M01 reference supplies the finite-time comparisons, and the paired ED adds the \(W=16\) dephased checks.

```bash
./run.sh transport.py
./run.sh validate.py
./run.sh one_particle.py
./run.sh ladder.py --w 0 1 2 4 8 16 --nk 48 --ne 192 --height .50 --tmax 8 --out baseline.csv
./run.sh ladder.py --w 0 1 2 4 8 16 --nk 64 --ne 320 --height .31 --tmax 16 --out ladder_core16.csv
./run.sh ladder.py --w 1 2 4 8 16 --nk 80 --ne 640 --height .23 --tmax 32 --out ladder_core.csv
./run.sh ladder.py --w 2 4 8 --nk 24 --ne 144 --height .55 --tmax 8 --crossed --out crossed_coarse.csv
./run.sh ladder.py --w 2 4 8 --nk 28 --ne 224 --height .40 --tmax 8 --crossed --out crossed_fine.csv
./run.sh ed_reference.py --w 16 --samples 96 --tmax 256 --out ed_reference.csv
./run.sh ladder.py --w 1 2 4 --nk 112 --ne 896 --height .11 --tmax 64 --out ladder_long_weak.csv
./run.sh ladder.py --w 8 16 --nk 64 --ne 1536 --height .115 --tmax 64 --out ladder_long_strong.csv
./run.sh ladder.py --w 1 --nk 144 --ne 640 --height .13 --tmax 64 --out ladder_weak_check.csv
./run.sh ladder.py --w 1 --nk 160 --ne 896 --height .11 --tmax 64 --out ladder_weak_refined.csv
./run.sh ladder.py --w 16 --nk 72 --ne 2560 --height .058 --tmax 128 --out ladder_extended16.csv
./run.sh assemble.py \
  --ladder baseline.csv ladder_core16.csv ladder_core.csv ladder_long_weak.csv \
           ladder_long_strong.csv ladder_weak_check.csv ladder_weak_refined.csv ladder_extended16.csv \
  --crossed crossed_coarse.csv crossed_fine.csv \
  --reference ../../reference/reference.csv ed_reference.csv
```

## 6. Trustable regime

For absolute errors of order \(10^{-2}\), the comparison with the M01 sample means supports the following regimes on the tested times and all three boxes. At \(W=1\) the refined ladder agrees through \(t=64\), with a maximum discrepancy of about \(0.0032\). At \(W=2\) it agrees through \(t=8\), then crosses the \(10^{-2}\) scale for the larger boxes by \(t=16\). At \(W=4\) this regime extends through \(t=1\), with a discrepancy of \(0.0117\) already at \(R=0,t=2\). At \(W=8,16\) it extends through \(t=0.5\), with return errors of \(0.0104\) and \(0.0419\), respectively, at \(t=1\). These are empirical regimes for absolute probability. A tiny escape may have a large relative error. The analytic \(Wt\le0.33\) result bounds the ideal CPA model bias by \(10^{-3}\). The numerical point estimates have no certified interval. The bare or nonlocal Cooperon insertion has no trustable regime as a standalone probability approximation.

## 7. Strengths / weaknesses / failure modes

- The lattice CPA ladder handles times before diffusion sets in, computes the full box shape and uses a conserved averaged density. The disorder average introduces no sampling noise into this calculation.
- The one-particle CPA description can be accurate even when the two-particle ladder has large bias. The lack of localization makes the long-time ladder unreliable at \(W\ge8\). The infinite-lattice CPA predicts \(P_{\rm esc}\to1\) for each fixed box from the extended states and the spreading diffuson.
- A clean result and precise Ward mass leave the scalar-model bias unmeasured. At finite resolution, energy alias and periodic wrap can cause different failures. Absolute quadrature errors can exceed very small escape probabilities.
- A direct Cooperon adds interference but violates conservation. Even subtracting the local projection gives no reliable density evolution. At strong disorder the effective mean free path is below one lattice spacing, a regime where perturbative weak localization has no small parameter.

## 8. Generalisation

For a translationally invariant single-particle medium, the two-resolvent kernel can describe other initial site distributions and position observables by convolution and projection. Off-diagonal observables and coherent initial states require their external momentum and vertex factors. Other Bravais lattices can use the same impurity equation with their own clean dispersion. A magnetic field changes the symmetry of the crossed channel. Interacting many-body systems require inelastic scattering and new vertices. Replacing the disorder by a single-site CPA self-energy alone does not provide their averaged channel.

## 9. Open ideas (speculation)

- A short-time calculation with interval-enclosed moments of the free-site model would turn the deterministic model-bias estimate into certified bounds for numerical CPA values.
- The \(W^4t^8\) onset isolates the first alternating two-site disorder words. Computing their exact coefficients offers a way to test a conserving two-site correction against both exact short-time data and the weak-localization regime.
- A vertex derived from a common nonlocal self-energy functional could test whether the return improvement survives a conserving completion. This calculation only tests the direct insertion.
