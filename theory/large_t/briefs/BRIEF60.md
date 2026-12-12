# BRIEF 60: the averaged channel in a magnetic field, rung 4: the north star

Read first: `CLAUDE.md` at the root (it binds you), `NORTH_STAR.md` (the goal of 2026-12-12 is at the top; this
brief is rung 4, the north star itself), then `COMMON3.md` and `COMMON4.md` in this directory. Then, as leads
and not as inputs:

- `theory/large_t/REPORT58.md` (rung 2, by a model of your family, **unrefereed**): at `α = ±1/3` and
  `0 < σ/J ≤ 0.206`, `P_R(∞) ≥ 3/(35000 max(R, R_*)²)`, so a power-law tail `C R^{−a}` needs `a ≤ 2`; §9 (what the Chern
  marker cannot decide; an example in a wider class attaining exponent two); §11B (a conditional reduction of
  an upper bound on the tail to localisation with controlled deterioration off a short list of energies).
- `theory/large_t/REPORT59.md` (rung 3, by a model of your family, **unrefereed**): the wall; §7 (zero ballistic
  speed on the conducting intervals); §15 (a finite periodic test: if the estimate (15.1) holds with exponent
  `b`, the bulk is pure point and `P_R(∞) ≤ 17 n^{−6} + (MC + 10000)/(1 − 2^{−p}) · n^{−p}`, `p = min(1, b)`; (15.1) is not
  proved); §16 (obstructions, the author's odds).
- `theory/large_t/REPORT57.md` (rung 1) with its referee report `theory/large_t/REVIEW57.md` (a different
  model): the statements A1 to A14 of §7 of the review were judged correct, some after repairs written out
  there; they are **not yet in the record**. The population law (5.1) to (5.4) and the transfers of §§6 and 8
  were not accepted.
- `theory/large_t/REPORT56.md` with `REVIEW56.md` and `REVIEW56b.md`: a proof of localisation at zero field for
  `2 ≤ σ/J ≤ 3`, accepted by its referees and **not yet in the record**; `REVIEW56b.md` shows where it fails with a
  flux (Lemma 1 step ⟨1⟩3 needs a symmetric scattering matrix) and which parts survive.
- `theory/large_t/LIT6_magnetic.md` (literature sweep, unverified notes).

A refereed result must not rest on an unrefereed one. **Your report must be self-contained**: whatever you take
from the reports above you restate and prove again in full (you may improve it), so that a referee can read
your report alone. Results of the record (`dag.md`, status `accepted` or `checked`, all at zero field) may be
cited by node id only where you show that their proof does not use that the matrix is real. A statement that
depends on an unpublished preprint is marked PROVED MODULO it and cannot enter the record.

Report: `theory/large_t/REPORT60.md`. Scratch: `theory/large_t/scratch60/`. Do not change any other file, do not
commit, do not push. **Write the report to disk early and keep it updated as sections are finished.** Numerics:
at most 6 cores at `nice -n 10` and 12 GB; every run must serve a stated purpose.

## From the project's owner (verbatim, 2026-12-12)
"magnetic field: ... that is our new north star. Let us now make that our new focus. We are interested in the
averaged channel, in 2d, now in the presence of a magnetic field"

"I agree with the north star. the ladder sounds good. I propose launching astra 6.3 max provers serially at the
ladder."

## The model and the statement
`H_φ = −J·A_φ + σ·diag(v)` on ℤ², `v_x` independent standard Gaussians, flux `φ = 2πα` through every plaquette (Landau
gauge `⟨x+e₁|A_φ|x⟩ = 1`, `⟨x+e₂|A_φ|x⟩ = e^{iφx₁}`), `λ = σ/J`. `Π_xo` the plateau of a launch at the origin, `P_R(∞)` its mass
outside the box of radius `R`. Working benchmark, proposed by the provers of rungs 2 and 3 and not yet fixed by
the owner: `(α, λ) = (1/3, 1/5)`.

> **North star.** For the averaged channel at a fixed flux and weak Gaussian disorder: prove that the far tail
> of the plateau is a power law in the distance, with certified two-sided bounds on its exponent.

After rungs 2 and 3 (unrefereed) one side stands as a draft: the tail is at least `c/R²`. What is missing is
everything on the other side: that the plateau has full mass at all (pure point spectrum of the bulk at weak
disorder with a flux), any upper bound `P_R(∞) ≤ C R^{−a}` with `a > 0`, and any improvement of the 2. Proving
localisation at weak disorder off the critical energies in two dimensions is a hard open problem and nobody
expects it to fall in one campaign. **This brief is therefore graded: the targets below are ordered so that
each one is a result even if the next is not reached.** Do not spend the campaign only on target 1.

## Targets

1. **The upper bound on the tail** at the benchmark (or at any pair (flux, disorder) inside the range where
   the lower bound of rung 2 holds): `P_R(∞) ≤ C R^{−a}`, `a > 0`, `C` and the onset explicit; equivalently full mass
   with a rate. Routes: the periodic test (15.1) of REPORT59 by a scale induction with an energy cover that
   changes with scale; a multiscale analysis with a Wegner estimate and an initial scale that can be
   certified; fractional moments away from a short list of energies with controlled deterioration (REPORT58
   §11B); an adaptation of the method of REPORT56 to complex hopping away from the conducting energies (the
   failing step is an energy monotonicity that needs reciprocity: what replaces it when the Chern marker of
   the Fermi projection at that energy is zero?). Say for each route exactly where it stops.
2. **A finite criterion.** A theorem of the form: *if a quantity computable on one finite patch (or torus) of
   side `n₀` is below an explicit threshold, then `P_R(∞) ≤ C R^{−a}` for all `R`, with `a`, `C` explicit functions of
   that quantity*, with the Gaussian expectation in the criterion treated honestly (it is an integral, not a
   sample: say how it could be enclosed rigorously and at what cost, or which deterministic bound replaces
   it). Then say how far the criterion is from being checkable at the benchmark, and at which (flux,
   disorder), if any, it can be checked with the budget of this campaign; if it can, check it.
3. **Below two.** Improve the lower bound on the tail: `P_R(∞) ≥ c R^{−a₁}` with `a₁ < 2`, or a proof that the method
   of rung 2 cannot give it together with what extra structure would (REPORT58 §9 has an example in a wider
   class attaining two; which property of this Hamiltonian excludes that example?). A lower bound on the
   **time** side is equally welcome: `m₂(t) ≥ c (Jt)^{b}` for some `b > 0` at all large times or in the mean (rung 2 has
   a logarithm).
4. **Subballistic and subdiffusive upper bounds in time.** Without full mass one can still bound the
   dynamics: prove at weak disorder with a flux the strongest upper bound you can on the averaged second
   moment, `m₂(t) ≤ C (Jt)^{b}` with `b < 2` (the trivial bound is `2(Jt)²` per coordinate), or `m₂(t) = o(t²)` with a rate, and
   on the averaged population outside a box growing with time. Together with target 3 this is a two-sided
   statement about an exponent of the averaged channel, in time instead of distance, and would be the first
   in this project.
5. **Where the two-sided statement is provable now.** Find a regime of (flux, disorder), possibly not weak
   and possibly with the flux tending to zero or the disorder tied to it, in which both a lower and an upper
   power bound on a tail of the averaged channel can be proved with explicit constants, even if the exponents
   are far apart, and state the theorem. If no such regime exists with present tools, prove an obstruction
   or say precisely what is missing.
6. **Is the tail a power law at all?** The physics picture (isolated critical energies, localisation length
   `|E − E_c|^{−ν}`, smooth density of states) gives `P_R(∞) ≈ R^{−1/ν}` and `m₂(t) ≈ t^{1−1/(2ν)}`. State the weakest hypotheses
   under which each of these follows as a theorem (upper and lower bounds separately), which of the
   hypotheses rungs 2 and 3 already supply, and what the multifractal corrections discussed in the
   literature would change. Proofs of the implications, not of the hypotheses.
7. **What to do next.** One page: the single statement you would attack in the next campaign, its odds, and
   the computation (exact or rigorously enclosed, with its size) that would most reduce the uncertainty.

## Rules specific to this brief

- A confident, plausible, wrong claim is the only real failure. A claimed proof of localisation at weak
  disorder in two dimensions will be read by a referee of a different model with the assumption that it
  contains an error; write it so that the error, if there is one, can be found: structured proofs
  (`⟨1⟩1, ⟨1⟩2, …`), every constant explicit, every exchange of limits (volume, energy, time, scale) justified,
  every use of independence and of the Gaussian density stated. Never call an incomplete argument a proof;
  say at every moment what is proved, what is conditional and on what, and what is not proved.
- The disorder is Gaussian and unbounded: a gap of the clean operator is not a gap of the random one, and a
  bound that holds off an event of small probability must say what happens on it.
- Do not stop at a partial result: when a route fails, write down what failed and why (an obstruction is a
  result and gets its own statement) and take the next target.
- Computation: exact or rigorously enclosed steps may be part of a proof, with the program and its output
  given; sampling and floating point are for discovery and tests only and are labelled as such. A sampled
  estimate of an expectation is never a certificate. Evidence about the lattice comes from two-dimensional
  patches; tiny systems appear only as labelled checks of a formula or of code.
- Gaussian disorder only. No personal details to outside services; generic client; no registrations. Do not
  build or run any Lean repository. No subagents.

## The report

One page of summary first: the statements proved, with constants; what is conditional and on what; what is
refuted; what is not proved; how each computer-assisted step can be rerun. Then proofs, obstructions, numerics
(labelled), literature (with the level at which each source was read). Your own odds for anything left as a
conjecture. Your final message: a short plain summary of the same.
