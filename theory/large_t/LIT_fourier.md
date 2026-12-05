# LIT_fourier: what is known about the disorder-averaged channel on Fourier modes (Z^d Anderson model, Gaussian disorder)

Sweep of 2026-12-05. "read" says what was opened. Full texts were downloaded from arXiv and extracted with pdftotext;
quotations are from that extracted text. "abstract" = arXiv abstract only. "not read" = bibliographic data only
(Crossref), content known only from how other papers I read describe it. Bibliographic data (journal, volume, pages) were
checked against Crossref. Scite was unavailable (paid plan); Semantic Scholar was rate-limited; OpenAlex gave no citing list.

## Verdict

- (i) No. Outside the weak-coupling/kinetic scaling limit (Erdos-Yau, Chen, Erdos-Salmhofer-Yau: all d >= 2 or 3, small
  coupling) and outside time-dependent (Markov / white-noise / Lindblad) disorder (Kang-Schenker, Schenker, Froehlich-Schenker,
  Haken-Strobl), I found no rigorous, effective description of the static averaged channel on Fourier modes. In 2D at
  intermediate disorder nothing rigorous and effective is known, either for the channel or for the multiplier E e^{-itH}.
- (ii) No. Proved decay of E e^{-itH} (via smoothness/analyticity of the DOS) requires large disorder (BCKP 1988,
  CFS 1984, Kaminaga-Krishna-Nakamura 2012: "h small"), with constants not explicit for Gaussian law in what I read; Gaussian law
  is covered only by Lipschitz continuity of the IDS (Veselic 2011). Nothing is stated at sigma/J = 2.309 in d = 2.
- (iii) Operational quantities. Momentum distribution: rigorous only as the kinetic-limit Wigner function (d >= 2 continuum,
  d = 3 lattice). Unscattered-beam weight and the CBS/CFS peaks: physics and numerics only, no theorem. Imbalance / density
  waves: physics and experiment only; the nearest rigorous statement is strong dynamical localization
  E sup_t |<x|e^{-itH}|y>| <= A e^{-mu|x-y|} (Aizenman et al. 2001), which gives a uniform-in-t exponential bound on the
  averaged displacement law and hence analyticity of its characteristic function in a q-strip, but only in a proven
  localization regime (large disorder), with A, mu not explicit.
- Structure found: the fibre decomposition over momentum transfer is explicit in Kang-Schenker (Sec. 3.2) and implicit in the
  Wigner transform of Erdos-Yau (Fourier variable xi). It is not stated anywhere I found for the static averaged channel.
- Caveat: absence is from arXiv API, web search and full-text reads of about 15 papers; MathSciNet/zbMATH/Google Scholar were not
  available; the 1980-1990 papers (Spohn 1977, CFS 1984, BCKP 1988, Vollhardt-Woelfle 1980, Haken-Strobl 1973, Holevo 1996) were not read.

---

## Corrections to the recollections

1. R1. Erdos-Yau (CPAM 53 (2000) 667-735) is for the continuum R^d with d >= 2 (the arXiv abstract version treats d >= 2;
   in d = 2 an extra condition that {V = 0} has F_0-measure zero). Gaussian field, but the authors say the Gaussian law is chosen
   "only to fix the convention". Chen JSP 120 (2005) 279-337 is the lattice Z^3 only, with bounded iid (non-Gaussian) disorder; his CMP 267 (2006)
   paper is Z^3 with iid Gaussian disorder (convergence in r-th mean). I found no lattice result in d = 2.
2. R1. ESY: the Acta Math paper (200 (2008) 211-277) and the CMP paper (271 (2007) 1-53) are about the continuum R^d, d >= 3, with a
   homogeneous "Anderson-Poisson type" potential, NOT Gaussian and NOT the lattice. The lattice paper is Ann. Henri Poincare 8 (2007)
   621-685: Z^d written for d = 3 ("results and proofs extend to any d >= 3"), iid single-site law with m1=m3=m5=0, m2=1, m6<infinity;
   kappa_0 = 1/9800 in d = 3. The Acta and CMP papers are parts I (non-recollision) and II (recollision) of one proof.
