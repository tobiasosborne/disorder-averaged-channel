# BRIEF 53: the averaged channel in Fourier space, I: the blocks at fixed momentum transfer, the coherent multiplier E e^{-itH}, the momentum kernel

Read `COMMON4.md` first, then `nodes/x-ch-series.tex`, `nodes/x-ch-dilation.tex`, `nodes/x-ch-laplace.tex`,
`nodes/in-ko.tex` and `nodes/ko-inner.tex` (the owner's stochastic-integral method: it is a method for
E e^{itH} itself), `nodes/d-structure.tex`, `nodes/d-hopping.tex`, `nodes/d-plateau.tex`, `nodes/k-moment.tex`,
`nodes/ft-certificate.tex` with `nodes/fc-curve.tex` (how finite-time enclosures at the benchmark are made),
`nodes/in-wegner.tex`, and `REPORT51.md` with `REVIEW51.md` (nested operator balls, the exact sampler). A
literature note may appear as `theory/large_t/LIT_fourier.md` while you work: read it when it does; cite only what
you have read. A companion report (BRIEF54, another author) treats the density transfer function
F(q,t) = Σ_x e^{−iq·x} p_t(x); do not duplicate it beyond what your theorems give for free.
Report: `theory/large_t/REPORT53.md`; scratch: `theory/large_t/scratch53/`. Resources: up to 4 cores at
`nice -n 10`, under 4 GB of memory (check `free -g`).

## From the project's owner (verbatim)
"ok... Let us zoom out a little. I want to retain our focus on the averaged channel. This is operationally the
correct object. This is why I am so focussed on having the averaging done in advance. Now the escape
probability is a great challenging goal, but I am willing to focus on other operationally meaningful quantities
if we have greater leverage. A group of natural such quantities is in fourier space: what do we know about the
action of the averaged channel on fourier modes?"

## The owner model's sketch (NOT in the record; check it, do not trust it)
(F1) **Blocks.** The law of the field is translation invariant, so Φ_t commutes with the action of translations
     on operators. Writing an operator kernel as ρ(x,y) = e^{iq·(x+y)/2} f(x−y), or in momentum space ρ̂(k, k−q),
     the channel is a direct integral over the momentum transfer q ∈ torus of maps Φ_t^{(q)} acting on functions
     of the relative coordinate r ∈ ℤ² (equivalently of k). On lattice Weyl operators e^{iq·X}T_a the channel
     keeps q and mixes a. Since Φ_t is unital and trace preserving, each block is a contraction on ℓ²(ℤ²). At
     q = 0 the vector δ_{r,0} (the identity operator) is fixed by the block and by its adjoint, and
     ⟨δ_0, Φ_t^{(q)} δ_0⟩ = F(q,t). The clean generator in block q is a hopping in r with amplitudes 2J sin(q_j/2)
     (it vanishes at q = 0); the J = 0 channel is f ↦ f(0)δ_0 + e^{−(σt)²}(f − f(0)δ_0) in every block. The
     blocks are not semigroups in t (static disorder); in the white-noise limit they are, and each block is a
     rank-one perturbation of a solvable operator (Haken–Strobl).
(F2) **A Kraus operator that is a Fourier multiplier.** M_t = E e^{−itH} commutes with translations, so it is
     multiplication by g_t(k) in momentum space, g_t(k) = Σ_x e^{−ik·x} E⟨x|e^{−itH}|o⟩, and
     Φ_t(ρ) = M_t ρ M_t* + Ξ_t(ρ), Ξ_t(ρ) = E[(U_t − M_t) ρ (U_t − M_t)*] completely positive. So in block q the
     channel is multiplication by g_t(k) conj(g_t(k−q)) plus a positive remainder, and the q = 0 block is a
     doubly stochastic kernel P_t(k|k′) = |g_t(k)|² δ(k−k′) + (scattered part). |g_t(k)|² is the weight left in
     the unscattered beam: an operational quantity (time of flight) which is a ONE-path object and which
     DECAYS in time, so that for it long times should be the easy end. At J = 0, g_t = e^{−(σt)²/2}.
