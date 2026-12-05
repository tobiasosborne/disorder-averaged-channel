# LIT_moebius: prior work on the radial Moebius / Weyl-disc structure for Z^d Anderson models

Sweep of 2026-12-05; restored and extended with section 7 the same day (file had been overwritten by another agent's
draft; the draft is kept as LIT_moebius_section7_draft.md). "read" says what was opened. Text that came only through a
search-engine summary is labelled "search summary, unverified". Quotations are from text I extracted myself (pdftotext)
unless stated.

## Verdict

- The radial Moebius structure on Z^d HAS been stated, in two places. (a) Froese-Hasler-Spitzer (FHS), JFA 230 (2006):
  for any graph with spheres S_n around a root, the truncated Green matrix G(n,n) lies in the Siegel half-space
  SH_{d_n}, obeys G(n,n) = Phi_n(G(n+1,n+1)) = -(E^T Z E + D - q + lambda)^{-1} with rectangular E_n (kernel {0}), Phi_n is
  a contraction for a Finsler metric, and the backward composition Phi_0 o ... o Phi_n(Z_{n+1}) -> G(0,0) for ARBITRARY
  Z_{n+1}. This is our f_V and our limit statement. Seen via the 2010 review by the same authors (full text of its
  Section 4), not the JFA paper itself.
  (b) Sadel, JFA 281 (2021) (arXiv:1903.10114): spherical shells S_n = {||x||_1 = n} of Z^d, "boundary resolvent data" along
  the shells, a partial-semigroup (Schur-complement) composition law, Weyl discs W_n^z that are nested (W_{n+1} subset W_n)
  with shrinking radius, and an explicit "generalized Moebius transform acting on Mat^+(r_n)". Full text read.
- Neither does what we do. FHS use the map to prove a.c. spectrum on trees and tree-like graphs (and 1D/strips); they give
  no per-realisation enclosure, no stopping rule, and for general graphs no explicit rate. Sadel's discs are the scalar disc
  of values of <Upsilon_0,(H-z)^{-1}Upsilon_0> (parametrised by the matrix A in Mat^+(r_{n+1}) of exterior boundary data), not
  matrix balls Im G >= b G*G of the boundary matrix at each shell; no contraction rate; his random examples are decaying shell
  potentials on stair graphs/strips/Bethe lattice, not iid on Z^2.
- Use (i), certified enclosure with a stopping rule: no prior work found. Closest: FHS Theorem 3.6 (backward convergence from
  arbitrary data) and Sadel Prop. 6.1/6.2 (nested discs). The enclosure/stopping rule is the step nobody states.
- Use (ii), exact sampling (CFTP) of the landing law: no prior work found. The general backward-iteration/CFTP principle
  (Letac 1986; Diaconis-Freedman 1999; Propp-Wilson 1996) is old; I found no application to random Schroedinger operators,
  random Moebius maps/continued fractions, or Green functions. Diaconis-Freedman's text has no Moebius maps or continued fractions.
- Diagonal layers (section 7): no Anderson/tight-binding work found that uses the (1,1) layering in the Green-operator form on
  l^2(Z); neither Sadel nor FHS covers an infinite fixed layer or non-closed-range hopping; the nearest mathematics is
  Schulz-Baldes arXiv:2211.05029 (non-invertible off-diagonal blocks, possibly infinite-dimensional fibres) whose
  hypotheses, by my reading, fail for T = -J(1+S). Richter-Werner/Richter thesis: motivated by a 2D construction of finitely
  correlated states, but the arXiv text states no diagonal/space-time transfer-operator construction.
- Caveat: absence is from web search plus several full-text reads; MathSciNet/zbMATH and Google Scholar "cited by" were not
  available, and I did not read the FHS 2006 JFA text or the Sadel proofs line by line.

---

## 1. Radial / spherical-shell transfer or boundary-resolvent recursions on Z^d, growing shells

- **Sadel, "Transfer matrices for discrete Hermitian operators and absolutely continuous spectrum", J. Funct. Anal.
  281 (2021) 109151 (volume/number from a citing paper's search summary; arXiv v1 25 Mar 2019, v2 14 Apr 2020).
  https://arxiv.org/abs/1903.10114**
  Read: full text (v2 PDF, 36 pp.): abstract, Sections 1.1-1.3, 2.1, 3 (opening), 6 (Weyl discs), parts of 9.
  Abstract, verbatim: "Here, we assume an increase in the rank for the connections between spherical shells which is a
  typical situation and true on finite dimensional lattices Z^d. The product of transfer matrices are considered as a
  transformation of the relations of 'boundary resolvent data' along the shells."
  Shells: "For a standard Schroedinger operator in Z^d ... this leads to S_n = {x in Z^d : ||x||_1 = n}" (Sec. 1.2), with
  W_n of size s_{n+1} x s_n of maximal rank; shells are finite: "#(S_n) := s_n < infinity". Weyl discs (Thm 2): "W_n^z =
  cl{alpha_{0,n} + beta_{0,n} A (1 - delta_{0,n} A)^{-1} gamma_{0,n} : Im(A) >= 0}", with "W_{n+1}^z subset W_n^z", limit point or limit
  disc. Sec. 6: "(1-delta A)^{-1}...A can be regarded as a generalized Moebius transform acting on Mat^+(r_n) ... maps generalized
  'circles' and 'discs' into such"; proof of nesting by "alpha_{0,n+1} = alpha_{0,n} + beta((alpha_{n+1})^{-1} - delta)^{-1} gamma ... in W_n".
  What it does NOT do: no contraction rate (the radius r_{z,n} is only shown to decrease, Prop. 6.1(iii)); the discs are the 1x1
  root-value discs (r_0 = 1), Remark 3(ii) says higher-dimensional discs would need r_0 > 1; Z^d appears only in the introduction
  and as motivation ("A big open problem is the so called extended states conjecture ... d >= 3"); random results (Thms 5-7, Sec. 9)
  are for decaying shell-matrix potentials on stair graphs, Bethe lattice, strip. Hypotheses (A1) r_n non-decreasing, (A2) beta^lambda_n
  full rank a.e. Intro: "Whether this method can be used to solve the extended states conjecture remains to be seen as hard estimates
  on resolvents have to be done".
  Relation: the closest structural statement for Z^d shells (boundary data, Schur-complement composition, nested discs, rectangular
  blocks, Weyl disc language). Different purpose (a.c. spectrum via minimal norm growth) and different disc.

- **Sadel, "Anderson transition at 2 dimensional growth rate on antitrees and spectral theory for operators with one
  propagating channel", Ann. Henri Poincare (published; DOI 10.1007/s00023-015-0456-3; arXiv:1501.04287, v1 18 Jan 2015,
  v2 15 Jun 2015). Volume/year of the issue not verified (online 2015).**
  Read: arXiv abstract page only (search summary for the rest). Abstract: "the Anderson model has a transition from
  localization to delocalization at exactly 2 dimensional growth rate on antitrees"; kinetic part "has a one-dimensional
  structure allowing a description through transfer matrices" ("one propagating channel").
  Relation: rank-one connections between shells (antitrees, shell size s_n growing, edges between ALL vertices of adjacent
  shells), 2x2 transfer matrices. Not Z^2; no matrix Weyl balls.