3. R1. Lukkarinen-Spohn (ARMA 183 (2007) 93-162) is a harmonic crystal with weakly disordered masses, not a Schroedinger operator.
4. R2. Constantinescu-Froehlich-Spencer is J. Stat. Phys. 34 (1984) 571-596, not 36. Its analyticity needs |Re E| large (see 2.3).
5. R3. The experiment on CBS with a BEC (Labeyrie et al., EPL 100 (2012) 66001) found an enhanced backscattering peak but the authors write that
   "other effects also contribute", including a backscattering echo; the clean CBS observation is Jendrzejewski et al., PRL 109 (2012) 195302.
   The first CFS observation is Hainaut et al., Nature Commun. 9 (2018) (arXiv:1709.02632), in a kicked-rotor (Floquet, synthetic dimension), not a PRL.
   "Karpiuk et al." has Cherroret second in the author list as printed on arXiv (Karpiuk, Cherroret, Lee, Gremaud, Mueller, Miniatura).
6. R5. Kang-Schenker assume a bounded potential (the sufficient condition quoted is sup_x sup_omega |v_x| < infinity) and a strictly
   dissipative Markov generator; exact white noise (unbounded, delta-correlated) is not within the stated assumptions. White noise is the
   classical Ovchinnikov-Erikhman (Sov. Phys. JETP 40 (1974) 733) / Haken-Strobl (Z. Phys. 262 (1973) 135) case (not read).
7. R7. Kurecic-Osborne is published as Phys. Rev. A 107, 042213 (2023). The main text treats ONE Gaussian variable, H = A + xB; the general
   case H0 + sum_j x_j D_j is stated as "entirely straightforward". Convergence of the series is "argued", not proved.
8. R6. "Holevo 1993-1998": the covariant-semigroup papers are Rep. Math. Phys. 33 (1993) 95, Izv. Math. 59 (1995) 427, J. Math. Phys. 37 (1996) 1812,
   and the survey arXiv:quant-ph/9701037. They concern Markovian semigroups; the averaged channel Phi_t is a family of covariant channels, not a semigroup.

---

## R1. Kinetic (weak-coupling) limits: averaged Wigner function

- **H. Spohn, "Derivation of the transport equation for electrons moving through random impurities", J. Stat. Phys. 17 (1977) 385-412.**
  Read: not read. Described by Erdos-Yau: "It was first proved by H. Spohn [8] that for sufficiently small T the weak coupling limit of the
  quantum dynamics (1.1) is governed by a linear Boltzmann equation"; and "The approach of [8, 6] relies on the convergence of the Duhamel
  expansion and is valid only for the Gaussian law in short time." (6 = Ho-Landau-Wilkins, higher correlation functions.)

- **L. Erdos, H.-T. Yau, "Linear Boltzmann equation as the weak coupling limit of a random Schroedinger equation", CPAM 53 (2000) 667-735;
  arXiv:math-ph/9901020.** Read: full text (first 5 pages and Theorem 1.1 verbatim, structure of proof skimmed).
  Setting: i d_t psi = (-Delta/2 + lambda V) psi on L^2(R^d), "Gaussian random field V in R^d, d >= 2, E V = 0", covariance G(x-y), smooth,
  fast decaying, spherically symmetric. Scaling (X,T) = (eps x, eps t), lambda = sqrt(eps). Theorem 1.1: for initial data
  eps^{d/2} h(eps x) exp(i S(eps x)/eps), h,S Schwartz, "for any T > 0, E W^eps_{T/eps,omega}(X,V) -> F_T(X,V)" (weak convergence),
  F_T solving the linear Boltzmann equation with the Born-approximation collision kernel; for d = 2 additionally {V = 0} has F_0-measure zero.
  What converges: the EXPECTED Wigner transform, weakly, tested against Schwartz functions J(X,V). In Fourier form
  O^J_eps = int J_hat_eps(xi,v) psi_hat(v - xi/2) conj psi_hat(v + xi/2) dxi dv (their (1.6), (1.7)): xi is the momentum transfer, v the mean momentum.
  I.e. the fibre decomposition over momentum transfer is the variable of the proof, with xi ~ eps (small).
  Not covered: fixed disorder strength, lattice, times beyond kinetic.

- **T. Chen, "Localization lengths and Boltzmann limit for the Anderson model at small disorders in dimension 3", J. Stat. Phys. 120 (2005) 279-337;
  arXiv:math-ph/0305051.** Read: abstract, introduction, statement of Theorem 11.1. Lattice Z^3, "bounded, i.i.d. random variables";
  scaling eta = lambda^2; theorem: "w-lim E W_T^(eta) = F_T", F_T solves the linear Boltzmann equation on the torus T^3 with kernel
  sigma(U,V) = 2 pi delta(e_Delta(U) - e_Delta(V)). Also lower bounds O(lambda^{-2}/log(1/lambda)) on localization lengths of most eigenfunctions.
  **T. Chen, CMP 267 (2006) 355-392, arXiv:math-ph/0407037.** Read: abstract and introduction. Z^3, iid Gaussian, convergence of Wigner transforms in r-th mean.

