# LIT4 verification note (2026-12-05)

Method: web fetch and search only. PDFs were fetched by the fetch tool and converted to text locally with pdftotext, so FULL means the text of the whole PDF was read.

## (1) OpenAI preprint, "Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder", 23 Sep 2026

- Exists: FULL. The GitHub directory in openai/math lists `README.md`, `paper.pdf` and `build/`. The README gives only title, byline "OpenAI . September 23, 2026" and a BibTeX key. I read the whole 4349-line text of paper.pdf (760 KB).
- Authors: FULL. The only author is "OpenAI". No individuals are named.
- Distribution: FULL. Uniform only. Abstract: "we prove that the nearest-neighbor Anderson operator on the square lattice with independent uniform site potentials almost surely has pure-point spectral type throughout its spectrum. This resolves the pure-point assertion of the two-dimensional Anderson localization conjecture for the uniform single-site law."
  - Setup: v_x i.i.d. uniform on [-h,h], h>0. The paper says any nondegenerate uniform interval reduces to this one by a shift.
  - Gaussian disorder is not covered. In the text, Gaussian appears only in a literature remark about another group's weak-disorder results ("Gaussian iid potentials", Black-Drogin-Hernandez), which the paper says "neither imply nor contradict" its result.
  - The paper does not claim that its method extends to Gaussian or general absolutely continuous laws. The proof uses the bounded support. For example: "The bounded physical distribution requires a truncated version and a relative estimate for its error", and Cauchy-law closing values are truncated.
- Theorem 1.1 (FULL): "For each fixed h > 0, almost surely H_v has pure-point spectral type, admits a complete orthonormal eigenbasis, and has spectrum sigma(H_v) = [-4-h, 4+h]. Its eigenvalues are dense in this interval. The probability-one event in this statement is allowed to depend on h."
  - It also says "Pure-point spectral type means that the closed span of the eigenvectors is the entire Hilbert space; it does not mean that every point of the spectrum is an eigenvalue."
- Explicit non-claims (FULL): "We do not assert one probability-one event for all disorder strengths, a bound uniform in energy, or a dynamical-localization theorem." Later: "it does not assert exponential eigenfunction decay or dynamical localization."
  - It also gives no localization-length bound. A secondary source (below) says the same.
- Proof ingredients (FULL, intro only for the mechanism): absorbing ports on tori, a "Dirichlet energy" of scattering amplitudes, rare resonant cells, and a thinning hierarchy of ports. The last step is the Simon-Wolff rank-one mechanism, via an inverse-square spectral integral for a.e. energy.
  - Theorem 10.1 (FULL): for 0<s<1/16, fixed h and E, and N >= N0, finite-torus fractional moments satisfy E|((H_N-E)^{-1})_{xy}|^{s/2} <= A exp(-a dist(x,y)). This is exponential decay of fractional moments of the finite-volume resolvent at fixed E, with constants depending on (h,E,s). It is not stated as a result on eigenfunctions or the eigenfunction correlator.
  - The arXiv paper 2609.24426 (SNIPPET-level reading plus the fetched page, see below) says this theorem "also implies localization of the eigenvectors". The preprint itself disclaims exponential eigenfunction decay. Do not cite either as a proved decay statement without checking.
- Independent assessment: no referee report, erratum, arXiv listing or public discussion found.
  - OpenAI_Mathematical_Physics_Catalogue_2026-10-07.pdf (FULL, entry 6.02), compiled by "ChatGPT Astra (GPT-6 Astra Pro)", gives a Lean-scope note. It says verbs such as "proves" "do not indicate an independent mathematical verification". Its entry reads: "P - Partial or narrower Lean scope. Only bounded self-adjoint construction and the almost-sure spectral set [-4-h,4+h] are documented. Pure-point spectral type is not proved by that selected theorem." So no formal verification of the main claim.
  - arXiv:2609.24426 (random band matrices, fetched page, FULL for the passage): "OpenAI released a preprint [62] claiming to resolve the pure-point spectrum conjecture for the two-dimensional (2D) Anderson model at every positive disorder strength" and "the preprint does not provide a quantitative upper bound on their localization length in the weak-disorder regime." It does not evaluate correctness.
  - arXiv:2611.03286 cites it (SNIPPET only).
  - Searches for blog posts, MathOverflow, or comments by known mathematical physicists: NOT FOUND. I could not read the second half of arXiv 2609.24426 (offset 100000 on).
  - Companion preprint on a.c. spectrum for d>=3: catalogue 6.01 says "weak independent uniform Anderson disorder" (FULL for that line).

## (2) Ivanov-Ostrovsky-Skvortsov, PRB 79, 205108, arXiv:0901.1914 (FULL, whole PDF text)