- **Sadel, "Spectral theory of one-channel operators and application to absolutely continuous spectrum for Anderson type
  models", J. Funct. Anal. 274 (2018) 2205-2244, DOI 10.1016/j.jfa.2018.01.017; arXiv:1703.08055 (v1 23 Mar 2017, v3 2 Feb 2018).**
  Read: arXiv abstract page; search snippets. "In essence, there is only one channel through which waves can travel across
  the shells to infinity." Partial antitrees. Relation: rank-one shell connections; extended by the 2021 paper to higher rank.

- **Froese, Hasler, Spitzer, "Transfer matrices, hyperbolic geometry and absolutely continuous spectrum for some discrete
  Schroedinger operators on graphs", J. Funct. Anal. 230 (2006) 184-221 (reference as printed in their 2011 review;
  mp_arc 04-244).** See Section 3 below (this is the main hit for the Moebius action).

- **Gonzalez, Sadel, "Absolutely continuous spectrum for Schroedinger operators with random decaying matrix potentials on the
  strip", arXiv:2202.02936 (2022).** Read: abstract page only. Cites the 2021 paper; strip (fixed width), not Z^d.
  **Froese-Hasler-Spitzer, "On the AC spectrum of one-dimensional random Schroedinger operators with matrix-valued
  potentials", arXiv:0912.0294 (2009), DOI 10.1007/s11040-010-9076-9.** Abstract page only; strips.

- Later citers on antitrees/Z^d by Breuer, Keller, Stollmann, Kuettler: not found. The search returned only Sadel's own
  papers and reference lists mentioning Breuer ("localization for the Anderson model on trees with finite dimensions") and
  Keller-Lenz-Warzel (trees of finite cone type), neither opened. Search summaries also mentioned a 2026 preprint
  (arXiv:2610.11611 "Extended States on the Bethe Lattice Revisited") and a secondhand claim of a preprint on pure a.c.
  spectrum on Z^d, d >= 3: both unverified, not opened.

## 2. Matrix Weyl theory

- **Schulz-Baldes, "Geometry of Weyl theory for Jacobi matrices with matrix entries", J. Anal. Math. 110 (2010) 129-165;
  arXiv:0804.3746 (23 Apr 2008). https://arxiv.org/abs/0804.3746**
  Read: full text (v1 PDF): abstract, introduction, Sec. 2, Theorem 1 statement, reference list.
  Abstract: "A Jacobi matrix with matrix entries is a self-adjoint block tridiagonal matrix with invertible blocks on the
  off-diagonals." Intro: "The Weyl disc and its surface always shrink and are nested as the volume grows (Theorem 1)." Sec. 2:
  "(T_n) invertible and self-adjoint L x L matrices" with FIXED size L. Mentions "matrix Moebius transformation" in an
  appendix (proofs in his "Rotation numbers for Jacobi matrices with matrix entries", MPEJ 13 (2007)).
  Answers: fixed block size L; invertible (hence square) off-diagonal blocks required. Item (i) of Thm 1 attributed to Fukushima,
  related items to Orlov. Not applicable as stated to rectangular 4r x 4(r+1) blocks.
- Earlier matrix-disc literature, as listed in that paper's bibliography (titles copied from it, not opened): Fukushima, J. Math.
  Phys. 17, 1064-1072 (1976) "A spectral representation on ordinary linear difference equation with operator-valued
  coefficients"; Orlov, "Nested matrix discs analytically depending on a parameter, and theorems on the invariance of ranks of
  radii of limiting discs", Math. USSR Izv. 10, 565-613 (1976); Hinton-Shaw, SIAM J. Math. Anal. 12, 272-286 (1984);
  Hinton-Schneider, Math. Nachr. 163 (1993), 185 (1997); Gesztesy-Tsekanovskii, "On matrix-valued Herglotz functions", Math. Nachr.
  218, 61-138 (2000); Berezanskii's monograph (AMS 1968); Krein 1949. Clark-Gesztesy, as cited by Schulz-Baldes: "On
  Weyl-Titchmarsh theory for singular finite difference Hamiltonian systems", J. Comput. Appl. Math. 171, 151-184 (2004). All
  fixed-dimension coefficients as far as the citing text shows; I found no treatment of varying-dimension (rectangular)
  off-diagonal blocks other than Sadel 2021 (Section 1).
- Clark-Gesztesy, "Weyl-Titchmarsh M-function asymptotics for matrix-valued Schroedinger operators", Proc. London Math. Soc. 82
  (2001) 701-724, arXiv:math/9905070: exists (search summary); continuous matrix-valued Schroedinger operators, high-energy
  asymptotics. A different paper from the JCAM one; not about discs for discrete operators. Not opened.

## 3. Hyperbolic geometry / contraction of the Moebius map