- **L. Erdos, M. Salmhofer, H.-T. Yau, three papers.**
  (a) "Quantum diffusion of the random Schroedinger evolution in the scaling limit", Acta Math. 200 (2008) 211-277, arXiv:math-ph/0512014 (I, non-recollision),
  and (b) "... II. The recollision diagrams", CMP 271 (2007) 1-53, arXiv:math-ph/0512015: continuum R^d, d >= 3, Anderson-Poisson type potential.
  (c) "Quantum diffusion for the Anderson model in the scaling limit", Ann. Henri Poincare 8 (2007) 621-685, arXiv:math-ph/0502025.
  Read: abstracts and introduction of all three; for (c) also Theorem 2.1 and Section 3.1. (c) abstract: "random Schroedinger equations on Z^d for d >= 3
  with identically distributed random potential ... space and time variables scale as x ~ lambda^{-2-kappa/2}, t ~ lambda^{-2-kappa} with 0 < kappa < kappa_0(d) ...
  the expectation of the Wigner distribution of psi_t converges weakly to a solution of a heat equation in the space variable x for arbitrary L^2 initial data."
  Theorem 2.1: d = 3, "In d = 3 dimensions, one can choose kappa_0 = 1/9800"; diffusion matrix D_ij(e) = sin(2 pi v_i) sin(2 pi v_j)/(2 pi Phi(e)) (their (2.16)).
  Intro: "It is conjectured, but not yet proven, that the spectrum is absolutely continuous and the dynamics is diffusive if lambda < lambda_0 is sufficiently small."
  Averaged one-particle propagator: renormalised dispersion omega(p) = e(p) + lambda^2 theta(p); Corollary 3.2: "Im omega(p) <= -c_3 lambda^2 [D(p)]^{d-2}" with
  universal, non-explicit constants c_i, valid for d >= 3; the text says this estimate "would produce logarithmic corrections in d = 2 dimensions".
  Thus the averaged propagator's decay rate is proved only at small lambda, with a rate degenerating at the origin and at the vertices of the Brillouin zone.

- **Two dimensions.** Erdos-Yau (continuum, d >= 2) gives Boltzmann at kinetic times; lattice d = 2 Boltzmann: not found; diffusion in d = 2: nothing
  (Kang-Schenker, intro: random walks are "highly recurrent in dimensions d = 1 and 2", localization "proved (d = 1) and expected (d = 2)").
- **Verdict R1.** Rigorous, kinetic scaling only, small coupling, expected Wigner function tested against smooth observables. Nothing at fixed
  disorder; nothing at sigma/J = 2.309; the proofs give no usable numerical constants.

## R2. Averaged propagator as multiplier; smoothness and decay

- **Dolai, Krishna, Mallick, "Regularity of the density of states of random Schroedinger operators", CMP 378 (2020) 299-328; arXiv:1904.11854.**
  Read: abstract, introduction (literature survey), start of Section 3. Their results: DOS m times differentiable in the part of the spectrum where
  exponential localization holds, single-site law compactly supported with Hoelder-continuous (m+1)st derivative, complete covering condition. NOT the Gaussian law,
  and only inside the localization regime. Survey quotes, verbatim: "In dimension bigger than one, there are very few results on further smoothness of the IDS,
  even when the single site distribution is assumed to have more smoothness, except for the case of the Anderson model itself at high disorder, (see for example
  Campanino-Klein [9], Bovier-Campanino-Klein-Perez [8], Klein-Speis [37], Simon-Taylor [49])"; "Constantinescu-Froehlich-Spencer [16] showed analyticity of N(E) when SSD is analytic";
  "In the case of the Anderson model over l^2(Z^d) at large disorder the results of Bovier et.al. [8] give smoothness of N(E) when the Fourier transform h(t) of the SSD is C^infty and
  the derivatives decay like 1/t^alpha"; for Cauchy single-site law (Carmona-Lacroix) analyticity "in the entire spectrum" (Bethe lattice, all disorder: Krishna).

