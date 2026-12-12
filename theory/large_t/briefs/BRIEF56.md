# BRIEF 56: effective localisation at the benchmark: prove an exponential bound on the eigenfunction correlator at σ = 2.309 J with explicit constants

Read first: `CLAUDE.md` at the root of the repository (how the project is run; it binds you), `NORTH_STAR.md`,
then `COMMON3.md` and `COMMON4.md` in this directory. The record now has 508 results (`dag.md`);
`summary/summary.pdf` (7 pages) and `HIGHLIGHTS.md` are the fastest orientation. The node files
`nodes/<id>.tex` are the authority for what a result says.

Report: `theory/large_t/REPORT56.md`. Scratch (code, logs, data): `theory/large_t/scratch56/`. Do not change any
other file of the repository, do not commit, do not push. You work alone: there is one author on this brief.
Numerics: at most 8 cores at `nice -n 10` and 16 GB (check `free -g`); every run must serve a stated purpose.

## From the project's owner (verbatim, 2026-12-12)
"please spawn an astra 6.3 max prover with the brief to prove this conjecture and not stop until it has done so"

## The statement to prove

Setting: `H = −JA + σ·diag(v)` on ℤ², `A` the adjacency matrix, `v_x` independent standard Gaussians, and the
same operator on every finite open box (induced subgraph). `μ_xy` is the spectral measure of `H` at the pair
of sites `x, y` (so `⟨x| f(H) |y⟩ = ∫ f dμ_xy`), and `‖μ_xy‖_TV` its total variation.

> **Conjecture (effective localisation at the benchmark).** At σ = 2.309 J there are explicit numbers
> `C < ∞` and `κ > 0` such that, on ℤ² and on every finite open box, for all sites x, y:
>
>     E sup_t |⟨x| e^{−itH} |y⟩|  ≤  E ‖μ_xy‖_TV  ≤  C · e^{−κ |x−y|₁}.

"Explicit" means numbers, each traceable to a closed form or to a finite computation that the report
specifies completely. The first inequality is trivial; the second is the theorem.

What is wanted, in order of value:
1. The statement with any explicit `C`, `κ`.
2. Constants good enough to use. The project's target (the escape from the box of radius 10, to within
   0.01) needs the finite-box error `≈ C(1+R)^{3/2} e^{−κR/2}` to fall below a few thousandths at a margin `R`
   at which the box can still be computed; `κ ≥ 1/30` and `C ≤ 100` would do. These two figures are the
   owner model's guess at what is true with margin; they were not measured. Measure before you aim.
3. The same at every σ/J in an interval around 2.309, and the dependence of the constants on σ/J.

A weaker correlator that still serves is acceptable if you say exactly which: for instance the bound for
`E sup_t |⟨x| e^{−itH} |y⟩|` only, or a bound on `Σ_{y: |y−x|₁ ≥ d} E‖μ_xy‖_TV`. Uniformity over finite boxes
matters: the project's finite-volume comparisons use it.

## Why this statement (so that you know what it is for)

It is the one missing input. With it, arguments already written give numbers at the benchmark:
- the plateau of the escape equals a finite-box value up to an exponentially small explicit error
  (`nodes/h-spatial.tex` (b), proved there for σ/J ≥ 11.85);
- the averaged weight of pairs of levels closer than `h`, seen from two sites `x ≠ y`, is at most
  `2π h/(√(2π) σ)` at every disorder (a two-site determinant bound of Minami type, averaged over one site and
  integrated over the energy); together with the correlator this bounds the small-gap weight of a finite
  box by an explicit multiple of `h log²(1/h)`, which is the open target `nodes/f-target.tex` with numbers,
  and gives a `log²T/T` rate for time-averaged escape (compare `nodes/p-window.tex`, proved for σ/J ≥ 11.85);
- `sup_t P_10(t)` gets a ceiling below 1 with a number (rung 4 of the ladder in `NORTH_STAR.md`).
Any certificate of the north star already implies a quantitative localisation statement at this disorder,
so no route avoids it.

## What is known, and what is closed (do not retread)

- **In the record, strong disorder only.** The scalar fractional-moment criterion and its certificate:
  `nodes/h-criterion.tex`, `h-certificate.tex`, `h-spatial.tex` (σ/J ≥ 11.85), the later threshold 11.249903, and
  the energy-resolved bounds outside a central band at the benchmark: `nodes/s-energy.tex`, `h-bands.tex`
  (certified band edges at σ/J = 2.309: the criterion holds for |E| beyond them; the centre of the band is
  what is missing). Return-plateau bounds at the benchmark: `z-table`, `z-return-upper`, `h-return-lower`.
