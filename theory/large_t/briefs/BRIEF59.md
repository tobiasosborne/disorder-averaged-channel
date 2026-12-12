# BRIEF 59: the averaged channel in a magnetic field, rung 3: the edge

Read first: `CLAUDE.md` at the root (it binds you), `NORTH_STAR.md` (the goal of 2026-12-12 is at the top; this
brief is rung 3 of its ladder), then `COMMON3.md` and `COMMON4.md` in this directory. Then, as leads and not as
inputs:

- `theory/large_t/REPORT58.md` (rung 2, by a model of your family, **unrefereed**). It claims: at `α = ±1/3` and
  every `0 < σ/J ≤ 0.206` the plateau escape obeys `P_R(∞) ≥ 3/(35000 max(R, R_*)²)`; a general statement for a
  spectral interval with decaying mean projection and non-zero Chern marker; convergence of the instantaneous
  channel against compact tests; the extension to other fluxes. Its §12 is about this rung: 12A proves that a
  **site** launch at an open wall has zero mean displacement along the wall at every time (reflection with
  complex conjugation, and evenness in the field), states a conjecture for a coherent packet with proposed
  constants (`10⁻⁶ Jt − 10³`), and 12B derives positive mean continuous mass of a wall launch **conditionally**
  on Theorem 1.1 of an unpublished preprint (Becker–Yang, arXiv:2609.25000v1), whose proof it did not audit.
- `theory/large_t/REPORT57.md` (rung 1, unrefereed, at this moment with a referee): symmetries of the averaged
  populations and currents with a flux, confinement uniform in the flux for `σ/J ≥ 11.249903`.
- `theory/large_t/REVIEW56b.md` §2 (a referee of another model, about a different report) and
  `theory/large_t/LIT6_magnetic.md` (literature sweep, unverified notes; Elgart–Graf–Schenker on the equality
  of bulk and edge Hall conductance in a mobility gap is the central reference for this rung).

A refereed result must not rest on an unrefereed one. **Your report must be self-contained**: whatever you take
from the reports above you restate and prove again in full (you may improve it), so that a referee can read
your report alone. Results of the record (`dag.md`, status `accepted` or `checked`, all at zero field and
without a wall) may be cited by node id only where you show that their proof uses neither that the matrix is
real nor translation invariance in the direction the wall breaks. A statement that depends on an unpublished
preprint is marked PROVED MODULO that preprint, with the exact theorem and version, and cannot enter the
record until the dependence is removed or the source is published and checked; removing it is worth more than
extending it.

Report: `theory/large_t/REPORT59.md`. Scratch: `theory/large_t/scratch59/`. Do not change any other file, do not
commit, do not push. **Write the report to disk early and keep it updated as sections are finished**, so that
an interruption does not lose finished work. Numerics: at most 4 cores at `nice -n 10` and 8 GB; every run must
serve a stated purpose.

## From the project's owner (verbatim, 2026-12-12)
"magnetic field: ... that is our new north star. Let us now make that our new focus. We are interested in the
averaged channel, in 2d, now in the presence of a magnetic field"

"I agree with the north star. the ladder sounds good. I propose launching astra 6.3 max provers serially at the
ladder."

## The model
`H_φ = −J·A_φ + σ·diag(v)`, `v_x` independent standard Gaussians, flux `φ = 2πα` through every plaquette (Landau gauge
`⟨x+e₁|A_φ|x⟩ = 1`, `⟨x+e₂|A_φ|x⟩ = e^{iφx₁}`), `λ = σ/J`. The wall: the half-plane `x₂ ≥ 0` with an open (Dirichlet)
boundary, and, for statements meant to be compared with computation, a finite open patch. `Φ_t^{wall}` is the
averaged channel of the half-plane, `X` multiplication by the coordinate along the wall. Working benchmark,
proposed in REPORT58 and not yet fixed by the owner: `(α, λ) = (1/3, 1/5)`.

## The question
In the bulk at weak disorder the averaged channel leaks (rung 2). At a wall, physics says more: energies in a
gap of non-zero Chern number carry states that run along the wall in one direction, and disorder cannot turn
them back. What does the **averaged channel** know of this? By REPORT58 §12A a site launch at the wall knows
nothing of the direction: its averaged populations are even along the wall. So the direction lives in the
action of the channel on coherent inputs, that is in the blocks `Φ_t(|x⟩⟨y|)`, `x ≠ y`. Say exactly where, and
prove what you can.

## Targets, in order of importance

1. **One-way transport of an averaged packet.** On the half-plane at weak disorder, exhibit an explicit
   input state that does not depend on the disorder (a unit vector, or a density matrix, supported near the
   wall), a direction `s ∈ {−1, 1}` and explicit constants `v > 0`, `C` with
   `s·(Tr X Φ_t^{wall}(ρ) − Tr Xρ) ≥ v·Jt − C` for all `t ≥ 0`.
   If that is out of reach, prove the strongest true statement of the same kind and say exactly how it is
   weaker: for a time average; for a liminf; for the probability carried across a perpendicular cut
   (`Σ_{x₁ > a} p_t(x) ≥ c` for all large `t` and every `a` up to a growing bound); for the part of the state in an
   energy window; for a flux and a disorder other than the benchmark; on a strip or a finite patch up to the
   time the other walls are reached. Which inputs work is part of the answer: at `α = 1/3` the two gaps have
   Chern numbers of opposite sign, a disorder-independent packet has weight at all energies, and the net
   drift is a sum over them. Give the criterion on the input that fixes the sign, and a packet that meets it.
