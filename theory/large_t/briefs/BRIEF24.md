# BRIEF 24: the four unproved claims about the interpolation family of the stochastic-integral series

Read `COMMON3.md` first. Report: `theory/large_t/REPORT24.md`; scratch: `theory/large_t/scratch24/`.

## State
The stochastic-integral series of Kurečić and Osborne (arXiv:1809.04341; node `in-ko`) was embedded in an
interpolation family F(μ,t) (μ = 0 a Lindblad semigroup, μ = 1 the exact averaged channel). The referee
(REVIEW_D2) accepted part of what the project's first session claimed about it (`nodes/x-pl-ko.tex`) and
found four claims not established; they are stated, with the referee's reasons and the referee's
counterexamples, in `nodes/x-pl-ko-open.tex`. Read both node files in full, `theory/large_t/REVIEW_D2.md`
section x-pl-ko, the two plans cited in the provenance line (`theory/plans/PLAN_C_resummation_astra.md`,
`theory/plans/PLAN_A_claude.md`), and `nodes/x-pl-planb.tex`, `nodes/x-am-strong.tex`.

## Targets: for each of the four, a theorem that replaces it, or a refutation with the structure that is there
(a) The inner region (ν = (1−μ)σ²t² fixed, t → ∞) on the infinite square lattice: prove the entrywise limit
    of populations E_V[Π_V e^{−ν(1−Π_V)}] or the correct replacement. The plateau and pointwise-in-time
    results now available may supply what was missing: REPORT15 (refereed, REVIEW15: at every disorder each
    site population converges pointwise in time, the averaged gap measure of a landing is an atom at zero
    plus an L¹ density) and REPORT2/REPORT4 (plateau exists; certified localisation for σ/J ≥ 11.85). State
    the mass that can be lost when the spectrum has a continuous part, and prove the limit with no loss
    where pure point spectrum is known. The replacement of the varying Gaussian variance by σ² in infinite
    volume needs its own argument: supply it.
(b) The static diffusion constant of the outer (large κ) expansion on ℤ²: an exact statement of what the
    expansion computes (a random walk with symmetric random bond rates 2J²κ/(κ² + (V_x − V_y)²)), its
    effective diffusivity as a convergent or asymptotic series in 1/κ with a remainder bound uniform near
    the hydrodynamic pole, and whether a logarithm appears at any finite order. Random-conductance
    homogenisation theorems may be used as inputs if their hypotheses are verified for these rates (they
    are bounded above; are they bounded below? if not, which theorem applies): cite exactly.
(c) The plateau formula Π_V = (1 + K_V)^{−1}: the referee's torus example shows it fails at a singular
    deterministic sample. Find the exact domain of validity: almost surely in finite volume (proved);
    in infinite volume under pure point spectrum? as a statement about the closure of a quadratic form?
    Prove the strongest true version and say what K_V is as an operator (a generator of which process).
(d) Truncating the bridge modes at N: the claimed uniform rule J → J e^{−b/(π²N)} is false for close jumps
    (the referee's example). Prove the correct statement: an explicit bound on the error of truncating the
    stochastic-integral series at N modes, in induced trace norm, with its dependence on a = Jt, b = σ²t²
    and N made explicit, and the number N(a,b,ε) of modes that suffices; and a matching lower bound for some
    input. This is the quantitative form of the contractive structure of the series; exploit that every
    partial resummation is a contraction where it is one, and say where it is not.
Proofs for the lattice and for finite patches of the lattice; a two- or three-site system may appear only
as a labelled check of a formula.