- **Closed routes** (`paper/open.tex`, second list; read it): scalar fractional-moment criteria that count
  self-avoiding paths with one weight per edge provably cannot reach σ/J = 10.1; the criterion of the
  first phase (`bench/methods/M23_fv_localisation/`) is above 1 by five orders of magnitude at the equivalent
  disorder at the sizes that could be run; expansions around strong disorder do not converge at the
  benchmark with absolute values; stationary convex relaxations admit complete escape at every order
  (`bench/methods/M24_stationary_bounds/`).
- **A claimed qualitative proof (unverified; treat as a lead, not as an input).** S. Barez, "Exponential
  dynamical localization for the two-dimensional Anderson model with Gaussian-smoothed disorder",
  Hexagon 2612.00422v1 (4 Dec 2026): claims the bound above at every σ > 0 with constants that are only
  existential, by a multiscale construction adapted from an OpenAI preprint of September 2026 for uniform
  disorder and an anonymous "conditional" preprint of October 2026; a Lean development accompanies it.
  None of the three was refereed, and nobody in this project has verified the proof, run the Lean build, or
  checked that its definitions say what the theorem says. What a reader found is in
  `theory/large_t/LIT5_note_sources.md`. You may not cite it as proved. If you use an idea from it, prove
  what you use in the report, in full, or isolate it as a named hypothesis and say that your result is
  conditional on it. Constants extracted from a multiscale induction at weak disorder will be useless for
  item 2; the benchmark is a moderate disorder, with a localisation length believed to be of the order of
  ten sites, and the proof should be designed for that.
- **The natural shape of a proof here** is a finite-volume criterion: a theorem "if a quantity computable in
  a box of side L satisfies an explicit inequality, then the bound holds with explicit C, κ", together with
  a verification of the inequality at σ = 2.309 J. The difficulty is the second half: the quantity is a
  Gaussian average over hundreds or thousands of sites. See the rules on computation below.

## Rules that are specific to this brief

1. **A proof, or nothing called a proof.** A confident, plausible, wrong claim is the only real failure of
   this project. Your report will be read by a referee of a different model, who will try to break it.
   Structured proofs (`⟨1⟩1, ⟨1⟩2, …`, each step a claim with its justification), every constant explicit.
2. **Computation.** A computer-assisted step is admissible when it is exact (integers, rationals) or
   rigorously enclosed (interval arithmetic, with the enclosure argument written out), and the report
   gives the program, its inputs, its output and the running time. Sampling and floating point are for
   discovery and for tests; they are labelled wherever they appear and they are never a step of the
   proof. If the only route you can complete needs a sampled verification with a rigorously bounded
   failure probability (the definition of "guaranteed" in `NORTH_STAR.md` §1 allows 10⁻³ there, while rule 4
   of `CLAUDE.md` does not count a sampled certificate as a result), write it as a separate statement
   under the heading "conditional on a sampled verification", with the failure bound proved and the
   sampled part specified exactly, and keep working on a deterministic verification.
3. **Gaussian disorder only. Two-dimensional patches only**; two-site and three-site systems appear only as
   labelled checks of a formula or of code.
4. **Do not stop at a partial result.** The owner asks that you continue until the statement is proved.
   When a route fails, write in the report what failed and why, as a result in its own right (an
   obstruction with its proof, if there is one), and take the next route. Keep the report current as you
   go: it must at every moment say truthfully what is proved, what is conditional and on what, and what
   is not proved. If you conclude that the statement is out of reach of every route you can find, do not
   pretend otherwise: say so, with the obstructions and the strongest statement you did prove (for example
   the bound on a certified part of the spectrum, a smaller disorder threshold than 11.249903 with its
   constants, or a criterion with its verification reduced to one explicit finite computation and an
   estimate of its cost).
5. **Literature.** Cite what you use, with theorem numbers and the level at which you read it. Do not send
   the owner's name, e-mail address or other personal details to any outside service; use a generic client;
   do not register for services. Do not build or run the Lean repository of the preprint above (it would
   execute unverified code); reading its text is fine.

## The report

Begin with a summary of at most one page: the statement proved, with its constants; what is conditional;
what is not proved; how each computer-assisted step can be rerun. Then the proofs, then the obstructions,
then the numerics (labelled), then the literature. State your own odds for anything left as a conjecture.