- **Kaminaga, Krishna, Nakamura, "A note on the analyticity of density of states", J. Stat. Phys. 149 (2012) 496-504; arXiv:1205.0077.** Read: abstract, introduction, statement of Theorem 1.
  Theorem 1: with mu having an analytic density on I', "there is h_0 > 0 such that n(lambda) is analytic on I if 0 < h < h_0" (h = hopping). Explicit constants given only
  for the uniform distribution (Section 3). Their survey, verbatim: "Among the most important other results in the multi-dimensional case are
  Bovier-Campanino-Klein-Perez [2], Constantinescu-Froehlich-Spencer [5] and Bellissard-Hislop [1] and all the available results require that h is small or the region
  of energy considered is away from the middle of the spectrum." BCKP: N(E) is (n+1)-times continuously differentiable if (1+|t|)^{d+n} phi(t) in L^1 (phi = Fourier transform of the single-site law);
  "if phi(t) decays exponentially, then N(lambda) has an analytic continuation to a strip, provided h is sufficiently small". CFS: "real analytic in E, for |Re E| large enough".
  Also: "Veselic [17] shows the Lipschitz-continuity of IDS for homogeneous Gaussian random potentials using a Wegner estimate."
  Bibliographic: BCKP, CMP 114 (1988) 439-461; CFS, J. Stat. Phys. 34 (1984) 571-596; Veselic, Lett. Math. Phys. 97 (2011) 25-27 (arXiv:1012.0393, not read). BCKP, CFS, Bellissard-Hislop: not read.
- **Consequence for E e^{-itH} (my inference, standard Paley-Wiener; not found stated for Gaussian disorder).** The diagonal element E<0|e^{-itH}|0> is the Fourier
  transform of the DOS, so analyticity of the DOS in a strip of width w gives decay O(e^{-w t}) of that single number. The multiplier of E e^{-itH} (a function of k and t),
  and its sup over k, is a different quantity (averaged spectral function at fixed k); I found no theorem for it at large disorder, except the weak-coupling
  renormalised propagator of ESY above. Gaussian SSD has Fourier transform exp(-sigma^2 t^2/2), faster than exponential, so BCKP-type hypotheses are met in principle, at h/sigma small.
  I did not extract an explicit threshold h_0/sigma, and none is claimed for d = 2.
- **Exact solvable analogue.** Cauchy single-site law: Molchanov formula, averaged resolvent exact (Carmona-Lacroix VI.3, cited in KKN, not read). Not Gaussian.
- **Verdict R2.** At arbitrary Gaussian disorder in d = 2: only the Wegner-type Lipschitz bound on the IDS. Analyticity / smoothness / time decay: large disorder only, non-effective
  for the multiplier. At sigma/J = 2.309 (hopping J per bond, 2d = 4, so J/sigma = 0.43) no result found.

## R3. Momentum distribution: CBS and CFS peaks (physics)

- **Cherroret, Karpiuk, Mueller, Gremaud, Miniatura, "Coherent backscattering of ultracold matter waves: momentum space signatures", PRA 85, 011604(R) (2012); arXiv:1108.1282.**
  Read: full text (4 pp). Abstract: "the momentum distribution of a matter wave packet launched in a random potential exhibits a pronounced coherent backscattering (CBS) peak."
  Continuum 2D/3D speckle-type potentials, diffusive-regime theory: CBS contrast C(t) = (1 + t/tau_Delta)^{-d/2} (their (10)), Gaussian peak of width set by the diffusion; enhancement
  "by a factor of two" of the density at the backscattering point in the ideal case. Numerics + diagrammatic (weak-localization) theory; not rigorous.
- **Karpiuk, Cherroret, Lee, Gremaud, Mueller, Miniatura, "Coherent forward scattering peak induced by Anderson localization", PRL 109, 190601 (2012); arXiv:1204.3451.**
  Read: full text. Abstract: "Numerical simulations show that, at the onset of Anderson localization, the momentum distribution of a coherent wave packet launched inside a random potential exhibits,
  in the forward direction, a novel interference peak that complements the coherent backscattering peak ... the signal emerges around the localization time and grows on the scale of the
  Heisenberg time associated with the localization volume." 2D continuum potential with correlation length zeta (not a lattice). Claims: in the diffusive regime "the CFS peak has a contrast in 2D of the order of 1/(k0 l)";
  in the localized regime contrast "of the order of t/tau_H" with tau_H = h nu xi^d, "rises to a contrast of order unity on the Heisenberg time scale"; "Our numerics shows that at long times t > tau_H, the CBS and CFS
  contrasts saturate at a common value smaller than unity. This dynamics cannot be captured by our theoretical approach", and "the failure of perturbative expansions beyond the Heisenberg time" needs supersymmetry or RMT.
  Source coherence matters: contrast reduced by (Delta k xi)^2.
