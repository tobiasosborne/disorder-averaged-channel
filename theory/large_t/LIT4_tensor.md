# LIT4: tensor-network representations of the disorder average

Sweep date 2026-12-05. Tool: web search plus fetches of arXiv abstract pages. No full PDF could be parsed, so no
entry is [F] in the strict sense; the fetched abstract pages were summarized by a small model, so abstract-level
statements are marked [A] and anything seen only in a search result is [S]. One page (ar5iv of 1910.11359, results
section) was read in summary form; it is marked [A+] (abstract plus a summary of the body). Nothing below is
marked [M] except where stated.

Codes: [F] full text read, [A] abstract read, [S] search snippet only, [M] memory, not verified.

---

## A. Verified references by item

### Item 1. Exact disorder averaging by ancilla superposition, simulated with tensor networks

1. B. Paredes, F. Verstraete, J. I. Cirac, "Exploiting quantum parallelism to simulate quantum random many-body
   systems", Phys. Rev. Lett. 95, 140501 (2005), arXiv:cond-mat/0505288. [A]
   All values of the random parameters are held at once in a superposition in an auxiliary system, so one
   evolution of the joint state contains all disorder realizations. The authors apply it to random quantum spin
   chains, where the joint problem is a 1D lattice problem for DMRG/MPS methods, and propose an optical-lattice
   implementation with a second atomic species. The earliest reference I found for the idea. (My memory of the
   citation was correct.)

2. F. Andraschko, T. Enss, J. Sirker, "Purification and many-body localization in cold atomic gases",
   Phys. Rev. Lett. 113, 217201 (2014), arXiv:1407.4251. [A]
   DMRG with a purification that averages exactly over binary disorder, so the data have no sampling noise.
   Times up to about ten times longer than in the clean case. Finds logarithmic entanglement growth and Poisson
   level statistics in a Bose-Hubbard chain and an XXZ chain.

3. T. Enss, F. Andraschko, J. Sirker, "Many-body localization in infinite chains", Phys. Rev. B 95, 045121 (2017),
   arXiv:1608.05733. [A]
   Infinite-chain (iTEBD-type) time evolution of the Heisenberg chain with binary disorder, starting from the Néel
   state. Order parameter decays to a nonzero value in the localized phase; entanglement growth is sub-ballistic in
   the ergodic phase. The search result describes it as using the purification approach in the thermodynamic limit;
   I did not confirm this wording on the abstract page.

4. C. Hubig, J. I. Cirac, "Time-dependent study of disordered models with infinite projected entangled pair
   states", SciPost Phys. 6, 031 (2019), arXiv:1812.03801. [A]
   iPEPS real-time evolution after a global quench, plus disorder averaging by ancilla spins that restores
   translation invariance. Test case: square-lattice Heisenberg model with a two-valued disorder field, short
   times only. THE FIRST PEPS (2D) version of the ancilla idea that I found.

5. A. Kshetrimayum, M. Goihl, J. Eisert, "Time evolution of many-body localized systems in two spatial
   dimensions", Phys. Rev. B 102, 235132 (2020), arXiv:1910.11359. [A+]
   iPEPS with the disorder placed in an auxiliary spin system (exact disorder average under dynamics) for 2D
   interacting spin/fermion models with discrete disorder. The noninteracting comparison (Delta = 0) is done by
   a separate finite-size free-fermion computation, not by iPEPS (L = 10, 20, 40, 100 samples, evolution only a
   few tunnelling times, h = 4, 10, 100, Néel start). They report "no signatures of dynamical localization on the
   time scales considered" for the discretely disordered case and attribute it to large gaps between discrete
   disorder levels (an effective high-coordination hopping problem); with continuous disorder the imbalance at
   strong h persists. They say h = 4 is compatible with rigorous localization proofs. The iPEPS runs use bond
   dimension D = 4, 5, with a large local (physical times auxiliary) dimension. They do not analyse entanglement
   of the auxiliary spins for the free-fermion case. The abstract's phrase "Anderson localization is absent"
   therefore refers to discrete disorder and short times, not to Gaussian disorder, and was not computed by a
   tensor network.

