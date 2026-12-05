# BRIEF 51: coupling from the past: exact sampling for the disorder and for the pair walk

Read `COMMON4.md` first, then `REPORT46.md` with `REVIEW46.md` (statement 6 and `nodes/mm-spatial.tex`: the
boundary matrix of the exterior, its law, the coupling bound), `REPORT47.md` with `REVIEW47.md` (the merge
map, the reflection contraction), `REPORT43.md` with `REVIEW43.md` (statement 5: the cut; the endpoints) and
`ADDENDUM48_49.md` (the diamond shells around the launch site, item (R7)). A literature note may appear as
`theory/large_t/LIT_cftp.md` while you work (a separate sweep is running): read it when it does; cite only what
you have read. Report: `theory/large_t/REPORT51.md`; scratch: `theory/large_t/scratch51/`. Resources: up to 3
cores at `nice -n 10`, under 2 GB of memory (the machine is busy; check `free -g`).

## The question (from the project's owner, verbatim)
"about sampling approaches: I want to investigate coupling from the past exact sampling approaches. It would
be amazing if we could get coupling from the past exact sampling working. Both for the disorder realisation
and for the pair walk."

Context: plain sampling of the disorder on a finite patch is the best numerical method the project has. Its
weakness at the benchmark σ/J = 2.309 is not the number of samples but the patch: sampled plateau values were
0.333(10), 0.393(5) on periodic squares of side 47, 75 and 0.416(21) on an open square of side 81. An exact
sampler in infinite volume would remove exactly that bias.