- Class and correlator: quasi-1D wire, unitary symmetry class, supersymmetric sigma-model. R(w;r1,r2) = nu^-2 <rho_e(r1) rho_{e+w}(r2)> is the LDOS correlator. Delta_xi = natural frequency scale; t = x/xi.
- Eq. (9), verbatim: "L_M = 2 xi ln(Delta_xi/omega)". Eq. (72): "t_M = 2 Re ln(1/4 Omega) = 2 ln(Delta_xi/omega) >> 1". So the Mott scale is linear in the log, NOT log^2. R is 1 beyond L_M, has a minimum of order (omega/Delta_xi)^(1/4) near L_M/2, and an erf crossover of width sqrt(t_M) at t_M, Eq. (79): R = 1/2 + (1/2) erf((t-t_M)/(2 sqrt(t_M))).
- Eqs. (81)-(83) are not a crossover length. They give the tiny correction R-1 beyond the Mott scale:
  - Eq. (82): R = 1 - (2 pi^6/t_M^3) sin(8 pi^3 t/t_M^3 ...) exp(-t/4 + t_M/2 - 4 pi^2 t/t_M^2 ...)
  - Eq. (83), region t_M^2 << t << t_M^4: "R(w,x) = 1 - (2 pi^6/t_M^3) sin(8 pi^3 t/t_M^3) e^{-t/4 + t_M/2 - 4 pi^2 t/t_M^2}".
- Where log^2 does appear (FULL), in the discussion: "In the limit of very large spatial separations, x >> L_M, we identify a number of super-Mott scales. At x ~ xi ln^2(Delta_xi/omega), the asymptotic behavior of R(omega,x) changes its functional dependence, leading to a faster decrease of correlations. Even a larger super-Mott scale, xi ln^3(Delta_xi/omega), gives the period of decaying oscillations in R(omega,x) - 1, according to Eq. (83). The physical origin of these super-Mott scales still remains to be clarified."
  - Context: Eq. (80), t_M << t << t_M^2, is a saddle-point result. For t >> t_M^2 the text says other saddle points "become equally important", so replacing the sum over discrete levels by an integral fails.
  - Your colleague is half right: a scale x ~ xi ln^2(Delta_xi/omega) exists, as a regime change in the exponentially small tail of R-1 (unitary Q1D, LDOS correlator). It is not the Mott crossover where R goes from 0 to 1.
  - The paper says it has no physical explanation for the super-Mott scales.
- Other log^2 mentions: Mott-Berezinsky conductivity Re sigma(w) ~ w^2 ln^2(1/w tau) (intro), and the correction ~ w^2 ln^2 w in Q1D vs w^2 ln w in 1D (discussion). Neither is a length scale.
- Physical explanation given: for the Mott scale, Mott's picture of two nearly degenerate localized states at distance L_M that hybridize (cited to Ref. 22, Gor'kov-Dorokhov-Prigara for 1D). Technically, the Mott scale arises from the saddle point merging with the pole at k=i/2.
  - It also notes sub-Mott steps of width ~ xi sqrt(ln(Delta_xi/omega)) at rational x/L_M.
  - No rare-configuration argument.
- Time-domain statement such as exp(c sqrt(x)): NOT FOUND (text searched for "time", "exp(sqrt"). "t" in the paper is dimensionless length x/xi, not physical time.
- Limiting distribution or scaling function in log(1/omega)/sqrt(x): not present. The only scaling form is the erf in (t-t_M)/sqrt(t_M) (Eq. 79), which says the crossover width is sqrt(t_M) around x = t_M xi. In the variable x/xi at fixed omega this is a Gaussian-error profile, not a distribution of log(1/omega)/sqrt(x).

## (2b) Ivanov-Skvortsov-Ostrovsky-Fominov, PRB 85, 035109, arXiv:1111.0339 (FULL, whole text)

- Abstract: hybridization of localized states with log-normal tails and matrix elements, for 1D and Q1D unitary and orthogonal wires. It computes three asymptotic features: the Mott scale, the low-frequency limit at xi << r << L_M, and the leading omega correction.
- Eq. (3) of that paper: "L_M = 2 ln(1/omega)" (in units xi=1). The only sqrt scale is the erf width sqrt(L_M) (their Eq. 29 and around). No log^2 super-Mott scale found (grep "ln2", "L_M^2": none).
- Brownian bridge, Kuiper, "range" of a random walk: NOT FOUND (searched the full text). The statistics used are log-normal wave-function tails (Gaussian fluctuations of log-amplitude). The paper does not state a range distribution.

## Verdict
(a) Gaussian 2D pure-point claim covered by the preprint: NO. It treats independent uniform site potentials only and claims neither exponential eigenfunction decay nor dynamical localization. It is also unrefereed, and no public assessment was found. Its Lean documentation covers only the spectral-set statement.
(b) "Distance ~ log^2(1/omega)" in the 2009 paper: PARTLY. The Mott/crossover scale is L_M = 2 xi ln(Delta_xi/omega), linear in the log. A scale x ~ xi ln^2(Delta_xi/omega) appears only as an unexplained super-Mott change of tail behavior of R-1 (unitary Q1D LDOS correlator). The paper has no time-domain "log time ~ sqrt(distance)" statement.
(c) Limiting distribution in log(time)/sqrt(distance): NO in either paper. Only the erf profile of width sqrt(t_M) is given. Neither paper mentions a Brownian-bridge range or Kuiper distribution.

Sources: https://github.com/openai/math/tree/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026 ; https://haltasaki.github.io/writings/pdf/OpenAI_Mathematical_Physics_Catalogue_2026-10-07.pdf ; https://arxiv.org/html/2609.24426 ; https://arxiv.org/pdf/2611.03286 ; https://arxiv.org/pdf/0901.1914 ; https://arxiv.org/pdf/1111.0339