6. H. Zhu, D.-Z. Wang, S.-J. Ran, G.-F. Zhang, "Statistics-encoded tensor network approach in disordered quantum
   many-body spin chains", arXiv:2508.16286 (2025; a DOI 10.1103/vb4b-m5h6 is listed, venue not confirmed). [A]
   Disorder placed in an auxiliary layer averaged separately, restoring translation invariance and giving an MPO
   transfer matrix. Gives formulas for uniform AND Gaussian disorder, and a discretization criterion
   n >> alpha^2 t^2 (n levels, disorder strength alpha, time t). Works best at weak disorder. Spin chains only.
   Closest item to "continuous Gaussian disorder by discretized ancilla". The condition n >> alpha^2 t^2 is the
   paper's statement; I did not check its derivation.

7. K. Vervoort, W. Tang, N. Bultinck, "Extracting average properties of disordered spin chains with
   translationally invariant tensor networks", SciPost Phys. Core 9, 040 (2026), arXiv:2504.21089. [A]
   Disorder averages of Gibbs-state quantities by one translationally invariant MPO, no sampling; benchmark: the
   infinite-randomness point of the random transverse-field Ising chain. Equilibrium, not dynamics; spin chains.

8. G. C. Santra, P. Hauke, "Disorder-averaged Qudit Dynamics", arXiv:2412.17519 (2024). [A]
   Exact closed-form disorder averages for Hamiltonians that are periodic matrices; averaged dynamics acts as an
   open-system channel. No tensor network; relevant only as a statement that the averaged evolution is a channel.

Gaussian disorder / continuous ancilla: only item 6 treats Gaussian disorder, and only via discretization on
spin chains. I found no paper with a continuous (bosonic) ancilla mode carrying Gaussian disorder in a tensor
network. A search on Gaussian purification of bosonic states returned only generic bosonic-Gaussian-channel
theory (mode counts for purification), not disorder averaging. [S]

Single-particle Anderson localization by ancilla purification: none found. The closest are items 4 and 5 (2D) and
item 2 (bosons in 1D).

### Item 2. Influence-functional, influence-matrix, process-tensor methods

9. M. Sonner, A. Lerose, D. A. Abanin, "Characterizing many-body localization via exact disorder-averaged
   quantum noise", Phys. Rev. B 105, L020203 (2022), arXiv:2012.00777. [A]
   Feynman-Vernon influence matrix of a disordered spin chain with an EXACT disorder average in the
   thermodynamic limit (self-consistency equation). Treated as a wavefunction in time, the influence matrix has
   slow growth of temporal entanglement in the MBL phase, so MPS calculation of temporal correlations is
   efficient. The journal reference was taken from a search result, not the arXiv page (the arXiv page lists none).

10. A. Lerose, M. Sonner, D. A. Abanin, "Influence matrix approach to many-body Floquet dynamics", Phys. Rev. X 11,
    021040 (2021), arXiv:2009.10105. [A]
    Influence matrix of a translation-invariant Floquet system as a self-consistent bath; MPS in time when
    temporal entanglement is low; exact "perfect dephaser" points including dual-unitary circuits.

11. M. Sonner, A. Lerose, D. A. Abanin, "Influence functional of many-body systems: temporal entanglement and
    matrix-product state representation", Ann. Phys. (2021), arXiv:2103.13741 (DOI 10.1016/j.aop.2021.168552). [A]
    Influence functional as an MPS in time, models from thermalizing to MBL; temporal entanglement can be much
    lower than spatial entanglement; with disorder averaging, temporal entanglement entropy grows
    logarithmically in time (discrete time-crystal response).

12. J. Thoenniss, A. Lerose, D. A. Abanin, "Nonequilibrium quantum impurity problems via matrix-product states in
    the temporal domain", Phys. Rev. B (2023), arXiv:2205.04995; and J. Thoenniss, M. Sonner, A. Lerose,
    D. A. Abanin, arXiv:2211.10272. [S]
    Influence functional of a noninteracting bath as a temporal MPS: temporal area law for short-range-correlated
    initial states, logarithmic growth for Fermi-sea initial states. Journal reference not verified.

13. "Entanglement Entropy of Free Fermions in Timelike Slices", arXiv:2210.03134. [S]
    Snippet says temporal entanglement of the influence matrix at infinite temperature is sublinear in time for
    free-fermion and interacting models. Authors and venue not checked.

Two-dimensional influence-matrix version with disorder: NOT found. Process-tensor with disorder average: not
found (search returned only the ancilla papers above).