2. **What is quantised.** Identify a functional of the averaged channel of the half-plane (or of the pair
   bulk and half-plane) that equals an integer, or is bounded below in terms of one, at weak disorder: the
   candidate is the edge index of Elgart–Graf–Schenker expressed through `Φ_t^{wall}` on coherent inputs (a
   current across a perpendicular cut, summed over launches along the wall, with a switch function of the
   energy realised by time averaging). State it as a theorem with hypotheses, limits in a stated order, and
   the precise sense of convergence; prove it or prove what obstructs it. Say what replaces it at finite
   time and for a finite patch, with error terms.
3. **The wall plateau, without the preprint.** Prove unconditionally, at weak disorder and a flux with a
   Chern gap, that the half-plane has non-atomic mean spectral mass seen from the wall (a mass defect of the
   wall plateau: `Σ_x Π^{wall}_{xo} < 1` for `o` on the wall), with an effective lower bound on the defect, and what it
   means for `Φ_t^{wall}` as `t → ∞` (no trace-norm limit on wall inputs?). Compare with the bulk, where REPORT58
   leaves the alternative "mass defect or full mass with infinite second moment" open. If the unconditional
   proof fails, say precisely which statement of the preprint is used and whether a weaker, provable one
   would do.
4. **Direction, flux and gap.** The exact symmetries of `Φ_t^{wall}`: under `α → −α`, reflection along the wall,
   complex conjugation of the input, the checkerboard conjugation with `v → −v`, time reversal. From them: which
   quantities reverse with the field, which are even, which vanish identically (extend REPORT58 §12A from
   site launches to the full list of inputs for which the drift must vanish). The dependence of the sign of
   the transport on the gap, and the small-field limit `α → 0` (Landau levels, skipping orbits; speed and
   width of the edge channel as functions of `α`).
5. **Strong disorder at the wall.** Show that the confinement results of rung 1 (and of the record at zero
   field, where their proofs allow) hold on the half-plane and on patches uniformly in the position of the
   launch, with an explicit threshold: above it there is no transport along the wall, with an explicit
   uniform bound on the displacement. Together with target 1 this brackets a transition; say what can be
   proved about the region in between.
6. **Statements a computation can meet.** At least one theorem with numbers at a finite time on a finite
   patch that an exact-arithmetic or rigorously enclosed computation of modest size can check or sharpen
   (for example a certified lower bound on the averaged displacement of a named packet up to a named time
   at the benchmark), with the program. Sampled runs of the model exist in `film/magnetic/` (flux 1/16,
   `λ = 0.3`, an 81 × 81 open patch, a packet made from a Gaussian at the wall by an energy window of the
   **clean** operator in the first gap: over 480 units of time the mean weight within four sites of a wall
   falls from 0.99 to 0.89 and the peak travels once round the patch, one way). They were made for a film,
   are sampled, and are not inputs; a theorem that bounds what they show would be welcome.
7. **One page on rung 4** (the north star: a power law of the far tail of the bulk plateau with two-sided
   bounds on its exponent). After rungs 2 and 3: the most promising route to an **upper** bound on the tail
   (a lower bound on the exponent), the conditional reduction you would aim to make unconditional, what the
   edge results contribute, and your own odds. Proofs not required; references with the level at which you
   read them are.

## Rules specific to this brief

- A confident, plausible, wrong claim is the only real failure. Your report will be read by a referee of a
  different model. Structured proofs (`⟨1⟩1, ⟨1⟩2, …`), every constant explicit. Never call an incomplete argument
  a proof; say at every moment what is proved, what is conditional and what is not proved.
- The disorder is Gaussian and unbounded: a gap of the clean operator is not a gap of the random one, on the
  half-plane as in the bulk. Every passage from the clean to the random operator, every exchange of limits
  (volume, time, energy, the distance of the cut from the launch) and every use of a trace or an index of an
  operator that is not obviously trace class or Fredholm is where a referee will look first. Give them in
  full.
- An input state made by applying a function of the **sample** Hamiltonian depends on the disorder and is not
  an input to the averaged channel. If such states are used on the way, say how the result is brought back
  to disorder-independent inputs, or say that it is a statement about a different object.
- Do not stop at a partial result: when a route fails, write down what failed and why (an obstruction is a
  result and gets its own statement) and take the next.
- Computation: exact or rigorously enclosed steps may be part of a proof, with the program and its output
  given; sampling and floating point are for discovery and tests only and are labelled as such. Evidence
  about the lattice comes from two-dimensional patches; tiny systems appear only as labelled checks of a
  formula or of code.
- Gaussian disorder only. No personal details to outside services; generic client; no registrations. Do not
  build or run any Lean repository.

## The report

One page of summary first: the statements proved, with constants; what is conditional and on what; what is
refuted; what is not proved; how each computer-assisted step can be rerun. Then proofs, obstructions, numerics
(labelled), literature (with the level at which each source was read). Your own odds for anything left as a
conjecture. Your final message: a short plain summary of the same.
