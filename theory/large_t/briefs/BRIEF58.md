# BRIEF 58: the averaged channel in a magnetic field, rung 2: no exponential confinement at weak disorder

Read first: `CLAUDE.md` at the root (it binds you), `NORTH_STAR.md` (the goal of 2026-12-12 is at the top; this
brief is rung 2 of its ladder), then `COMMON3.md` and `COMMON4.md` in this directory. Then, as leads and not as
inputs:

- `theory/large_t/REPORT57.md` (rung 1, by a model of your family, **unrefereed**). Its §9 and the supplement to
  9A claim: at `α = ±1/3` and `0 < σ/J ≤ 10⁻⁷⁰⁰`, `Σ_R (2R+1) P_R(∞) = ∞` and the instantaneous second moment
  diverges. Its §1, §4, §6A and §7A are used there. Its §11 gives the author's odds for extensions.
- `theory/large_t/REVIEW56b.md` §2 (a referee of another model, writing about a different report): a sketch of
  why, at small Gaussian disorder and a flux with a gap of non-zero Chern number, no localisation bound can
  hold at all energies (integer Hall conductance constant on localised intervals, zero at −∞, non-zero in a
  clean gap that survives as a mobility gap). A sketch, not a refereed proof.
- `theory/large_t/LIT6_magnetic.md` (literature sweep, unverified notes; Aizenman–Graf 1998, Elgart–Graf–
  Schenker, Germinet–Klein–Schenker, Germinet–Klein–Mandy, Becker–Han, Nandkishore–Potter).

A refereed result must not rest on an unrefereed one. **Your report must be self-contained**: whatever you take
from `REPORT57.md` you restate and prove again in full (you may improve it), so that a referee can read your
report alone. Results of the record (`dag.md`, status `accepted` or `checked`, all at zero field) may be cited
by node id only where you show that their proof does not use that the matrix is real.

Report: `theory/large_t/REPORT58.md`. Scratch: `theory/large_t/scratch58/`. Do not change any other file, do not
commit, do not push. Numerics: at most 4 cores at `nice -n 10` and 8 GB; every run must serve a stated purpose.

## From the project's owner (verbatim, 2026-12-12)
"magnetic field: ... that is our new north star. Let us now make that our new focus. We are interested in the
averaged channel, in 2d, now in the presence of a magnetic field"

"I agree with the north star. the ladder sounds good. I propose launching astra 6.3 max provers serially at the
ladder."

## The model
As in BRIEF57: `H_φ = −J·A_φ + σ·diag(v)` on ℤ², `v_x` independent standard Gaussians, flux `φ = 2πα` through every
plaquette (Landau gauge `⟨x+e₁|A_φ|x⟩ = 1`, `⟨x+e₂|A_φ|x⟩ = e^{iφx₁}`), `λ = σ/J`. `p_t(x)` the averaged population of
a launch at the origin, `Π_xo` its plateau, `P_R(t)` the escape from the box of radius `R`, `m₂(t) = Σ_x |x|² p_t(x)`.

## Targets, in order of importance

1. **The theorem at a disorder one can name without embarrassment.** Prove, at `α = 1/3`, that the averaged
   channel is not exponentially confined for all `0 < λ ≤ λ₀` with `λ₀` explicit and as large as you can make
   it; `10⁻⁷⁰⁰` is a proof of concept, the target is `λ₀ ≥ 10⁻²` and the hope is `λ₀` of order `0.1` to `1`. Everything
   that enters `λ₀` is to be explicit: the gap and the decay of the clean Fermi projection at the cut (closed
   form or rigorous enclosure), the comparison of the disordered with the clean projection (a better
   resolvent estimate at the cut than a Neumann series in `√λ`: fractional moments with the exact Gaussian
   single-site integral, a finite-volume criterion, large deviations for the potential in a box, or a
   rigorous computer-assisted enclosure are all admissible), and the continuity of the Chern marker. Say
   which step limits `λ₀` and what the true threshold is expected to be (physics literature: for box disorder
   the extended states are reported to disappear around `W ≈ 5–6 J`; for Gaussian disorder no value is known
   to us).