### Item 3. Disorder-free localization

14. A. Smith, J. Knolle, D. L. Kovrizhin, R. Moessner, "Disorder-free localization", Phys. Rev. Lett. 118, 266601
    (2017), arXiv:1701.04748. [A]
    Translation-invariant model of spins and fermions with extensively many conserved quantities; the conserved
    degrees of freedom, prepared in a superposition, act as emergent disorder, localizing the fermions. The
    emergent disorder is binary.

15. A. Smith, J. Knolle, R. Moessner, D. L. Kovrizhin, "Dynamical localization in Z_2 lattice gauge theories",
    Phys. Rev. B 97, 245137 (2018), arXiv:1803.06574. [A]
    2D fermions coupled to Z_2 gauge fields; localization diagnosed by dynamics, entanglement and spectra; binary
    disorder in d > 1 gives a quantum-percolation delocalization transition; interactions give logarithmic
    entanglement growth.

16. A. Smith, J. Knolle, D. L. Kovrizhin, R. Moessner, PRL 119, 176601 (2017), arXiv:1705.09143, "Absence of
    ergodicity without quenched disorder: from quantum disentangled liquids to many-body localization". [S]
    Title and numbers from a search result only; author order in the snippet (Smith, Knolle, Moessner, Kovrizhin)
    differs from my memory, not resolved.

17. P. Karpov, R. Verdel, Y.-P. Huang, M. Schmitt, M. Heyl, "Disorder-free localization in an interacting
    two-dimensional lattice gauge theory", Phys. Rev. Lett. 126, 130401 (2021), arXiv:2003.04901. [A]
    Rigorous percolation bound on the transition; simulation with a variational classical-spin-network
    wavefunction, not a tensor network.

18. Google Quantum AI et al., "Observation of disorder-free localization using a (2+1)D lattice gauge theory on a
    quantum processor", arXiv:2410.06557. [S]
    2D tensor-network simulations are used only as a benchmark of the experiment; the snippet says little is known
    quantitatively about 2D disorder-free localization beyond the free-fermion limit. Authors not listed.

19. Zhu, Heyl, Kitaev honeycomb disorder-free localization, arXiv:2012.05753. [S]
    Subballistic entanglement growth. Citation details not verified.

Systematic search for a PEPS/tensor-network treatment of disorder-free localization in 2D found only items 17-19
(variational network, experiment benchmark); no dedicated tensor-network study.

### Item 4. Tensor-network / DMRG treatment of supersymmetric or replica transfer matrices

20. J. B. Marston, S.-W. Tsai, "The Chalker-Coddington network model is quantum critical", Phys. Rev. Lett. 82,
    4906 (1999), arXiv:cond-mat/9812261. [A, from search description]
    Maps the anisotropic network model to a 1D non-Hermitian non-compact supersymmetric chain of interacting
    bosons and fermions and applies DMRG; on-site Hilbert space is infinite-dimensional, so it is truncated.
    Argues criticality through a generalized Lieb-Schultz-Mattis theorem.

21. S.-W. Tsai, J. B. Marston, "Study of critical behavior of the supersymmetric spin chain that models plateau
    transitions in the integer quantum Hall effect", arXiv:cond-mat/9908180; and C. Kondev, J. B. Marston,
    arXiv:cond-mat/9612223 ("Supersymmetry and localization in the quantum Hall effect"). [S]
    DMRG with finite-size scaling of the superspin chain, benchmarked first on the S=1 chain. This is the only
    DMRG-on-supersymmetric-transfer-matrix work I found. Journal references not verified.

22. M. R. Zirnbauer, "Towards a theory of the integer quantum Hall transition: from the nonlinear sigma model to
    superspin chains", arXiv:cond-mat/9410040. [S]
    Derivation of the superspin chain from an anisotropic network model.

23. B. Couvreur, E. Vernier, J. L. Jacobsen, H. Saleur, "On truncations of the Chalker-Coddington model",
    arXiv:1809.07429. [S]
    Finite-degrees-of-freedom truncations of the superspin chain (loop model). Authors from snippet only.