- **Ghosh, Cherroret, Gremaud, Miniatura, Delande, "Coherent forward scattering in 2D disordered systems", PRA 90, 063602 (2014); arXiv:1410.0774.** Read: abstract, introduction, conclusion. "coherent forward scattering generally arises
  due the confinement of the wave in a finite region of space, and explain under which conditions it can be seen as a genuine signature of Anderson localization" (also a diffusing wave in a bounded volume gives it). tau_H = 2 pi nu L^2 (L << xi) or 2 pi nu xi^2 (xi << L).
- **Ghosh, Miniatura, Cherroret, Delande, PRA 95, 041602 (2017); arXiv:1607.08382** (abstract only: CFS amplitude jumps from zero to a finite value across a 3D metal-insulator transition, one-parameter scaling).
  **Ghosh, Delande, Miniatura, Cherroret, PRL 115, 200602 (2015); arXiv:1506.08116** (abstract only: finite-time scaling of the CBS width in 3D).
- **Lee, Gremaud, Miniatura, PRA 90, 043605 (2014); arXiv:1405.2979** (abstract only): 1D, "the dynamics of the CFS peak is governed by the logarithmic level repulsion between localized states, with a time scale
  that is ... twice the Heisenberg time"; stationary peak "height is exactly twice the background, reflecting the Poisson statistical properties of the eigenfunctions"; width ~ 1/localization length.
- **Micklitz, Mueller, Altland, PRL 112, 110602 (2014); arXiv:1311.2268** (abstract only): quasi-1D quench, forward coherence peak from strong localization, "microscopic, and fully time resolved" (sigma-model) description.
- **Experiments.** Jendrzejewski et al., PRL 109, 195302 (2012), arXiv:1207.4775 (abstract only): CBS of ultracold atoms, quasi-2D speckle. Labeyrie et al., EPL 100, 66001 (2012), arXiv:1206.0845 (abstract only): see correction 5.
  Lemarie, Mueller, Gueery-Odelin, Miniatura, PRA 95, 043626 (2017), arXiv:1612.02091 (abstract only): proposal for CFS in the kicked rotor ("So far, coherent forward scattering has not been observed in conservative systems").
  Hainaut et al., Nat. Commun. 9 (2018), arXiv:1709.02632 (abstract only): CBS, and CFS "observed here for the first time" in a Floquet (kicked-rotor) system.
- **Rigorous?** None of this is proved. The kinetic-limit theorems of R1 would give the leading (CBS-free) ring, since E W converges to Boltzmann; CBS and CFS are interference corrections beyond that order (for the kinetic limit they vanish).
  The time scales (Heisenberg time of a localization volume) concern times far beyond any rigorous result for the averaged channel.
- **Verdict R3.** The long-time 2D averaged momentum distribution is described by diagrammatic theory plus numerics in a continuum speckle model: CBS enhancement ~2 at early times; CFS contrast ~ t/tau_H, saturating below 1 (2D numerics)
  or exactly 2x background (1D Poisson, stationary). No lattice-Anderson numbers at sigma/J = 2.3 were read. No theorem.

## R4. Density Fourier modes, ISF, imbalance, displacement characteristic function

- **Vollhardt-Woelfle self-consistent theory.** Phys. Rev. Lett. 45, 842 (1980) and Phys. Rev. B 22, 4666 (1980) (Crossref-checked). Not read. Not rigorous (self-consistent diagrammatic approximation of the density relaxation function).
- **Schreiber et al., "Observation of many-body localization of interacting fermions in a quasi-random optical lattice", Science 349, 842 (2015); arXiv:1501.05661.** Read: introduction and experiment (extraction partly garbled). Verbatim:
  "we prepare a high-energy initial state with strong charge density wave (CDW) order ... Our main observable is the imbalance I between the respective atom numbers on even (N_e) and odd (N_o) sites
  I = (N_e - N_o)/(N_e + N_o) which directly measures the CDW order"; "in the non-interacting system the CDW vanishes asymptotically as ~ 1/xi^2 [36]". Quasi-periodic (Aubry-Andre) 1D, not random; the non-interacting (U = 0)
  data are in their Fig. 3, transition at Delta/J = 2. Observation for this project: the imbalance is the q = pi Fourier component of the density; for a translation-covariant channel it is the
  value of fibre q = pi on the diagonal initial state. I found no random-potential, 2D, single-particle version in what I read.