## The owner model's sketch (NOT in the record; check it, do not trust it)
(C1) **Where a "past" is.** The disorder itself is independent and needs no chain. What plays the role of
     the infinite past is the infinite exterior. At a complex energy z = E + ib, b > 0, the exterior of a
     region enters only through its boundary matrix S (Schur complement; `mm-spatial`), and adding one more
     shell (or row) of fresh independent sites acts on S by a random matrix Möbius map. The boundary matrix of
     the infinite exterior is the almost sure limit of the BACKWARD composition f_{V_1} ∘ f_{V_2} ∘ … ∘ f_{V_L}(S_0):
     the same structure as coupling from the past for iterated random maps (Letac's principle), with the
     shells of the lattice in the role of time and "the past" at spatial infinity.
(C2) **The bounding set is the Weyl disc.** Every exterior boundary matrix satisfies Im S ≥ b S*S (up to the
     normalisation by the coupling C; from Im G = b G*G): a matrix ball. Its image under the L maps of the
     revealed shells is again a matrix ball (a matrix Weyl disc), these balls are nested as L grows, and the
     true infinite-volume S lies in all of them, whatever the unrevealed fields are. So the image of the
     ball is a bounding chain in the sense of monotone coupling from the past: when its radius is below ε
     the revealed fields determine S to within ε for EVERY continuation. The stopping radius L(v, ε) is a
     stopping time of the lazily revealed field; correctness needs no theorem about mixing or localisation,
     only the running time does. In the diamond shells of ADDENDUM48_49 (R1) there are no bonds inside a
     shell, so the radial step is a clean Schur map between rings.
(C3) **From ε-exact to exact.** A continuous state does not coalesce in finite time. Two standard devices
     make the output exactly distributed or exactly unbiased with finite work: (i) retrospective sampling of
     an event: to draw a Bernoulli variable with probability p(v) (e.g. "the particle is found outside B_R")
     draw U uniform and refine the enclosure [l_L, u_L] ∋ p(v) by revealing shells until U < l_L or U > u_L; the
     same for the landing site X through enclosures of the cumulative probabilities; (ii) randomised
     truncation of the telescoping series in L (a debiased estimator with finite variance when the radius
     decays fast enough). Either gives infinite-volume samples by finite computation.
(C4) **The particle: Abel averaging is regeneration.** For a fixed field, the Abel average at clock rate λ is
     the stationary state of the dynamics with Poisson resets to the launch state at rate λ, and coupling
     from the past for a process with resets is trivial and exact: go back to the last reset, an
     exponential time T ago, and run forward. So an exact sample of the Abel-averaged landing site on the
     infinite lattice is: T ~ Exp(λ); reveal the field lazily; sample X from |⟨x|e^{−iTH(v)}δ_o⟩|² by (C3)(i) with
     the finite-time enclosures (the factorial entrance bound of REVIEW47 statement 2 / `ft-costs`, with a
     certified propagator on the revealed patch). The plateau is λ → 0, where the regeneration time diverges:
     is there a coalescence structure that does not use resets (for instance through the energy
     representation with (C2), or through the spectral decomposition: draw an eigenstate with weight
     |ψ_E(o)|², then X with weight |ψ_E(x)|²)? The realisation-wise Weyl-disc radius at small b may shrink
     because of localisation even where localisation is not proved: then the algorithm terminates with a
     certified sample at the benchmark although no theorem says it must.
(C5) **The pair walk after the average.** After integrating out the field the pair of paths has complex
     weights (iJ)^n (−iJ)^{n'} exp(−σ²‖D‖²/2) (REVIEW46 statement 1): there is no probability measure on pairs
     to sample from, so exact sampling of the averaged pair walk as such is not defined; what is positive is
     (a) the joint law of (field, landing site), μ(dv)|ψ_t(x; v)|², which (C1) to (C4) sample; (b) at equal
     energies the pair statistic across a cut is a positive kernel and its law is a probability measure
     (REVIEW46 statement 6); (c) the field conditioned on the landing site, ν_x(dv) ∝ |G(x, o; z; v)|² μ(dv) (the
     tilted laws of the nodes `js-*`, `jc-*`), which is what one must sample to see escape events of
     exponentially small probability. For (c) a heat-bath (Gibbs) chain on the field is exactly
     implementable: as a function of one v_y the weight is a rank-one (Möbius) expression times a Gaussian,
     so the one-site conditional is an explicit density. Does that chain admit coupling from the past
     (monotone, anti-monotone, a bounding chain, or domination by the independent Gaussian chain with a
     minorisation)? Is there a positive unravelling of the pair walk itself (two heads and the tape of
     dwell imbalance, REVIEW46) with a Markov structure, or is the sign structure an obstruction?

## Targets
1. **The exterior as a past (theorem).** State and prove (C1), (C2) for the diamond shells and for rows of a
   half-plane: the admissible set of boundary matrices, the nested matrix balls with explicit centre and
   radii, the realisation-free worst-case contraction per shell at height b (explicit), and the enclosure of
   the Abel-averaged escape from B_R of one realisation in terms of the ball (use or sharpen `mm-spatial` (f):
   an error w in the exterior load costs at most (b^{-3} + 2‖C‖²b^{-5})w). The energy integral: the Abel
   average needs all real E for the same field; give the enclosure after the integral (the tails in E from
   REVIEW43 statement 3).
2. **Exactness (theorem).** (C3) with proofs: the retrospective sampler for the escape event and for the
   landing site, its almost sure termination and expected work in terms of the law of the stopping radius;
   the debiased estimator and the condition for finite variance. (C4): the reset representation of the Abel
   average and the exact sampler in time, with the finite-time enclosures written with constants.
3. **The plateau.** What survives as λ → 0: a precise statement of what an exact sampler of the plateau
   landing law Π_{xo} would need, whether a realisation-wise terminating scheme exists without a localisation
   theorem (terminating almost surely iff what?), and an obstruction if there is one.
4. **The pair walk (theorem or obstruction).** (C5): say exactly which objects are probability laws and which
   are not; for the tilted field law the one-site conditional in closed form, and whether coupling from the
   past is available for the heat-bath chain (prove a coupling scheme or exhibit what fails: monotonicity,
   minorisation constants). If a positive Markov unravelling of the averaged pair walk exists, give it; if
   the signs are an obstruction, prove a statement that says so.
5. **Numerics** (labelled; 2D only). Implement the lazy shell-by-shell sampler with the Weyl-disc stopping
   rule at σ/J = 2.309, R = 10, clock rates λ/J ∈ {1, 0.3, 0.1} (and 0.03 if affordable): the distribution of
   the stopping radius L(v, ε) for ε = 10^{-3}; the infinite-volume estimate of A_10(λ) with its standard error
   and the certified per-sample enclosure; the same samples truncated at fixed patches, to show the patch
   bias that the scheme removes; cost per sample against plain sampling on a patch of the radius that
   `mm-cutoffs` or REVIEW43 statement 4 certifies. Compare with the closed intervals of `tn-endpoints` and of
   REVIEW47 statement 4 (A_10(0.3J) ≤ 0.142633454). One test of the heat-bath chain of (C5)(c) on a patch: the
   escape probability to a far ring estimated through the tilted law against plain sampling.
6. **Verdict.** What "coupling from the past works" means here, which parts are exact, what it buys over
   sampling on a certified patch, and down to which clock rate it is practical at the benchmark (estimate,
   with your odds).

## Rules specific to this brief
- A sampled estimate with a confidence interval is evidence, not a certificate, and is labelled; a
  per-realisation enclosure that holds for every continuation of the field is a theorem about that
  realisation: keep the two apart in every table.
- Two-dimensional patches and shells only; a chain only as a check of code, labelled.
- The owner knows coupling from the past, perfect simulation and iterated random maps; do not explain or
  survey them.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