2. **A quantitative statement, not only a divergence.** "The sum diverges" does not say how. Prove the
   strongest explicit lower bound you can on the growth: of `Σ_{R ≤ N} (2R+1) P_R(∞)` (or of the plateau's
   truncated second moment) as a function of `N`, and of `m₂(t)` as a function of `t`, each with constants. A
   finite-volume version of the Chern-marker argument should give a rate: if the truncated second moment at
   scale `N` were below a threshold, the marker of a patch of size `N` would be within `1/2` of zero. State what
   this implies for a power law: if `P_R(∞) ≤ C R^{−a}` then `a ≤ a₀` with `a₀` explicit (REPORT57 says `a₀ = 2`; can
   it be lowered?), and whether any lower bound on the exponent (an upper bound on the tail, uniformly in the
   volume) can be proved at weak disorder: an a priori bound, the localised bands at the spectral edges, or a
   bound on the weight of the energies near the critical ones.
3. **Which alternative holds.** REPORT57 leaves two possibilities: the plateau has a mass defect
   (`Σ_x Π_xo < 1`), or it has full mass and infinite second moment. Decide, or prove an obstruction to
   deciding, and say what each means for the channel `Φ_t` as `t → ∞` (does `Φ_t` converge, in which topology, and
   to a trace-preserving map or not). Relate this to the record's convergence results at every disorder
   (`p-gap-measure`, `p-pointwise`, `cu-pointwise`) in the form in which they survive a flux.
4. **Every flux.** Extend from `α = 1/3` to every rational `α = p/q` for which some gap of the clean model has
   non-zero Chern number (which are these? all `q ≥ 3`?), with the dependence of `λ₀` on `α`; say what happens as
   `α → 0` (Landau levels: gap of order `α`), at `α = 1/2` (real gauge; no theorem expected) and for irrational `α`.
5. **Where the non-confined weight sits.** Lower and upper bounds, with constants, on the part of the
   launch's spectral weight that can escape: an upper bound on the energy window(s) outside which the
   correlator decays exponentially at weak disorder (so that the non-confined part of `Π` is carried by a
   small window), and what this gives for `P_R(∞)` at intermediate `R` (a certified statement of the kind
   "`P_R(∞) ≥ c` for `R ≤ R₁(λ)`" or "`≤ c' + C e^{−κR}`").
6. **A benchmark for the north star.** Propose, with reasons, the pair (flux, disorder) at which the north
   star's statement should be attacked, such that target 1 covers it; and give your own odds, separately, for
   a certified upper bound and a certified lower bound on the exponent of the plateau's tail there.
7. **One page on rung 3** (the edge): the precise statement to aim for about the averaged channel on a
   half-plane or a patch with a wall at weak disorder (one-way transport of an averaged packet launched at
   the wall: a lower bound on the averaged displacement along the wall, uniformly in time), and what is
   known. Proofs not required; references with the level at which you read them are.

## Rules specific to this brief

- A confident, plausible, wrong claim is the only real failure. Your report will be read by a referee of a
  different model. Structured proofs (`⟨1⟩1, ⟨1⟩2, …`), every constant explicit. Never call an incomplete argument
  a proof; say at every moment what is proved, what is conditional and what is not proved.
- Check your own supplement-style arguments adversarially before relying on them: the step from "finite
  second moment of the plateau with full mass" to "the Chern marker vanishes" (eigenvector centres, mass
  transport, exchange of sums, simplicity of the spectrum, measurability of the centre) is where a referee
  will look first. Give it in full.
- Do not stop at a partial result: when a route fails, write down what failed and why (an obstruction is a
  result) and take the next.
- Computation: exact or rigorously enclosed steps may be part of a proof, with the program and its output
  given; sampling and floating point are for discovery and tests only and are labelled as such. Evidence
  about the lattice comes from two-dimensional patches; tiny systems appear only as labelled checks of a
  formula or of code. Sampled runs of the model exist in `film/magnetic/` (for a film); they are not inputs.
- Gaussian disorder only. No personal details to outside services; generic client; no registrations.

## The report

One page of summary first: the statements proved, with constants; what is conditional; what is not proved; how
each computer-assisted step can be rerun. Then proofs, obstructions, numerics (labelled), literature (with the
level at which each source was read). Your own odds for anything left as a conjecture.