- **Froese, Hasler, Spitzer, "A geometric approach to absolutely continuous spectrum for discrete Schroedinger operators", in
  Lenz-Sobieczky-Woess (eds.), Random Walks, Boundaries and Spectra, Progress in Probability 64, Birkhaeuser/Springer 2011;
  arXiv:1004.4843. https://arxiv.org/abs/1004.4843**
  Read: full text, Sections 3 and 4 (and 5 start).
  Sec. 4 "General graphs": "Let ... S_n := {v in V : dist(v,0) = n}", "E_n : l^2(S_n) -> l^2(S_{n+1})", G_lambda^{(t)}(n,n) in SH_{d_n},
  "SH^d := {Z = X + iY : X, Y in Mat(d,R), X = X^T, Y > 0} is the so-called Siegel half-space"; "Phi_n(Z,q_n,lambda) :=
  -(E_n^T Z E_n + D_n - q_n + lambda)^{-1}", "G(n,n) = Phi_n(G(n+1,n+1), q_n, lambda)", "The proof is simply based upon Schur's (or
  Feshbach's) formula"; Finsler metric F_Z(W) = ||Y^{-1/2} W Y^{-1/2}||; "for a fixed potential q and fixed lambda in H, the transformation
  Phi_n is a contraction from (SH_{d_{n+1}}, d) into (SH_{d_n}, d)"; Theorem 4.1 ([JFA 2006, Thm 3.6]): "Let us assume that the matrices E_i
  ... all have kernel {0}. Let Im(lambda) > 0 and let Z_i in SH_{d_i} be an arbitrary sequence. Then for a bounded potential q we have
  lim Phi_0 o ... o Phi_n(Z_{n+1}, q_n, lambda) = phi_0 = G_lambda(0,0)."
  Graph hypotheses (their Sec. 2): edge relation symmetric and sup_v |{w : (v,w) in E}| < infinity (bounded degree), so spheres are
  finite. Rates: scalar case (Prop. 3.1): "Phi_n(H) subset {z in H : |z| < 1/Im(lambda)}" and for |z_1|,|z_2| < C, "delta := C/(C +
  Im(lambda))", so d(Phi(z_1),Phi(z_2)) <= delta d(z_1,z_2). With C = 1/Im lambda (their normalisation: unit hopping, Phi =
  -1/(z+lambda-q)) this gives delta = 1/(1+(Im lambda)^2) uniform in q (my arithmetic from their statement, not theirs). For general
  graphs the review gives only "contraction" (non-strict) plus a pointer to [JFA 2006, Prop. 3.3, Lemma 3.5, Lemma 4.5]; no explicit
  matrix rate, no stopping rule, no enclosure, no sampling. Use of the map: a.c. spectrum on trees/decorated trees ("Siegel
  half-space" with diagonal matrices on trees). Z^d: mentioned as motivation; Bourgain's Z^2 decaying-potential a.c. result
  quoted in Remark 3.6(iii).
  Relation: this is the same map and the same backward-limit theorem on the diamond shells (their S_n with dist = graph distance
  equals our S_r on Z^2). Priority for the Moebius/Siegel/contraction statement belongs to FHS (JFA 2006).
  Not read: the JFA 2006 text itself (mp_arc 04-244 PDF returned a MIME wrapper with keywords only: "Schrodinger operators on graphs,
  absolutely continuous spectrum, transfer matrices, hyperbolic geometry"). Check their conditions to confirm Z^2 with L1 spheres is in
  scope; the review's E_n with 0/1 entries and "kernel {0}" suggests yes.
- **Froese, Hasler, Spitzer, "Absolutely continuous spectrum for the Anderson model on a tree: a geometric proof of Klein's theorem",
  Commun. Math. Phys. 269 (2007) 239-257; arXiv:math-ph/0511050.** Read: abstract page only ("We give a new proof of a version of
  Klein's theorem"). Trees; same Moebius/hyperbolic technique.
- Aizenman-Warzel, "Random Operators: Disorder Effects on Quantum Spectra and Dynamics", AMS GSM 168 (2015): not opened; cited by
  Rojas-Molina for the Simon-Wolff statement (Thm 5.7). Keller-Lenz-Warzel (trees of finite cone type): not opened.
- **Combes-Thomas, standard statement. Kirsch, "An invitation to random Schroedinger operators", arXiv:0709.3707 (2007), Theorem
  11.2** (read, extracted text): "If H = H_0 + V is a discrete Schroedinger operator on l^2(Z^d) and dist(E, sigma(H)) = delta <= 1, then
  for any n, m in Z^d: |(H - E)^{-1}(n,m)| <= (2/delta) e^{-(delta/(12 d)) ||n-m||_1}." Remark 11.3: the condition delta <= 1 "is rather
  unnatural" and the constant in the exponent depends on the range allowed. Original: Combes-Thomas, Commun. Math. Phys. 34 (1973)
  251-270 (cited as [28] by Kirsch; I did not open it). Stated for real E there; for z = E + ib use dist(z, sigma(H)) >= b (my reading;
  check before quoting). Note it is uniform over all potentials V, like our rate.
  Relation (my inference, not from a source): CT bounds decay of single resolvent entries with distance; the contraction rate bounds
  how fast the infinite-volume boundary matrix forgets exterior data per shell. Both come from the same mechanism (a distance-weighted
  conjugation / the Im z gap), and CT-type bounds imply "forgetting at distance" for entries, but I found no source stating the two are
  equivalent, and no source stating a per-shell rate (1 + b/(8J))^{-2}.

## 4. Physics: recursive Green function methods

- MacKinnon-Kramer, Phys. Rev. Lett. 47, 1546 (1981) (title from memory: "One-parameter scaling of localization length and
  conductance in disordered systems"; search confirmed journal/volume/page only) and Z. Phys. B 53, 1-13 (1983), "The scaling theory of
  electrons in disordered solids: additional numerical results" (title and DOI 10.1007/BF01578242 confirmed). Their method is the strip
  TRANSFER-MATRIX method (a search summary says the 1983 paper is cited for "the traditional transfer matrix method"). The recursive
  Green function version is, I believe, MacKinnon, Z. Phys. B 59, 385 (1985) (from memory, not verified). Correct your sentence if it
  attributes the recursive Green function to the 1981/1983 papers.
- Lee-Fisher: I could not confirm. From memory: P. A. Lee and D. S. Fisher, "Anderson localization in two dimensions", Phys. Rev. Lett.
  47, 882 (1981), and D. S. Fisher and P. A. Lee, Phys. Rev. B 23, 6851 (1981), the Kubo/Landauer-type Green-function formula for strips.
  UNVERIFIED (one search failed to find the PRL).
- Thouless-Kirkpatrick, J. Phys. C 14, 235 (1981), "Conductivity of the disordered linear chain": confirmed (abstract: "fast algorithm for
  evaluating the Kubo formula for the conductivity of a linear chain"). 1D chain.
- Lopez Sancho-Lopez Sancho-Rubio, "Quick iterative scheme for the calculation of transfer matrices: application to Mo(100)", J. Phys. F 14
  (1984) 1205 (title confirmed; the second paper, J. Phys. F 15 (1985) 851, "Highly convergent schemes for the calculation of bulk and
  surface Green functions", not searched): decimation/doubling for semi-infinite PERIODIC stacks. Not random, not radial.
- Radial / annular versions: Thorgilsson-Viktorsson-Erlingsson, "Recursive Green's function method for multi-terminal nanostructures", J.
  Comput. Phys. 261 (2014) 256, arXiv:1305.7363. Read: abstract page. A "circular slicing scheme" for multi-terminal ballistic devices;
  the page does not say it treats disorder. Nearest physics hit for shell-by-shell recursion in 2D, but for a different goal (conductance),
  and not a Moebius/ball enclosure. No Weyl-disc or interval-arithmetic certification of a single realisation found (searched; see the
  "Not found" list).

## 5. Perfect simulation, CFTP, iterated random functions

- **Letac, "A contraction principle for certain Markov chains and its applications", in Random Matrices and Their Applications, Contemp.
  Math. 50, AMS (1986) 263-273.** Reference confirmed from a citing paper's search summary and from Diaconis-Freedman's reference list;
  paper itself not opened. The principle: if backward iterations converge a.s., forward iterations converge in law.
- **Diaconis, Freedman, "Iterated random functions", SIAM Review 41 (1999) 45-76.** Read: the May 1998 preprint
  (https://www.stat.berkeley.edu/~aldous/205B/511.pdf), text extracted. Defines "backward iteration Y_{n+1} = (f_{theta_1} o ... o
  f_{theta_{n+1}})(x_0)"; Sec. 3 "The Propp-Wilson algorithm. This remarkable algorithm does exact Monte Carlo sampling from distributions
  on huge finite state spaces"; Furstenberg (1963) backward iteration for random matrices on projective space is cited. Random Moebius
  maps and continued fractions are NOT discussed (grep for Moebius / continued fraction: no hits; Cauchy distribution examples only).
  Relation: it gives the contraction-on-average + backward-iteration theory under which our infinite-volume law exists, with an exact-
  sampling reading (Propp-Wilson) for FINITE state spaces; our state space is a matrix ball, and our coalescence is by deterministic ball
  shrinkage, not by finite-state coupling.
- Propp-Wilson, "Exact sampling with coupled Markov chains and applications to statistical mechanics", Random Struct. Algorithms 9 (1996)
  223-252 (reference as in Diaconis-Freedman list; not opened).
- Searches for CFTP / perfect sampling of: random continued fractions, Dyson-Schmidt invariant measures, half-line m-functions, Lyapunov
  exponents, infinite-volume Green functions: no hits. Neighbours found in search summaries only (unverified, unopened): Blanchet-Sigman,
  "On exact sampling of stochastic perpetuities", J. Appl. Probab. (dominated CFTP for affine recursions); Ferrari-Garcia and
  Comets-Fernandez-Ferrari on perfect simulation of infinite-volume / long-memory processes; Wilson's read-once CFTP, Kendall's dominated
  CFTP, Fill's algorithm (names from a Warwick talk listing). Lazy/retrospective revealing for random walk in random environment: nothing
  found; nearest is CFTP for directed polymers (Andrieu-Doucet-Rubenthaler slides, not opened).

## 6. Localisation as boundary behaviour

- **Simon-Wolff, "Singular continuous spectrum under rank one perturbations and localization for random Hamiltonians", Commun. Pure Appl.
  Math. 39 (1986) 75-90.** Bibliographic data confirmed (search summary); original not opened. The criterion as stated in Rojas-Molina,
  "Random Schroedinger operators on discrete structures", arXiv:1710.02293, Theorem 4.11 (read, extracted; he cites Aizenman-Warzel, Random
  Operators, Thm 5.7): for absolutely continuous single-site distribution, "i. If for Lebesgue-a.e. E in I and P-a.e. omega, lim_{eps->0}
  sum_y |<delta_y, (H_omega - (E + i eps))^{-1} delta_x>|^2 < infinity, then ... the spectral measure ... associated to delta_x is pure point in
  I. ii. If ... = infinity, then ... is continuous in I."
  CORRECTION to your sentence: the criterion concerns the l^2-norm of the Green function column, sum_y |G(x,y;E+i0)|^2 = lim Im
  G(x,x;E+i eps)/eps (Ward identity, my remark), not the vanishing of Im G(x,x;E+i0). "Im G(o,o;E+i0) = 0 for a.e. E" only says there is no a.c.
  component (Im G(E+i0)/pi is the a.c. density); it holds for singular continuous spectrum too. Localisation is "Im G -> 0 at rate O(b)"
  (finite limit of Im G/b), not "boundary matrix becomes real" alone.
- **Aizenman-Molchanov, "Localization at large disorder and at extreme energies: an elementary derivation", Commun. Math. Phys. 157
  (1993) 245-278.** Cited in Rojas-Molina (as [AM]) and in Sadel's introduction; title from memory, not opened. Fractional-moment bound on
  |G(x,y;z)|^s up to Im z -> 0; combined with Simon-Wolff gives pure point.
- **Jaksic-Last, "Spectral structure of Anderson type Hamiltonians", Invent. Math. 141 (2000) 561-577; arXiv math-ph/9911009 (mp_arc 99-204).**
  Read: abstract (search summary): for H_omega = H_0 + sum lambda_omega(n) <delta_n,.>delta_n with a.c. single-site distributions, "for any pair
  of vectors whose cyclic subspaces are not completely orthogonal, the restrictions ... are unitarily equivalent with probability one"; pure
  a.c. spectrum results. Relation: not the localisation criterion; gives spectral-type uniformity across vectors.

## 7. Diagonal layers D_r = {x1 + x2 = r}, T = -J(1+S) the same at every step, G_r on l^2(Z)

Setting (the owner's): every bond joins D_r to D_{r+1}; T = -J(1+S), S the shift along the diagonal; the symbol 1 + e^{iq} vanishes only
at q = pi, so T is injective on l^2(Z) but its range is dense and not closed, and T is not boundedly invertible; G_r = (sigma V_r - z -
J^2 (1+S) G_{r+1} (1+S)^*)^{-1} on l^2(Z). The earlier draft of this section (LIT_moebius_section7_draft.md, written from one search and
snippets) is kept beside this file; what I kept from it: Richter-Werner abstract (now checked against the full text), the Baxter
pointer, the observation that standard RGF codes use rows with identity inter-layer coupling (snippet-level only, not re-verified), and the
"HSS rank grows with N in 2D" remark (now checked in Xia's abstract and in the Gatto-Hesthaven text).

### (a) Transfer matrices / recursive Green functions along (1,1); non-invertible off-diagonal blocks

Physics.
- No paper found that treats the square-lattice Anderson model by transfer matrices or recursive Green functions on diagonal layers. The
  search returned only axis-aligned strips (e.g. arXiv cond-mat/0205572, cond-mat/0404530; snippet-level, not opened), a note that the
  wave function behaves differently along the diagonal for weak disorder (a student paper, unopened), and, for a different model, a
  diagonal-to-diagonal transfer matrix for the hard-square lattice gas (arXiv cond-mat/9703176, "Transfer-Matrix Study of Hard-Core
  Singularity for Hard-Square Lattice Gas", snippet only, unopened).
- Chalker-Coddington network model. Original: J. T. Chalker, P. D. Coddington, "Percolation, quantum tunnelling and the integer Hall effect",
  J. Phys. C 21, 2665 (1988): NOT opened (no arXiv version found; secondary sources only). Opened: Kramer-Ohtsuki-Kettemann, "Random network
  models and quantum phase transitions in two dimensions", Phys. Rep. 417 (2005) 211-342, arXiv:cond-mat/0409625 (full text extracted;
  searched for "transfer matrix"): the transfer matrix is built per slice of the network, "TL^M = T^(M) T^(M-1) ... T^(2) T^(1)" acting on the
  "psi_{M,1}, ..., psi_{M,2L}" link amplitudes of a strip of width 2L (eqs. (101), (102)), with unitary node matrices, and the model is
  called "the analogue at high magnetic field of a two dimensional Anderson model ... the hopping amplitudes [replaced] by the unitary
  transfer matrices". I did not find, in the sections extracted, a sentence saying that the slices are diagonals of an underlying square
  site lattice. Hansen-Kertesz, "Tunneling and universality in the integer quantum Hall effect", arXiv:cond-mat/9706066 (read, 8 pp.):
  "This pattern consists of two lattices oriented 45 deg with respect to the original one defined by the tiles" (the network links run
  diagonally). Conclusion: in the CC model the layer-to-layer map is a product of unitary (hence invertible) matrices on a finite
  width 2L; it is NOT a Green-operator recursion with a non-invertible coupling on l^2(Z), and I cannot say from the text that its layers
  are diagonals of a Hamiltonian site lattice. Treat the claim "CC transfer matrix acts on diagonal layers" as unconfirmed.
- Chiral/bipartite/zigzag: a snippet (graphene RGF review, arXiv:1304.3934, unopened) says the simple lead eigenmode expressions for
  square-lattice leads do not carry over directly to zigzag/armchair leads. Not verified. For the square lattice, bipartiteness of D_r vs
  D_{r+1} is what makes the layering exact; I found no text exploiting it for Anderson transfer matrices.
- The row layering: standard strip transfer-matrix/RGF treatments (MacKinnon-Kramer 1981/83 and RGF codes) use rows, where the inter-row
  coupling is -J times the identity, hence invertible, and the transfer matrix is symplectic of size 2 x width. That your recollection is
  right in substance rests on this, but I did not find a sentence in a source that says "rows are the standard choice because the
  off-diagonal block is the identity"; it follows from the formulas (e.g. Schulz-Baldes 2211.05029, Sec. 2: the standard transfer matrix
  "can then only be defined if the off-diagonal block entries are invertible").

Mathematics, non-invertible off-diagonal blocks.
- **Schulz-Baldes, "Reduced transfer operators for singular difference equations", arXiv:2211.05029 (9 Nov 2022).
  https://arxiv.org/abs/2211.05029** Read: full text (8 pp. extracted). Abstract: "For tridiagonal block Jacobi operators, the standard
  transfer operator techniques only work if the off-diagonal entries are invertible. Under suitable assumptions on the range and kernel of
  these off-diagonal operators which assure a homogeneous minimal coupling between the blocks, it is shown how to construct reduced
  transfer operators that have the usual Krein space unitarity property and also a crucial monotonicity in the energy variable."
  Intro: "numerous models" have non-invertible off-diagonal entries; "infinite dimensional fiber spaces H_n appear naturally in the study of
  higher dimensional systems [2, 8, 9, 13]" (Avila-Schulz-Baldes-Villegas-Blas, Math. Phys. Anal. Geom. 16 (2013); Dwivedi-Chua, PRB 93
  (2016) 134304; Grossmann-Schulz-Baldes-Villegas-Blas, IMRN 2019 (arXiv:1706.07498); Mizoguchi-Koma). Hypotheses (Sec. 3): "Hypothesis 1:
  Ran(T_n^*) is orthogonal to Ran(T_{n+1}) in H_n"; "Hypothesis 2: ... Ran(T_n) and Ran(T_n^*) are closed and all isomorphic to a
  reference Hilbert space"; Hypothesis 3 on discrete spectrum of V_n. Statement of the aim: oscillation theory, not Weyl discs, not random
  operators, no Green-matrix recursion.
  My reading against T = -J(1+S) on l^2(Z) (own analysis, not in the paper): T is the same at every step, injective with dense, non-closed
  range, so Hypothesis 2 fails (range not closed), and Hypothesis 1 fails (Ran(T^*) and Ran(T) are both dense, hence not orthogonal). So
  the reduced transfer operators of this paper do not apply to the diagonal layering as it stands.
- **Dwivedi, Chua, "Of bulk and boundaries: generalized transfer matrices for tight-binding models", Phys. Rev. B 93, 134304 (2016),
  arXiv:1510.04279.** Read: abstract (search summary): earlier constructions were "limited to very specific models and/or invertible hopping
  matrices"; for quasi-1D systems "including the cases when the hopping matrices are singular. The size of the transfer matrices turns out to
  be twice the rank of the hopping matrix." Finite rank; periodic/clean topological-insulator setting. Not opened beyond the abstract.
- Moszynski-Swiderski, block Jacobi operators review, arXiv:2504.16478 / Opuscula Math. 45(3) (2025) (search summary, unopened): "with a
  period of at least two, the off-diagonal blocks become singular, which makes transfer-matrix methods unusable".
- Schulz-Baldes 2008 (arXiv:0804.3746) requires invertible blocks (Section 2 above). Sadel arXiv:1903.10114: shells are finite
  ("#(S_n) = s_n < infinity"), rank condition (A1) r_n non-decreasing; the framework does handle rank-deficient W_n (it works with affine spaces
  of right inverses B^z_n) but only for finite shells, so a half-plane with an infinite fixed layer l^2(Z) is outside it (my reading of the
  hypotheses; he states the method works "in principle on any such [locally finite] graph"). Froese-Hasler-Spitzer: graphs with bounded
  degree (spheres finite) and "E_i have kernel {0}"; the strip paper (arXiv:0912.0294) has fixed finite width. Neither covers a half-plane
  with an infinite fixed layer. No source found treating Weyl discs / Moebius contraction for block Jacobi operators with non-closed
  range off-diagonal blocks on an infinite-dimensional fibre.
- Closest infinite-fibre treatment: Grossmann-Schulz-Baldes-Villegas-Blas, "Oscillation theory for the density of states of high dimensional
  random operators", IMRN 2019 (2019) 4579-4602, arXiv:1706.07498: Jacobi operators whose block entries are covariant operators on an
  infinite-dimensional Hilbert space (rows of Z^d-type models with a trace per unit volume); abstract only (search summary), unopened;
  covers the row layering, not the diagonal one as far as the summary says.

### (b) Richter-Werner; Richter thesis; Schumacher-Werner; Fannes-Nachtergaele-Werner

- **S. Richter, R. F. Werner, "Ergodicity of quantum cellular automata", J. Stat. Phys. 82 (1996) 963-998 (volume and pages confirmed from
  the reference list of Schumacher-Werner, ref. [14]); arXiv:cond-mat/9504001 (3 Apr 1995), preprint KUL-TF-95/10. Read: full text (arXiv
  v1 PDF, 1748 lines extracted): abstract, introduction, Definition 1 (QCA), reference list; searched for "two-dimensional", "diagonal",
  "transfer", "space-time", "[Ric]".**
  Abstract: "We define a class of dynamical maps on the quasi-local algebra of a quantum spin system, which are quantum analogues of
  probabilistic cellular automata. We develop criteria for such a system to be ergodic, i.e., to possess a unique invariant state. ...
  The main technical tool is a quantum version of oscillation norms."
  The only passage about two dimensions (Introduction): "Our definition of quantum cellular automata (QCA) is an abstraction of a structure
  that arose in the project of generalizing the construction of 'finitely correlated states' on quantum spin chains [FNW1,FNW2] to
  two-dimensional systems [Ric]. In this context the ergodicity of the QCA is equivalent to the state on the two-dimensional system to be
  uniquely determined by local data, independently of boundary conditions." And before Definition 1: "...the cellular automata which came up
  naturally in our construction of states on two-dimensional spin systems."
  Answer: the paper says the QCA arose from a construction of states on two-dimensional spin systems (generalising FNW finitely correlated
  states) and that ergodicity of the QCA corresponds to uniqueness of the 2D state; it does not describe that construction, does not use the
  words diagonal (the hits for "diagonal" are "nth order diagonal" of a tensor map and diagonalizable P) or space-time layers, and gives no
  transfer operator along (1,1). So it supports "a 2D state built from a 1D-in-time (cellular-automaton) transfer structure" only as a
  one-sentence motivation; the actual construction is in the thesis.
- **S. Richter, "Construction of states on two-dimensional lattices and quantum cellular automata", PhD thesis, Universitaet Osnabrueck,
  1994** (as cited in the reference list of the paper above, [Ric]). The thesis itself was not found online (title and year only); its
  contents are unknown to me. Suggested: Osnabrueck university library catalogue; Werner's group.
- **B. Schumacher, R. F. Werner, "Reversible quantum cellular automata", arXiv:quant-ph/0405174 (28 May 2004).** Read: full text (extracted):
  abstract, Sec. on Richter-Werner, space-time passage. "As mentioned earlier, the observable-based approach underlying our definition was
  first used in [14] by one of us, but with a focus on the irreversible case" ([14] = Richter-Werner). Space-time view: "consider the extended
  lattice Z^{s+1} of space-time points (x, t) ... a sequence of lattice points (x_0,t_0), (x_1,t_0+1), ... is (forward) timelike". No
  construction of 2D lattice states from a transfer operator, no mention of Richter's thesis or finitely correlated states (grep for
  "finitely correlated", "FNW", "PEPS", "two-dimensional lattice state": none; the hit for "2-dimensional lattice systems" concerns
  non-commutative cells and the Hofstadter butterfly, ref. [37]). Relation: space-time lattice Z^{s+1} with light-cone structure is the
  general-QCA analogue of diagonal layers; no Green-function content.
- **M. Fannes, B. Nachtergaele, R. F. Werner, "Finitely correlated states on quantum spin chains", Commun. Math. Phys. 144 (1992) 443-490.**
  Not opened (search summary only: the idea is that correlations across any bond can be modelled on a finite-dimensional vector space; the
  search found no two-dimensional extension by these authors; a 2004 PEPS reference by Verstraete-Cirac was suggested by the search tool from
  its own knowledge, not from a source). Also cited in Richter-Werner: FNW2 = "Finitely correlated pure states", J. Funct. Anal. 120 (1994)
  511-534. Relation: the 1D transfer-operator (completely positive map) structure that Richter's thesis generalises; I could not verify what
  the 1992 paper says about 2D.

### (c) Pointers for Baxter

- R. J. Baxter, "Exactly Solved Models in Statistical Mechanics" (Academic Press, 1982): diagonal-to-diagonal transfer matrices for the
  square lattice (vertex/Ising models) and the corner transfer matrix method (I recall the CTM chapter as Ch. 13; chapter numbers and
  sections not checked; book not opened). The hard-square diagonal-to-diagonal transfer-matrix paper above (cond-mat/9703176) is a modern use.

### (d) HSS / H-matrix compression of boundary Green functions and Schur complements for 2D lattice problems

- **Gatto, Hesthaven, "A preconditioner based on low-rank approximation of Schur complements", arXiv:1508.07798 (31 Aug 2015).** Read: text
  extracted (1658 lines): abstract, Introduction, Sections 3-4. Intro: "the dense Schur complement matrices that arise in the nested
  dissection method are rank-structured ... In the case of well-behaved elliptic problems, this property is a consequence of the rapid decay
  of the underlying Green function. To the contrary, in the case of wave-propagation problems, the same argument does not apply, and the
  reasons behind the rank-structure of the Schur complements remain poorly understood." Section 4 (numerics for 2D finite-element
  discretisations): for the Laplace operator "When h-refinements are performed, k [the HSS rank] is independent of the problem size while, in
  the case of p-enrichments, k grows roughly as the square root of the size n of the Schur complement. In the case of the Helmholtz operator,
  we postulate that k grows as log n in the case of h-refinements, and as n^{1/2} in the case of p-enrichments." Theory: rank deficiency of
  off-diagonal blocks of S^{-1} follows because the inverse Schur complement is the restriction of the discrete solution operator; for
  Helmholtz "the underlying Green's function no longer exhibits long-range low-rank interactions"; low rank is conjectured numerically.
  Relation: for elliptic (gapped, decaying-Green-function) 2D problems the Schur complement on a separator has bounded numerical HSS rank,
  consistent with exponential decay; for Helmholtz/oscillatory (our |Im z| -> 0 regime) rank is not understood and grows (log n or n^{1/2}).
  Not a lattice Anderson study; no disorder.
- **Xia, "Multi-layer hierarchical structures", CSIAM Trans. Appl. Math. (arXiv/NSF PAR 10293748 version).** Read: text extracted (1660
  lines): abstract and Section 2 (rank estimates). Abstract: "for discretized problems, such forms [HSS] are restricted to 1D cases. ...
  we propose a framework to break such a 1D barrier ... Numerical tests for some discretized operators show that the appropriate inner-layer
  numerical ranks are significantly smaller than the off-diagonal numerical ranks used in standard HSS approximations." Introduction: standard
  HSS has "maximum off-diagonal rank (called HSS rank) growing quickly with the matrix size N" in 2D, while the multi-layer MHS rank "stays
  about the same or only grows very slowly". Rank estimate for kernel matrices (Sec. 2): epsilon-rank O(log n) + O(|log eps|) for
  "logarithmically-separated sets" (eq. 2.4). Relation: confirms that, for 2D discretisations of kernels with dense interactions, plain HSS
  ranks of separator Schur complements/Green functions grow with size; low-rank structure is only logarithmic with extra layering.
- Neighbours seen as snippets only, unopened: Hetmaniuk-Zhao-Anantram (nested dissection for charge density in nanodevices vs the recursive
  method; arXiv:1305.1070, unconfirmed identification); hierarchical Schur complement for NEGF in 3D (arXiv:1702.05167, unconfirmed;
  snippet says RGF costs O(N^7) in 3D). No paper found that reports off-diagonal ranks specifically for the boundary Green function of a
  DISORDERED 2D lattice Hamiltonian, nor for a half-plane l^2(Z) layer.
- Relevance to the owner's setting (my inference): the 2D HSS ranks above are for the Schur complement on a separator of a finite domain;
  ours is the exterior boundary operator G_r on an infinite layer, whose off-diagonal decay in the layer coordinate is controlled by a
  Combes-Thomas-type bound at fixed Im z = b > 0 and so is expected to be numerically low-rank only at the scale b^{-1}; I found no source
  stating this.

## Corrections to the owner model's recollections

- Sadel, "Transfer matrices for discrete Hermitian operators and absolutely continuous spectrum", J. Funct. Anal., about 2021, arXiv about
  2019-2020: CONFIRMED (JFA 281 (2021) 109151; arXiv:1903.10114, 2019, revised 2020). Abstract wording: CONFIRMED almost verbatim; the exact
  phrases are "an increase in the rank for the connections between spherical shells which is a typical situation and true on finite
  dimensional lattices Z^d" and "transformation of the relations of 'boundary resolvent data' along the shells". The words "boundary resolvent
  data along the shells" are a mild paraphrase. It does have Weyl discs (Sec. 6), nested, with a "generalized Moebius transform"; it does NOT
  have a contraction rate, matrix balls of the boundary matrix, or iid disorder on Z^d.
- Sadel, "Anderson transition at two-dimensional growth rate on antitrees ...", Ann. Henri Poincare 2016: CORRECTED to: title is "Anderson
  transition at 2 dimensional growth rate on antitrees and spectral theory for operators with one propagating channel"; DOI
  10.1007/s00023-015-0456-3 (online 2015; issue year 2016 plausible but unverified); arXiv:1501.04287.
- Sadel, "Spectral theory of one-channel operators and application to absolutely continuous spectrum for Anderson type models", J. Funct. Anal.
  2018: CONFIRMED (JFA 274 (2018) 2205-2244; arXiv:1703.08055).
- Schulz-Baldes, "Geometry of Weyl theory for Jacobi matrices with matrix entries", arXiv:0804.3746, J. Anal. Math.: CONFIRMED (J. Anal. Math.
  110 (2010) 129-165). Fixed block size L, invertible off-diagonal blocks (square): so not directly applicable to rectangular blocks.
- Clark-Gesztesy "Weyl-Titchmarsh M-function asymptotics for matrix-valued Schroedinger operators": EXISTS (Proc. London Math. Soc. 82 (2001))
  but is a continuous-case high-energy asymptotics paper; the discrete matrix Weyl-disc reference Schulz-Baldes cites is a different
  Clark-Gesztesy paper (JCAM 171 (2004), "On Weyl-Titchmarsh theory for singular finite difference Hamiltonian systems"). Fritz/Orlov: CORRECTED
  to Fukushima (1976) and Orlov (1976); "Fritz" is probably Fritz Gesztesy.
- Froese-Hasler-Spitzer JFA 2006 title: CONFIRMED (J. Funct. Anal. 230 (2006) 184-221); "CMP 2007" (Klein's theorem) CONFIRMED (Commun. Math.
  Phys. 269 (2007) 239-257); "2011 geometric approach": CONFIRMED as a review chapter (Progress in Probability 64, 2011; arXiv:1004.4843), not a
  research paper; "a paper of theirs on Z^2 or strips": strips yes (arXiv:0912.0294), Z^2 no (only quoted Bourgain). Your recollection that
  the Moebius/hyperbolic map was NOT stated for general-graph shells is wrong: it is (FHS 2006 Thm 3.6, via the review).
- "Ours is (1 + b/(8J))^{-2} per shell; uniform in the potential": no source found stating a uniform rate on matrix-valued shells; the scalar
  FHS bound delta = C/(C+Im lambda) with C = 1/Im lambda is uniform in q (my arithmetic). Not found.
- Combes-Thomas: standard statement is Kirsch Thm 11.2 with exponent delta/(12 d) and delta <= 1, prefactor 2/delta; I found no "Im z/(8d)" form.
- MacKinnon-Kramer 1981/1983 as "recursive Green's function" papers: CORRECTED: transfer-matrix method for strips; the Green-function recursion
  version is a later paper (MacKinnon 1985, unverified). Lee-Fisher 1981: not confirmed (see Section 4).
- Localisation = "boundary matrix becomes real as b -> 0": CORRECTED, see Section 6 (Im G -> 0 is necessary for no a.c. spectrum; pure point needs
  sum_y |G(x,y;E+i0)|^2 < infinity, i.e. Im G = O(b)).
- Diaconis-Freedman "treats random Moebius maps? check": NOT FOUND (checked the 1998 preprint text: no Moebius, no continued fractions).
- Owner's recollection on diagonal layers: "the standard choice is rows because the off-diagonal block is the identity and the symplectic transfer
  matrix exists; I know of no Anderson work in the diagonal Green-operator form." First half: CONFIRMED in substance (rows give identity coupling,
  invertible, symplectic transfer matrix; Schulz-Baldes 2211.05029 says the standard transfer matrix needs invertible off-diagonal blocks, and
  Dwivedi-Chua say earlier constructions were limited to invertible hopping), but I found no source stating "rows are the standard choice because
  ..." as such. Second half: NOT FOUND either (no Anderson or tight-binding work on diagonal layers in Green-operator form found; one
  diagonal-to-diagonal transfer-matrix paper for a lattice gas; CC network model is a different, unitary, finite-width setting). Not a proof of
  absence.
- Related, new: your belief that Weyl-disc/Moebius frameworks cover this layering: NOT SUPPORTED. Sadel and FHS need finite shells; Schulz-Baldes 2008
  needs invertible blocks; Schulz-Baldes 2022 needs closed ranges and orthogonality, which fail for 1+S (my reading).

## Not found (search strings tried)

- "Sadel ... cited by" Z^d random iid; "Anderson model Z^2 spherical shells block tridiagonal Riccati recursion boundary Green function matrix Weyl disc
  nested absolutely continuous spectrum"; "partial antitrees Anderson model absolutely continuous spectrum Sadel Breuer Keller Stollmann antitrees":
  only Sadel's own work and reference lists.
- "rigorous enclosure interval arithmetic Green function Anderson model single disorder realization certified bounds Weyl disc resolvent localization
  length validated numerics": nothing.
- "perfect simulation coupling from the past random continued fraction invariant measure random Schroedinger operator Dyson Schmidt Lyapunov exponent
  exact sampling"; "exact sampling Green function half-line Anderson model random Moebius map backward iteration perfect simulation m-function Weyl
  invariant measure Lyapunov": only generic CFTP.
- "perfect simulation random walk in random environment exact simulation infinite environment revealed lazily coupling from the past": nothing specific
  (Andrieu-Doucet-Rubenthaler directed polymers slides, unopened).
- "recursive Green's function method disordered 2D lattice circular annular radial slicing concentric rings surface Green function Anderson": only
  Thorgilsson et al. (ballistic).
- Section 7: "Anderson model square lattice transfer matrix diagonal direction (1,1) 45 degrees strip tight-binding recursive Green function rotated
  lattice" (only axis-aligned strips, hard-square lattice gas); "block Jacobi operators non-invertible off-diagonal blocks transfer matrices Weyl theory
  singular coefficients matrix Jacobi degenerate" (found Schulz-Baldes 2211.05029, Moszynski-Swiderski, Dwivedi-Chua); "Fannes Nachtergaele Werner
  Finitely correlated states on quantum spin chains two-dimensional lattice generalization" (no 2D extension by these authors found); "hierarchically
  semiseparable off-diagonal rank Schur complement two-dimensional grid nested dissection separator rank logarithmic Poisson Helmholtz front" (found
  Gatto-Hesthaven, Xia); "Chalker Coddington Percolation, quantum tunnelling and the integer Hall effect J. Phys. C 21 2665 1988 transfer matrix network
  model" (original not reachable).
- Not attempted for lack of access: MathSciNet, zbMATH, Google Scholar "cited by" lists, the JFA 2006 FHS text, Aizenman-Warzel book,
  Keller-Lenz-Warzel, Combes-Thomas 1973 original, Aizenman-Molchanov original, Lee-Fisher originals, Chalker-Coddington 1988 original, Richter's
  thesis, FNW 1992 full text, Baxter's book, Avila-Schulz-Baldes-Villegas-Blas 2013, Grossmann et al. full text.
- Suggested next checks if priority matters: (1) open FHS JFA 2006 Sec. 2-4 (conditions on graphs; Lemma 3.5, 4.5 rates) and cite them as the source of
  the map and backward-limit theorem; (2) Sadel 2021 Prop. 3.2 and Prop. 6.1 proofs to compare his nested discs with Im G >= b G*G; (3) forward
  citations of both via Google Scholar by hand; (4) Grossmann-Schulz-Baldes-Villegas-Blas and Avila et al. for infinite-fibre rows; (5) Richter's thesis via
  the Osnabrueck library.