- **Rigorous: dynamical localization.** Aizenman, Schenker, Friedrich, Hundertmark, "Finite-volume fractional-moment criteria for Anderson localization", CMP 224 (2001) 219-253; arXiv:math-ph/9910022. Read: abstract, Appendix A (Theorem A.1, Remark 1).
  Verbatim, (A.1): "E sup_{t in R} |<x| P_{H_omega in F} e^{itH} |y>| <= A e^{-mu|x-y|}", under (1) uniformly bounded delta-moments of V and (2) conditional densities of V(x) uniformly bounded (Gaussian satisfies both;
  Remark 2 extends to (rho)^{1+q} integrable). Requirement: a uniform fractional-moment bound (A.3) on an energy set F (the "localization regime": large disorder or extreme energies, Aizenman-Molchanov, CMP 157 (1993) 245, not read).
  A, mu are not explicit in the statement. Consequence (my inference, one line): since |<x|U|y>| <= 1, E|<x|e^{-itH}|y>|^2 <= E|<x|e^{-itH}|y>|, so the averaged displacement law sum_x e^{-iq.x} E|<x|e^{-itH}|o>|^2 is bounded uniformly in t
  and analytic in |Im q| < mu (strip, no explicit width) when F = R, i.e. wherever the fractional-moment bound holds for all energies. Nothing is stated in the paper in terms of q.
  Other related moment literature: Aizenman-Elgart-Naboko-Schenker, Invent. Math. 163 (2006) 343, arXiv:math-ph/0308023 (found, not read).
- **Exact results on trees/Bethe lattice for the displacement law:** none found (only DOS analyticity: Acosta-Klein JSP 69 (1992); Krishna on Cauchy; see DKM survey).
- **Verdict R4.** Ward identity at q = 0 is trace preservation of the channel (my remark, trivial). Everything else about density modes at q != 0 (ISF, imbalance) is physics. The only rigorous quantity in q-language is the
  strip-analyticity of the displacement characteristic function in a proven localization regime, non-effective.

## R5. White noise, Markov and Lindblad disorder

- **Kang, Schenker, "Diffusion of wave packets in a Markov random potential", J. Stat. Phys. 134 (2009) 1005-1022; arXiv:0808.2784.** Read: full introduction, assumptions, Section 3 (3.1, 3.2).
  Abstract: "If the potential evolves according to a stationary Markov process, we show that the square amplitude of the wave packet converges, after diffusive rescaling, to a solution of a heat equation." Tight-binding on Z^d, bounded v_x(omega(t)).
  Method (verbatim headings): "3. Augmented space analysis", "3.1. Augmented space and Pillet's Feynman-Kac formula": E(rho_t(x,y)) = <delta_x (x) delta_y (x) 1, e^{-t(iK + i lambda V + B)} rho_0 (x) 1> on L^2(Z^d x Z^d x Omega) (their (3.5));
  Section 3.2 "Fourier Transform": a simultaneous shift of position and disorder commutes with K, V, B; the unitary (3.10) gives "K^, V^ and B act fiberwise over the torus T^d", and (3.14) E(rho_t(x,y)) = int_{T^d} e^{-ik.y} <delta_{x-y} (x) 1, e^{-t L_k} rho_{0;k} (x) 1> dl(k).
  So the fibre decomposition over k (conjugate to x - y shifts in the density matrix, i.e. the momentum transfer) is used, with contraction semigroup e^{-tL}. Pillet's formula: C.-A. Pillet, CMP 102 (1985) 237-254. Earlier: Ovchinnikov-Erikhman 1974 (Gaussian white noise, diffusion), Tcheremchantsev CMP 187 (1997), 196 (1998).
  Dimension: any d; the intro says diffusion is "not supported" heuristically in d = 1, 2 for static disorder; for the Markov model the result is stated for all d (diffusion constant not computed in d-dependent form in what I read).
- **Schenker, "Diffusion in the mean for an ergodic Schroedinger equation perturbed by a fluctuating potential", CMP 339 (2015) 859-901; arXiv:1406.4932.** Read: abstract, introduction; the text speaks of "a fiber decomposition of these operators over the torus T^d" (line 1024 of extraction). Strong static random potential
  inducing complete localization plus a small noise: diffusion constant proportional to (noise strength)^2.
  **Schenker, Tilocco, Zhang, CMP 377 (2020) 1597-1635; arXiv:1901.06598** (abstract): periodic plus fluctuating potential, any d, diffusion constant ~ inverse square of disorder at weak coupling.
  **Froehlich, Schenker, "Quantum Brownian motion induced by thermal noise in the presence of disorder", J. Math. Phys. 57, 023305 (2016); arXiv:1506.01921.** Read: abstract, introduction. Lindblad equation = Liouvillian of a random Schroedinger operator + Lindbladian;
  diffusion constant strictly positive and finite under general assumptions; tends to zero proportional to the coupling when disorder alone localizes. d = 3 setting in the text (cubic lattice).
  De Roeck-Froehlich (arXiv:0906.5178), De Roeck-Froehlich-Pizzo (arXiv:0810.4537), De Roeck-Kupiainen (arXiv:1107.4832): found by title search, not read.