(F3) **The late tail is the whole problem.** g_t(k) = ∫ e^{−itE} A(k, dE) with A the averaged spectral measure
     of a plane wave (per unit volume). Decay in t is smoothness of A in E. The owner model tried one device:
     shift the Gaussian field on a box Λ into the complex plane, v_x → v_x − iα; the evolution gains a damping
     e^{−ασt} while the walk is in Λ and the density costs e^{α²|Λ|/2}; with |Λ| ~ (Jt)² the optimum is a
     constant factor e^{−c(σ/J)²}, not decay. Something better is needed: analyticity of the averaged Green
     function in a strip at the benchmark (the known proofs are for large disorder), bounded variation of
     A(k,·), a renewal/independence structure in time, the nested operator balls of REPORT51 applied to
     E G(z), the supersymmetric or the stochastic-integral representation, or an obstruction.
(F4) **Symmetries of the momentum kernel.** Time reversal (H real) should give P_t(k|k′) = P_t(−k′|−k); the
     sublattice transformation with v → −v relates k and k + (π,π) with t → −t; the lattice symmetries act
     jointly. The physics literature describes a coherent backscattering peak at k = −k′ and, with
     localisation, a forward peak at k = k′ in the long-time kernel (owner model's recollection; unverified).

## Targets
1. **The block decomposition (theorem).** State and prove (F1) precisely on ℓ²(ℤ²) (which spaces; measurability
   and continuity in q; the Heisenberg and the Schrödinger form; the Weyl-operator form), the properties of the
   blocks (contraction constants on which spaces, the fixed vector at q = 0, positivity structure: what
   replaces complete positivity block by block), the behaviour under the symmetries, and the exact J = 0 and
   first-order-in-h blocks from `d-hopping` with its remainder. State how the diamond norm of a covariant
   difference of channels is or is not controlled by its blocks (sup over q of which norm? give the
   inequality that is true).
2. **The coherent multiplier (theorems, explicit constants).** (F2): the decomposition and its consequences
   (‖M_t‖ = sup_k |g_t(k)|; the survival of a wave packet; the scattered part as a positive kernel). Then
   g_t(k) itself at the benchmark σ/J = 2.309: (a) a certified enclosure of g_t(k) on a grid of k (and of
   sup_k |g_t(k)|, and of E⟨o|e^{−itH}|o⟩ = ∫ g_t) for Jt up to as far as your method reaches, by a route
   with explicit error terms (the hopping-resummed or Hermite series of `x-ch-dilation`, the
   stochastic-integral series of `in-ko`, a certified one-path computation on a finite patch with the
   entrance bounds of `ft-costs`/`z-finite-time`; whichever is cheapest); say whether the arithmetic deserves
   the word certified; (b) the late tail: an explicit bound |g_t(k)| ≤ envelope(t) → 0 valid for ALL t at the
   benchmark, or the strongest thing you can prove in its place (a bound in mean square in t, a bound on the
   Abel/Laplace transform, a bound at larger σ/J with the threshold stated), or an obstruction; (c) if (a)
   and (b) meet: the all-time curve t ↦ sup_k|g_t(k)|² (or k-resolved) enclosed to within 0.01. That would be
   the first all-time certified curve of the project at the benchmark: say plainly whether it is achieved.
3. **The momentum kernel.** The symmetries (F4) with proofs; the exact kernel at J = 0 and to first order in
   h; what the plateau channel of `d-structure` gives for P_∞(k|k′) and whether the backscattering and forward
   peaks have an exact formulation with a provable inequality (for instance P_∞(−k′|k′) against the
   average over k, by time reversal and Cauchy–Schwarz). Sampled illustration (labelled) of P_t(k|k′) at the
   benchmark on a patch of side ≥ 48 at a few times, with the weight of the unscattered beam.
4. **The stochastic-integral method on its home ground.** `in-ko` is a formula for E e^{itH}. With
   translation invariance, what does it become for g_t(k) (a Brownian-bridge expectation of a k-dependent
   functional)? Does it give a convergent, effective expansion, a contraction, or the late tail of target 2?
5. **Verdict.** Which Fourier-space quantities of the averaged channel are within reach of an all-time
   certificate at the benchmark and which inherit the difficulty of the escape curve; your odds.

## Rules specific to this brief
- Two-dimensional lattice; small systems only as labelled checks of formulas or code.
- Theorems with explicit constants; sampled or floating-point numbers labelled; a sampled number is never a
  certificate.
- The owner knows covariant channels, Weyl operators, Wigner functions, the kinetic (Boltzmann) limit and the
  Haken–Strobl model; do not explain or survey them.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