24. Grassmann tensor RG: Z.-C. Gu, F. Verstraete, X.-G. Wen, Grassmann tensor network states (cited in the
    Wess-Zumino tensor paper, arXiv:1801.04183); GrassmannTN package, arXiv:2309.07557. [S]
    The Wess-Zumino paper (arXiv:1801.04183, JHEP03(2018)141) states that tensor methods avoid the sign problem of
    supersymmetric models because they are deterministic. Not disordered.

25. Non-compact variables in TRG: D. Kadoh, Y. Kuramashi, Y. Nakamura, R. Sakai, S. Takeda, Y. Yoshimura,
    "Tensor network analysis of critical coupling in two dimensional phi^4 theory", JHEP 05 (2019) 184,
    arXiv:1811.12376. [A]
    Field variable discretized by Gauss-Hermite quadrature, with the tensor index dimension set by the order K.
    Gives the standard device for a non-compact real variable; nothing on disorder or supersymmetry.

26. O. Evnin, "Analytic and numerical toolkit for the Anderson model in one dimension", Phys. Rev. B 112, L180203
    (2025), arXiv:2507.06903. [A]
    Supersymmetry-based linear integral equation for the density of states for arbitrary on-site distribution;
    no tensor network.

27. Rigorous supersymmetric hierarchical models (PMC7567744, "A supersymmetric hierarchical model for weakly
    disordered 3d semimetals") and Disertori-Spencer-Zirnbauer, Commun. Math. Phys. (2010) H^{2|2} model
    (DOI 10.1007/s00220-010-1117-5). [S]
    Rigorous analysis of supersymmetric lattice models, not tensor-network. Authors/titles from snippets only.

I found NO paper contracting the supersymmetric or replica lattice field theory of the Anderson model (or a
localization problem other than the 1D superspin chain of items 20-21) as a 2D tensor network (boundary MPS, CTM,
TRG).

### Item 5. Deterministic alternatives to transfer-matrix sampling

28. Z. Qi, Y. Zhang, M. Qin, H. Weng, K. Jiang, "Anderson localization: a density matrix approach",
    arXiv:2509.26206. [A]
    Extracts the localization length from a modular density matrix in quasi-1D strips, as an alternative to the
    transfer matrix; 3D Anderson model, 2D with spin-orbit, interacting extensions. Still sampling over disorder
    (I did not check this; the abstract summary does not say). Not a deterministic density evolution.

29. Rizzo, Tarzia et al. (Bethe-lattice IPR via cavity), arXiv:2406.18748 and related Bethe-lattice papers
    (2304.10365). [S]
    Population dynamics (stochastic sampling of a population of cavity Green functions). Not deterministic.

30. A. MacKinnon, B. Kramer (1981, 1983) transfer-matrix method; reviews arXiv:cond-mat/0212569 and
    arXiv:2207.09890. [S]
    Standard sampling method; QR-stabilized product of random transfer matrices.

No tensor-network, deterministic density-evolution or MPS-law-of-the-boundary-Green-matrix method for wide strips
was found. Searches on this: "boundary Green matrix half-plane distribution MPS", "density evolution transfer
matrix strip", "Chalker-Coddington tensor network contraction" all returned nothing relevant.

### Item 6. Deterministic tensor-network computation of 2D disordered single-particle dynamics; entanglement of the purified disorder state

- Items 4 and 5 above are the only 2D time-evolution results with an ancilla-purified exact average; both use
  discrete (2-valued, 3-level) disorder, short times, and interacting spin models. The noninteracting 2D case
  was not computed by tensor network in either.
- Other 2D MBL PEPS work (arXiv:1811.04126 "Many-body localization in two dimensions from projected
  entangled-pair states", arXiv:1711.02678 "Signatures of the many-body localized regime in two dimensions") [S]:
  titles only from search results; authors not checked, and I did not check whether they sample or average.
- L. Humpert, D. M. Kennes, J.-N. Herre, "Tree tensor networks for many-body localization in two dimensions",
  arXiv:2512.19389 (Dec 2025). [A]
  Interacting disordered Heisenberg model in 2D, tree tensor networks with optimized layout; not Anderson.
- Entanglement of the physical state in 2D disordered free fermions (not of the purified state):
  Y. Zhao, J. Sirker, Phys. Rev. B 100, 014203 (2019), arXiv:1906.03503. [A] Logarithmic entanglement growth after
  a quench in a weak-localization regime before Anderson localization sets in. L. Pastur, V. Slavin,
  arXiv:1408.2570, and arXiv:1408.5850 and arXiv:1205.5225: area law for the Anderson-model ground-state
  entanglement entropy in d = 1, 2, 3. [S] arXiv:2208.11409: volume law for random bipartitions. [S]
  None of these concerns the ancilla (purified-disorder) state, so none answers the question asked in item 6.
- No paper found that states the entanglement scaling of the purified-disorder state for free fermions in 2D.

### Item 7. Rigorous error control

31. S. Ono, Y. Zhang, H. C. Po, "Toward bootstrapping tensor-network contractions", arXiv:2603.17856 (March 2026). [A]
    Converts contraction into a convex optimization with certified lower and upper bounds on observables;
    demonstrated for translation-invariant MPS only. This is the nearest to a certified contraction.

32. T. Ebel, T. Kennedy, S. Rychkov, "Tensor renormalization group meets computer assistance", arXiv:2506.03247
    (2025). [S]
    Rigorous interval-arithmetic estimates for a TRG map in Hilbert-Schmidt norm (Ising-type tensor); aimed at a
    computer-assisted construction of fixed points. Authors and venue from a search snippet.

33. G. Ceruti, C. Lubich, D. Sulz, "Rank-adaptive time integration of tree tensor networks", SIAM J. Numer. Anal.
    (2023), arXiv:2201.10291. [S]
    Rank-adaptive integrator with an error bound independent of small singular values. This is an integrator for
    a differential equation with truncation tolerance; the error bound is theoretical for the dynamical low-rank
    problem; whether it covers the quantum many-body case with explicit constants was not checked.

34. Classical stochastic-process TEBD with an upper bound on the L1 truncation error per step, summed into a
    total bound: arXiv:1006.2639. [S] Statement for stochastic (non-unitary) dynamics only.

35. A PEPS Monte Carlo paper (arXiv:1309.4880 "Markov chains for tensor network states") applies triangle and
    Cauchy-Schwarz inequalities to bound the error of boundary contraction. [S]

36. Light-cone paper arXiv:2201.08402 states that the discarded weight is only a heuristic, not an upper bound
    on the error of observables, in infinite-system TEBD. [S]

Conclusion for item 7: per-step truncation errors can be tracked; I found no theorem giving an a priori or a
posteriori bound for general MPS real-time evolution or for 2D PEPS contraction. The 2026 bootstrap paper gives
certified bounds but for translation-invariant MPS only.

---

## B. Direct answers

**Q1. Has the disorder average of the 2D Anderson model (single particle) been computed by a tensor-network
method?**
No such paper found. The only 2D tensor-network paper with an exact (ancilla) disorder average
(Hubig-Cirac 2019, Kshetrimayum-Goihl-Eisert 2020) treats interacting spin or fermion models with discrete disorder
at short times. Kshetrimayum et al. compare with free fermions but compute those by exact single-particle
dynamics on finite samples, not by tensor network, and with discrete (and for comparison continuous) disorder.
Their statement that Anderson localization is "absent" is a finite-time, discrete-disorder statement with a
mechanism given in the paper (discrete-level gaps); it is not evidence about Gaussian disorder. Evidence: items 4,
5. [A, A+]

**Q2. Is the ancilla-purification idea known, and where has it been carried out?**
Yes. Paredes-Verstraete-Cirac 2005 (random spin chains, DMRG, proposal). Then Andraschko-Enss-Sirker 2014 and
Enss et al. 2017 (MBL in 1D chains with binary disorder, finite and infinite), Hubig-Cirac 2019 (2D iPEPS,
binary disorder), Kshetrimayum-Goihl-Eisert 2020 (2D iPEPS MBL), Zhu et al. 2025 (SeTN: statistics-encoded
tensor network, also Gaussian disorder by discretization, spin chains) and Vervoort-Tang-Bultinck (MPO for
averaged Gibbs states). The same principle underlies disorder-free localization (conserved ancilla degrees of
freedom in superposition). It has been done with discrete registers only, with Gaussian disorder only through
discretization (Zhu et al.). No continuous bosonic ancilla mode found. Not done for one particle, for the
Anderson model in 2D, nor with a tree/MERA ansatz for the joint state (a MERA/tree for the ancilla state was
searched for and not found; tree networks appear only for sampled 2D MBL). [A]

**Q3. Has the supersymmetric/replica lattice field theory of a localisation problem been contracted as a tensor
network, and where?**
Only in 1D: the DMRG studies of the superspin chain of the Chalker-Coddington network model (Kondev-Marston,
Marston-Tsai, Tsai-Marston 1997-1999), which treat the transfer direction as imaginary time of a
non-compact superspin chain and truncate the infinite on-site Hilbert space. No contraction of a 2D
supersymmetric or replica lattice field theory of the Anderson model by boundary MPS, CTM or TRG was found.
Grassmann TRG exists (Gu-Verstraete-Wen; Wess-Zumino model) and Gauss-Hermite TRG exists for non-compact real
fields (Kadoh et al.), but they have not been combined for disorder. Evidence: items 20-25. [A for 20, 25; S for
others]

**Q4. What is known about the entanglement of purified-disorder states or the temporal entanglement of localized
systems?**
Known: (a) in 1D MBL, spatial entanglement of the averaged-purified state grows logarithmically (Andraschko et
al.), and the temporal entanglement of the disorder-averaged influence matrix grows slowly in MBL, with
logarithmic growth in a disordered Floquet time-crystal example (Sonner et al. 2021, 2022); (b) temporal
entanglement for noninteracting baths is area law or logarithmic depending on the initial state (Thoenniss et al.,
snippet); (c) Kshetrimayum et al. report slow entanglement growth at strong disorder in 2D with D = 4, 5 and
large auxiliary-spin dimension, interacting only; (d) Zhao-Sirker find logarithmic entanglement growth of the
physical state in 2D free fermions before localization. Unknown: entanglement of the purified-disorder state for
Gaussian disorder in 2D (any single-particle problem), and temporal entanglement of the averaged influence matrix
for the Anderson model in 2D. [A, S]

**Q5. What looks new and what is clearly not new?**
Not new: (i) ancilla superposition as exact disorder averaging (2005); (ii) combining it with DMRG/MPS (2005,
2014), iPEPS in 2D (2019, 2020); (iii) discretization of Gaussian disorder into an auxiliary layer (Zhu et al.
2025); (iv) influence matrices with exact disorder average (Sonner et al.); (v) DMRG on a supersymmetric
transfer matrix with non-compact bosons (Marston-Tsai, 1D chain only).
Looks new (not found in this sweep, which is not exhaustive): applying any of these to the single-particle 2D
Anderson model with Gaussian disorder; compressing the law of the boundary Green matrix of a half-plane as an
MPS along the cut; contracting a supersymmetric/replica lattice field theory of the Anderson model by a 2D
tensor-network scheme; a deterministic (non-sampled) alternative to MacKinnon-Kramer for wide strips; a
certified bound for any of these. Absence from a search is not proof of absence; terms such as "density
evolution", "Gaussian ancilla" or "boundary Green matrix" may be used under different names.

---

## C. Conflicts and warnings

1. Cost of the purified state. Single-particle structure helps: the joint state lives in a space of one particle
   times the ancilla register, and the dynamics is quadratic in particle operators, but the ancilla register
   has one continuous mode per site. The Kshetrimayum et al. runs needed a large local dimension (physical times
   auxiliary) and had to keep D = 4, 5. The disorder-averaged state of an Anderson system is a mixed state with
   an exponentially large number of branches; whether its entanglement is area-law is unknown. [A+, inference]

2. Discretization of Gaussian disorder. Zhu et al. give the criterion n >> alpha^2 t^2, meaning the number of
   quadrature points must grow with the time and disorder strength squared; at strong disorder, the regime where
   Anderson localization is clearest, the method is said to be hard (it "works best at weak disorder"). This is
   the opposite of the intermediate-disorder regime of interest. [A]

3. Discrete disorder can destroy localization. Kshetrimayum et al. see no localization for three-level disorder
   because sites with equal disorder values decouple from the rest by energy gaps (dynamics reduces to a
   percolation-like hopping problem). A coarse ancilla discretization therefore can give qualitatively wrong
   large-time physics; this must be checked by convergence in the number of levels. [A+]

4. Long-time, large-scale localization in 2D. Zhao-Sirker report a weak-localization regime with logarithmic
   entanglement growth before Anderson localization sets in, with a localization length exponentially large in
   1/disorder compared with the mean free path. Tensor-network times probably reach only the early regime. [A]

5. Temporal entanglement is not guaranteed small. Sonner et al. find logarithmic growth of temporal entanglement
   in disordered Floquet systems; the temporal-MPS cost then grows polynomially with time. No 2D statement
   exists. [A]

6. Non-compact supersymmetric variables. The DMRG studies of the superspin chain need truncation of an infinite
   on-site Hilbert space and use a non-Hermitian chain (Marston-Tsai). A snippet from the Efetov-sigma-model
   search records that the exact generating function of the zero-dimensional unitary-class model questions a
   functional-RG treatment (Rancon-Balog, arXiv:2009.02958). [S] I found no paper analysing sign or
   oscillation problems of a bosonic-fermionic lattice field theory under TRG or boundary-MPS contraction;
   Gauss-Hermite TRG for real fields (Kadoh) is for positive Boltzmann weights. The supersymmetric weights of the
   Anderson model are not positive and have non-compact directions with convergence factors; this is flagged as a
   risk, not a found result.

7. Certification. No theorem bounding the truncation error of MPS time evolution or of 2D contraction was found
   (Section A, item 7); the only certified-contraction proposal (2026) covers translation-invariant MPS. A
   sampled or truncation-weight "error" is a heuristic. [A, S]

8. Citation caution. Items marked [S] have title, authors and numbers from search results only. Several
   authors/venues (items 12, 13, 16, 18, 19, 21-23, 27, 32-36) should be checked before use in the ledger.

---

## D. Searches made (web search unless marked fetch)

Searches (30):
1. Paredes Verstraete Cirac Exploiting quantum parallelism...
2. Andraschko Enss Sirker Purification and many-body localization in cold atomic gases
3. Enss Andraschko Sirker many-body localization in infinite chains
4. Sonner Lerose Abanin exact disorder-averaged quantum noise
5. Lerose Sonner Abanin Influence matrix approach to many-body Floquet dynamics
6. Smith Knolle Kovrizhin Moessner Disorder-free localization PRL 2017
7. disorder-free localization two dimensions tensor network Z2 gauge entanglement growth
8. Marston Tsai Chalker-Coddington network model is quantum critical superspin chain
9. DMRG supersymmetric spin chain integer quantum Hall transition
10. tensor network Anderson localization disorder average single particle two dimensions
11. Grassmann tensor renormalization group disordered system supersymmetry localization
12. Anderson localization strip density evolution deterministic transfer matrix alternative to MacKinnon-Kramer
13. Kshetrimayum Goihl Eisert noninteracting fermions 2D iPEPS auxiliary spins
14. temporal entanglement influence matrix Anderson localization noninteracting fermions
15. process tensor MPO disorder-averaged dynamics exact averaging ancilla
16. purification disorder average continuous Gaussian disorder MPS ancilla bosonic mode
17. Anderson model Green function boundary matrix half-plane MPS recursive Green function
18. supersymmetry method Anderson lattice sigma model tensor network contraction
19. rigorous error bound MPS time evolution truncation error TEBD TDVP
20. rigorous error bounds tensor network contraction PEPS boundary MPS
21. interval arithmetic validated numerics tensor network computer-assisted proof
22. entanglement of disorder-averaged state ancilla purification volume law 2D free fermions
23. Gaussian disorder discretization Gauss-Hermite ancilla qudit tensor network
24. Thoenniss Lerose Abanin nonequilibrium impurity problems temporal MPS
25. Ceruti Kusch Lubich rank-adaptive tree tensor network error bound
26. TRG scalar field non-compact variable Hermite basis phi^4
27. population dynamics cavity Anderson localization Bethe lattice
28. Chalker-Coddington tensor network contraction Lyapunov exponents deterministic transfer matrix
29. Anderson localization 2D free fermions iPEPS Gaussian fermionic state dynamics
30. Efetov supersymmetry sigma model lattice numerical renormalization non-compact sign problem

Page fetches (arXiv abstract pages): 1910.11359 (also ar5iv body summary), 2012.00777, 2509.26206, cond-mat/0505288,
1812.03801, 2504.21089, 2508.16286, 2507.06903, 1701.04748, 2603.17856, 2412.17519, 2003.04901, 1803.06574,
2103.13741, 2512.19389, 1906.03503, 2003.00149, 1811.12376. A direct PDF fetch of 1910.11359 returned binary
only.