- **Haken-Strobl(-Reineker).** Z. Phys. 262 (1973) 135-148 (Crossref-checked), not read. That the fibres are rank-one perturbations is my derivation, not found in a source: with dephasing generator L(rho) = -i[H0,rho] - gamma(rho - diag rho),
  diag = sum_x P_x rho P_x acts on the translation-covariant fibre q as the rank-one map |delta_0><1_q|.
- **Verdict R5.** Fibre decomposition over the torus is explicit in Kang-Schenker, Schenker and followers, but the rank-one structure of the pure white-noise case is not stated in what I read. Static Gaussian disorder (time-independent) is not covered:
  no Markov semigroup, the averaged channel does not form a semigroup.

## R6. Covariant channels; coherent part of a random-unitary channel

- **Holevo, survey "Covariant quantum dynamical semigroups: unbounded generators", arXiv:quant-ph/9701037 (Lecture Notes in Physics 1997).** Read: introduction and Sections 4-5 (partly). Content: structure (Levy-Khinchin type, cocycles) of generators of semigroups covariant under a symmetry group G;
  Theorem 1: "There is a representation g -> (D_g, a_g, b_g) of G ..."; for non-compact groups the c.p. component and the relaxing term are not separately covariant ("That this is not the case for non-compact groups"). Galilean covariant case worked out.
  Not found there: a fibre decomposition over the dual group (momentum transfer) of a covariant CHANNEL with contractivity of fibres. Holevo, J. Math. Phys. 37 (1996) 1812, Rep. Math. Phys. 33 (1993) 95, Izv. Math. 59 (1995) 427: bibliographic only.
  Holevo's description of "Weyl covariant" is Gaussian/quasi-free on CCR; the channel of our model is not of that type.
- **Coherent/incoherent split.** For Phi(rho) = E[U rho U*], one has the identity Phi(rho) = (EU) rho (EU)* + E[(U - EU) rho (U - EU)*], both terms completely positive (my one-line derivation; no source found stating it for random-unitary channels in this form).
  Related practice: in the diagrammatic Bethe-Salpeter equation, E[G (x) G*] = E G (x) E G* + (ladder/crossed corrections) is the standard split of the physics literature (not read here); in ESY the ladder diagrams "with renormalized propagator" (abstract of (b))
  correspond to the leading terms. In Kurecic-Osborne (R7) the leading term of the expansion is exactly of the form (EU) rho (EU)*-type plus a dephasing term (see R7).
- **Verdict R6.** The general structure theory of covariant semigroups exists (Holevo); a fibre decomposition for the translation-covariant averaged channel of an Anderson-type model: not found.

## R7. Kurecic-Osborne stochastic integral representation

- **I. Kurecic, T. J. Osborne, "Stochastic integral representation for the dynamics of disordered systems", arXiv:1809.04341; Phys. Rev. A 107, 042213 (2023).** Read: full text (6 pp, arXiv v1), including supplementary start.
  Setting: H(x) = H0 + sum_j x_j D_j, x_j Gaussian with std gamma (footnote: "not fundamental ... easily generalised to any divisible disorder distribution"). Representation (their (24)-(26)): S(t) = E[e^{itH}] = int T exp( int_0^1 K ds + gamma t sum_j int_0^1 D_j dz_j ) dmu(z),
  K = itH0 - (gamma^2 t^2/2) sum_j D_j^2, dz_j = -z_j/(1-s) ds + dW_j (Brownian bridge). "It is important to note that Eq. (20) is an equality" (their (20) is the single-variable case). Derived in the single-variable case H = A + xB, extension called "entirely straightforward".
  First term of the stochastic Dyson series: S_1(t) = e^{itA - gamma^2 t^2 B^2/2}; for the density operator, rho(t) ~ e^{L}[rho(0)], L(X) = it[A,X] - (gamma^2 t^2/2){B,X} + gamma^2 t^2 B X B, "a generator of Lindblad form, meaning that the evolution e^L is completely positive".
  Claims: "the series in O(gamma) is actually convergent" is introduced with "one can argue"; no proof, no explicit bound on the remainder; "Because the diffusive solution generically supplies an exponential suppression in t" (this refers to the Gaussian factor e^{-gamma^2 t^2/2}).
  Examples: DOS and spectral form factor of the 1D Anderson model on 30 sites (100 samples, times up to about 5), X(t) = e^{2it - gamma^2 t^2/2}(1 + gamma^2 t^2/2) J_0(2t) - ... second order (their (37)); OTOC formula only. No 2D, no momentum-space or channel-in-Fourier statement.
  Observation (mine, from their (24)-(25),(31) with D_j = |j><j|): sum_j gives L(X) = it[A,X] - gamma^2 t^2 (X - diag X), i.e. a Haken-Strobl dephasing generator with time-dependent rate gamma^2 t^2; its fibres over momentum transfer are rank-one perturbations. Not stated in the paper.
