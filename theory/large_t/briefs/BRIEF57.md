# BRIEF 57: the averaged channel in a magnetic field, rung 1: strong disorder with a flux

Read first: `CLAUDE.md` at the root (it binds you), `NORTH_STAR.md` (the new goal of 2026-12-12 is at the top:
the averaged channel in a magnetic field, with a ladder of four rungs; this brief is rung 1), then `COMMON3.md`
and `COMMON4.md` in this directory. The record has 508 results (`dag.md`), all at zero field;
`summary/summary.pdf` (7 pages) and `HIGHLIGHTS.md` are the fastest orientation; `nodes/<id>.tex` is the authority
for what a result says. If they exist when you start, read `theory/large_t/LIT6_magnetic.md` (a literature sweep
in progress; unverified notes) and `theory/large_t/REVIEW56b.md` (a referee's list of the places where an
unrefereed localisation proof, `REPORT56.md`, uses that the Hamiltonian is real). `REPORT56.md` is a draft: do not
use it as an input.

Report: `theory/large_t/REPORT57.md`. Scratch: `theory/large_t/scratch57/`. Do not change any other file, do not
commit, do not push. Numerics: at most 4 cores at `nice -n 10` and 8 GB; every run must serve a stated purpose.

## From the project's owner (verbatim, 2026-12-12)
"magnetic field: ... that is our new north star. Let us now make that our new focus. We are interested in the
averaged channel, in 2d, now in the presence of a magnetic field"

"I agree with the north star. the ladder sounds good. I propose launching astra 6.3 max provers serially at the
ladder."

## The model

`H_φ = −J·A_φ + σ·diag(v)` on ℤ² and on finite open patches, `v_x` independent standard Gaussians, `A_φ` the
nearest-neighbour hopping matrix with flux `φ ∈ (−π, π]` through every plaquette: in the Landau gauge
`⟨x+e₁|A_φ|x⟩ = 1`, `⟨x+e₂|A_φ|x⟩ = e^{iφx₁}`, with the adjoint entries. `α = φ/2π`. `h = J/σ`, `ℓ = log(1/h)` as in
the dictionary. The averaged channel is `Φ_t(ρ) = E[e^{−itH_φ} ρ e^{itH_φ}]`; `p_t(x)` the averaged population at `x` for
a launch at the origin `o`, `Π_xo` its plateau, `P_R(t)` the escape from the box of radius `R`. State every result
in a gauge-covariant way and say which quantities are gauge invariant.

## Targets (all at strong disorder unless a statement holds at every disorder; explicit constants throughout)

1. **Inventory.** For each family of the record, decide whether statement and proof hold for `H_φ` verbatim,
   hold after a stated change, or fail, and prove what you claim (for "holds verbatim": go through the proof and
   show where reality of the matrix is or is not used). Families, with entry points: the plateau asymptotics
   and the time law at fixed distance (`s-*`, `l-*`, `p-single-time`); the confinement criterion and its
   certificate (`h-criterion`, `h-certificate`, `h-spatial`; the threshold 11.249903); the bridge-range law on
   the plane (`w-*`, `m-joint`, `l-sqrt`); convergence without a time average at every disorder
   (`p-gap-measure`, `p-pointwise`, `cu-gap`, `cu-pointwise`: the two-potential argument speaks of real
   eigenvectors and intensity profiles); the small-gap and window bounds (`f-cut`, `p-window`, `p-rate`); the
   plateau channel in diamond norm (`d-plateau`, `d-four-site`, `d-structure`); the Abel rate (`a-abel-rate`,
   `js-enclosure`); the finite-time certificates (`ft-certificate`, `fc-curve`); the Fourier-mode results
   (`fb-*`, `df-*`: translation covariance becomes covariance under magnetic translations). A table at the
   start of the report, one row per family: verdict, the change, where it is proved.
2. **Where the flux enters the plateau.** At zero field `P_{d−1}(∞) = 4·C_d·h^d·ℓ^{d−1}·[1 + O_d(ℓ^{−1/4})]`. With a
   flux, different shortest paths to the same site carry different area phases. Decide, with proof: is the
   leading coefficient flux dependent? If yes, give `C_d(φ)` in closed form (the owner model's guess, to be
   checked and not trusted: sums over shortest paths weighted by `e^{iφ·area}` are Gaussian binomial coefficients
   at `q = e^{iφ}`, but the logarithms `ℓ^{d−1}` come from resonances along one path, so interference between
   different paths may be of lower order). If not, find the first order at which the flux enters the plateau
   of a single landing `Π_xo` and of `P_R(∞)`, with its coefficient, and the same for the time law `V_d(τ)`.
3. **The long-time channel.** The analogue of `d-plateau` for `H_φ`: the plateau channel to first order in `h`
   in diamond norm (the bond pinchings in the gauge-covariant bond bases), and the first gauge-invariant
   dependence on the flux, with its order in `h`, its coefficient and its operational meaning (which
   measurement on the output distinguishes `φ` from `−φ`, and `φ` from `0`, and with what bias).
4. **Handedness.** (a) Prove or refute the owner model's claim that the averaged population of a site launch
   shows no handedness: `p_t(x; φ) = p_t(x; −φ)` for all `t`, `x`, and `p_t` has the full symmetry of the square.
   (b) Define the averaged probability current on a bond (gauge invariant) and compute, to leading order at
   strong disorder, the averaged current pattern around the launch site at finite time and in the plateau
   state `Π(|o⟩⟨o|)`: is there a circulating current in the infinite-time averaged state, of which sign and
   size as a function of `φ` and `h`? (c) The averaged orbital magnetic moment or any other gauge-invariant
   chiral observable of the averaged state that is non-zero at leading order.
5. **Confinement with a flux.** The certified range of the confinement bound for `H_φ`, uniformly in `φ`; and
   whether the flux improves or worsens the criterion at a given `φ` (a statement with constants, or an
   obstruction).
6. **What rung 2 will need.** One page: the precise statement, for the lattice with Gaussian disorder, of
   what is rigorously known and what is expected about non-localised energies at weak disorder with a flux,
   and the weakest statement about the averaged channel that would follow (which averaged moment or tail
   cannot be exponentially bounded). Proofs are not required here; references with the level at which you
   read them are.

## Rules specific to this brief

- A confident, plausible, wrong claim is the only real failure. Your report will be read by a referee of a
  different model. Structured proofs (`⟨1⟩1, ⟨1⟩2, …`), every constant explicit. Never call an incomplete argument
  a proof; say at every moment in the report what is proved, what is conditional and what is not proved.
- Do not stop at a partial result: when a route fails, write down what failed and why (an obstruction is a
  result) and take the next. If a target turns out to be out of reach, say so with the strongest statement
  you did prove.
- Computation: exact or rigorously enclosed steps may be part of a proof, with the program and its output
  given; sampling and floating point are for discovery and tests only and are labelled as such. Evidence
  about the lattice comes from two-dimensional patches; two-site and three-site systems (and here: one
  plaquette) appear only as labelled checks of a formula or of code.
- Gaussian disorder only. No personal details to outside services; generic client; no registrations.

## The report

One page of summary first: the inventory table and the statements proved, with constants; what is conditional;
what is not proved; how each computer-assisted step can be rerun. Then proofs, obstructions, numerics (labelled),
literature. Your own odds for anything left as a conjecture.
