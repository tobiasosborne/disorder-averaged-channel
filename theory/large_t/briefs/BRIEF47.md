# BRIEF 47: a fast-multipole analogue for the averaged dynamics

Read `COMMON4.md` first, then `REPORT43.md` with `REVIEW43.md` (accepted by its referee; not yet transcribed:
cite the review's accepted statements 1 to 8 and prove anything else you use), `REPORT46.md` (unrefereed),
`EXP3.md` (numerics) and `REPORT45.md` (unrefereed). Report: `theory/large_t/REPORT47.md`; scratch:
`theory/large_t/scratch47/`.

## The question (from the project's owner)
On the sentence "the data-structure question in its sharpest form is how to store and push forward a
probability measure on boundary matrices; a tensor train along the cut is one candidate":
"I am reminded of the fast multipole method here. Can we exploit moment representations for larger times";
and: "use different quadrature rules obviously for our FMM analogue".

## The owner model's sketch (derived in conversation; NOT in the record; check it, do not trust it)
(F1) What carries over from FMM exactly: disjoint blocks have independent disorder. So the law of the
     boundary response of a block (at fixed complex energy, or jointly at E ± iη for the pair) is the
     pushforward of the PRODUCT of its children's laws under the Schur merge. A tree (quadtree, or binary
     splits) replaces the row-by-row transfer. Each level may store the law as a quadrature rule (nodes =
     boundary responses, weights) and recompress after each merge: a rule with n nodes per child gives n^k
     nodes for the parent, reduced to m nodes exact on a chosen m-dimensional test space
     (Tchakaloff/Carathéodory; the recombination algorithms of Litterer–Lyons and Tchernychova). The rule
     may and should differ by level: Gauss–Hermite (or a rational Gauss rule with the Möbius poles
     prescribed) in v at a leaf; rules exact on the functions through which a parent depends on a child
     higher up. EXP3's two-half product dictionary is one level of this.
(F2) What does not carry over: far-field smallness. In FMM separation makes high moments irrelevant. At the
     benchmark R = 10 against a localisation length of about 8: the problem is near field, every site in
     the patch has importance O(1), and adjacent blocks share a whole edge. So the order needed is not small
     for geometric reasons; any compression is a property of the law, to be measured or proved.
(F3) Moments in which variable. Polynomial moments of Green matrices diverge as η → 0 (Cauchy tails; the
     reason the fractional-moment method exists). A bounded coordinate is needed: the block scattering
     matrix (Cayley transform of the boundary Green matrix), |S| ≤ 1, strictly inside for η > 0. The merge
     is then the star product, a multiple-reflection series, convergent for η > 0; truncation at k
     reflections uses the mixed moments E[S^{⊗a} ⊗ S̄^{⊗b}], a + b ≤ k, of each child. Guess: the order
     needed grows like J/η, i.e. linearly in time (compare the linear growth of the adapted local dimension,
     REVIEW43 statement 4).
(F4) Where moments and special quadrature should really pay: the time direction. In the dilation the pair
     generator 𝓗 = −J(A⊗1 − 1⊗A) + σ Σ_x (n_x − n'_x) v̂_x is self-adjoint on pairs ⊗ fields, and every
     matrix element of Φ_t is ⟨a| e^{−it𝓗} |oo, vac⟩: the Fourier transform of a spectral measure on energy
     differences, with an atom at 0 (the plateau). Its moments are the short-time coefficients. For the
     return probability the measure is positive (`p-gap-measure`), the Abel average is
     ∫ λ²/(λ² + ω²) μ(dω), a Stieltjes-type function of λ², and (i) Gauss and Gauss–Radau rules (a node
     pinned at ω = 0) built from the same moments give two-sided bounds (Golub–Meurant); (ii) such
     functions have rational approximants with error ~ exp(−π² K / log(range)), so the whole time dependence
     up to T is carried by about log(σT)·log(1/ε) numbers, e.g. its values on a log-spaced ladder of widths:
     "all times" would reduce to logarithmically many fixed-width resolvent problems. For the ESCAPE the
     measure is signed (`ft-positivity` is an accepted obstruction to positivity): what survives
     (polarisation; the staying probability ⟨ψ_t|1_B|ψ_t⟩ as a quadratic form)? REVIEW43 statement 7 has an
     inversion from Abel widths whose amplification is at least 8^m/(2m+1): is that the truth or an
     artefact of polynomial (rather than rational, log-spaced) inversion?
(F5) FMM in time in the literal sense: history compression of a memory kernel by a sum of exponentials
     (Alpert–Greengard–Hagstrom; Lubich–Schädle), log T modes for algebraic tails. Applies to the
     Nakajima–Zwanzig kernel of the averaged dynamics (`x-pl-ko` has it); for static disorder the kernel
     does not decay, and the question is the structure of its tail.

## Targets
1. **The tree.** State and prove (F1) as an identity (the merge map, the independence, which joint data the
   pair needs: REVIEW43 statement 5 says two energies require jointly distributed boundary data within each
   half). Then the error theorem for recompression: if each level's rule is exact on a test space 𝒯_ℓ and the
   merge map sends 𝒯_{ℓ+1}∘merge into (approximately) ⊗𝒯_ℓ, how do the errors add up the tree? Give it with
   constants in a norm in which the merge is a contraction or has an explicit Lipschitz bound at η > 0.
2. **The right coordinate and the right rule.** (F3): the bounded coordinate, the star product, the
   convergence rate of the reflection series in terms of η and the block size (prove a bound; is 1 − |S|
   of order η × dwell time?), and the size of the moment space actually needed (symmetric tensors: count).
   Leaf rules: compare, with proved error bounds for the single-site Möbius dependence on v at height η,
   Gauss–Hermite, a rational Gauss rule, and trapezoid on a shifted contour (the integrand is analytic in
   |Im v| < η/σ). Which gives nodes per site ∝ log(1/ε) instead of ∝ σ/η, if any?
3. **Time: bounds from moments, and the logarithmic ladder.** (F4): (a) for the return probability at the
   benchmark, compute by exact arithmetic the Gauss and Gauss–Radau two-sided bounds on its Abel average at
   λ/J ∈ {1, 0.3, 0.1} from as many exact moments as is feasible, and say how the gap closes with the number
   of moments (this is a certificate if done in exact arithmetic; otherwise label it); (b) what replaces
   positivity for the escape from B_10, and the resulting bounds; (c) the theorem behind "log T · log(1/ε)
   numbers": statement with constants for the positive case, the correct statement for the signed case,
   and whether a log-spaced ladder of Abel widths with rational interpolation has a certified, non-exploding
   error, in contrast with REVIEW43 statement 7.
4. **A test of (F1) on a 2D patch** (numerics, labelled): binary tree on an open square of side 16 or 32 at
   σ/J = 2.309, heights η/J ∈ {0.3, 0.1, 0.03}; per-level rule of n nodes with recombination; error of the
   Abel-averaged escape from B_R (R such that the patch is adequate; say which) against sampled
   diagonalisation with its standard error, as a function of n and of the choice of test space. The
   question the owner needs answered: does a level-adapted deterministic rule beat plain sampling with the
   same number of resolvent solves, and by how much?
5. **Verdict.** Which of F1 to F5 is a route to the benchmark curve beyond Jt = 4.63, with an honest cost.

## Rules specific to this brief
- The owner knows FMM, hierarchical matrices and the tensor-network literature; do not explain them.
- No two-site or three-site systems as evidence. Sampled numbers are labelled sampled; a comparison with
  sampling is not a certificate.
- Say plainly where the sketch is wrong.