- **Use by others.** OpenAlex lists cited_by_count = 1 for the PRA version but returns no citing record; Semantic Scholar was rate-limited / empty; title search for "Brownian bridge representation of the disorder-averaged propagator" found nothing relevant. Brownian-bridge formula in momentum space: not found.
- **Verdict R7.** An exact formula (one Gaussian variable) plus an uncontrolled expansion; the leading term is a Gaussian-in-time decay and a CP Lindblad-like map. No rigorous control of the remainder at finite disorder; so it supplies a hypothesis (Haken-Strobl-like leading term with rate ~ sigma^2 t^2) not a result.

---

## Not found (search strings tried)

arXiv API (export.arxiv.org), field-qualified: `all:"quantum diffusion" AND au:Erdos`; `au:Chen AND all:"Anderson model" AND all:Boltzmann`; `au:Erdos AND au:Yau AND all:"Boltzmann equation"`; `all:"Markov random potential"`;
`all:"Regularity of the density of states" AND au:Krishna`; `all:"coherent forward scattering"`; `all:"coherent backscattering" AND au:Cherroret`; `au:Holevo AND all:covariant AND all:semigroup`; `all:Haken-Strobl`; `au:Lukkarinen AND au:Spohn`;
`au:Dietlein AND au:Elgart`; `all:"kinetic" AND all:"Anderson" AND all:"two dimensions" AND all:"weak coupling" AND all:lattice` (nothing); `all:"disorder-averaged" AND all:"density matrix" AND all:Anderson AND all:channel` (nothing);
`all:"covariant" AND all:"quantum channel" AND all:"translation" AND all:lattice AND all:Fourier` (nothing); `all:"translation covariant" AND all:"quantum channel" AND all:"momentum transfer"` (nothing); `au:Holevo AND all:"translation-covariant"` (nothing);
`all:"Anderson model" AND all:"averaged Green function" AND all:analytic AND all:Gaussian` (nothing); `all:"density of states" AND all:Gaussian AND all:"Anderson model" AND all:"real analytic"` (nothing); `all:"averaged Green function" AND all:"Anderson model" AND all:"all disorder"` (nothing);
`au:Micklitz AND all:"coherent backscattering" AND all:localization` (nothing); `all:"Anderson" AND all:"Schenker" AND all:"decoherence" AND all:"Lindblad" AND all:diffusion` (nothing); `au:Krishna AND all:"Cauchy" AND all:"Bethe lattice" AND all:analyticity` (nothing).
Crossref bibliographic queries: titles of Spohn 1977, ESY three papers, Chen, CFS, BCKP, Klein-Speis, Campanino-Klein, KKN, Vollhardt-Woelfle, Haken-Strobl, Aizenman-Molchanov, Veselic, Holevo (used for volume/page checks only; Ovchinnikov-Erikhman and Pillet: from the Kang-Schenker reference list).
OpenAlex search `Brownian bridge representation disorder-averaged propagator`: nothing relevant.
Not available: MathSciNet, zbMATH, Google Scholar, Scite (paid), Semantic Scholar (rate-limited).
Not searched for lack of time and so possibly missed: rigorous results on the averaged Green function of the 2D Gaussian Anderson model via supersymmetry for band models (Disertori-Lager arXiv:1606.09387, Disertori-Spencer-Zirnbauer arXiv:0901.1652; found by title, not read: they concern band matrices and hyperbolic sigma models, not Z^2 Anderson);
explicit thresholds in the Aizenman-Molchanov criterion for Gaussian disorder in d = 2; Bellissard-Hislop; Bethe-Salpeter/CPA literature on E[G (x) G*].
