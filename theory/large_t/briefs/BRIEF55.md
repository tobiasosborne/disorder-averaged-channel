# BRIEF 55: smeared launch states and smooth detectors: is the difficulty of the escape curve the wide band of δ_o and the sharp box?

Read `COMMON4.md` first, then `BRIEF53.md` and `BRIEF54.md` (two companion reports in progress on the averaged
channel in Fourier space: the blocks at fixed momentum transfer and the multiplier E e^{−itH}; the density
transfer function F(q,t); read `REPORT53.md`, `REPORT54.md` if they exist when you start, unrefereed), the note
`LIT_fourier.md`, `nodes/ft-certificate.tex`, `nodes/fc-curve.tex`, `nodes/z-finite-time.tex`, `nodes/ft-costs.tex`
(what the finite-time certificates compute and what limits them), `nodes/p-pointwise.tex`, `nodes/p-rate.tex`,
`nodes/cu-rate.tex`, `nodes/mm-forgetting.tex` (where the project's localisation-type bounds hold: σ/J ≥ 11.85,
11.25, …), `nodes/in-wegner.tex`, `nodes/in-aw.tex`, `nodes/k-moment.tex`, `nodes/fc-budget.tex`, and `REPORT51.md` with
`REVIEW51.md` and `REPORT52.md` (the per-field enclosures at one complex energy and the fast sweep; the plateau
obstruction). The owner model's own quick sampled probe is in `theory/large_t/scratch55_probe/` (script, logs,
JSON; unreviewed: rerun or replace it, do not rely on it). Report: `theory/large_t/REPORT55.md`; scratch:
`theory/large_t/scratch55/`. Resources: up to 3 cores at `nice -n 10`, under 4 GB of memory (check `free -g`).

## From the project's owner (verbatim)
"on physical grounds I would be happy to simulate the action of the averaged channel on a particle in a smeared
initial state. Depending on the smearing, e.g., as a function of lattice spacing, one could seriously control the
high momentum contributions. The escape prob is a proxy for this more general computation anyway. Could it be
the difficulty of the escape prob is the wideband of the initial state and the sharpness of the box?"

Earlier, the same day: "I want to retain our focus on the averaged channel. This is operationally the correct
object. ... I am willing to focus on other operationally meaningful quantities if we have greater leverage."
And earlier in the project: a weaker target is acceptable if it is north-star shaped, meaning "*no* current
method could calculate the results in that limit"; the escape region may be changed "to another shape if that
helps"; continuum limits of the lattice at various rates are welcome.

## The owner model's sketch (NOT in the record; check it, do not trust it)
(S1) **A launch state is an energy filter.** In each realisation the energy distribution of the launch vector ψ
     is conserved. Its disorder average has mean ⟨ψ, H_0 ψ⟩ and variance Var_ψ(H_0) + σ² Σ_x |ψ(x)|⁴. For δ_o this
     is the whole averaged density of states (all energies: band centre included). For a Gaussian packet of
     width w at rest, |ψ|² ∝ e^{−|x|²/(2w²)}, Σ|ψ|⁴ ≈ 1/(4πw²): a window of width ≈ 0.28 σ/w about the lower band
     edge; with a carrier momentum k_0 the window sits at the clean energy of k_0. The averaged dynamics of ψ
     involves only eigenfunctions in that window.
(S2) **In blocks.** For a smeared launch the output needs the off-diagonal launches E[U(x,a) conj U(x,b)], i.e.
     the blocks of the channel at momentum transfer |q| ≲ 1/w acting on input momenta near k_0 (BRIEF53).
(S3) **What the wide band costs.** The owner model's guess: the long length scales (the plateau of the escape
     from B_10 at the benchmark was sampled as 0.333(10), 0.393(5), 0.416(21) on patches of side 47, 75, 81: it
     had not converged in the patch) come from the band-centre components of δ_o, whose localisation length is
     the longest; a packet at rest of a few sites' width has none of them and should reach a plateau quickly
     on a small patch. What smearing does NOT remove: (i) the slow late approach to the plateau, which comes
     from resonances between nearly degenerate localised states inside any energy window; (ii) the
     per-realisation plateau obstruction of REVIEW51; (iii) the growth in time of the finite-time
     certificates' cost, which is governed by σt and Jt and not by the launch state.
(S4) **What the sharp box costs.** Guess: little. Between the two members of a resonant pair at sites a, b a
     detector A has matrix element (A(a) − A(b))/2: order one for a sharp box when the pair straddles the
     boundary, of order |a−b|·Lip(A) for a smooth detector. So a smooth detector suppresses the short-range
     resonances and leaves the long-range (late-time) ones; it also has a smaller time derivative
     (|d/dt ⟨A⟩_t| ≤ ‖[H_0, A]‖ ≲ J·Lip(A)·const). No change in kind.
(S5) **The lattice spacing.** Two-dimensional white noise of strength g (⟨V(x)V(y)⟩ = g δ²(x−y)) and mass fixed
     means, on a lattice of spacing a, J ∝ a^{−2} and σ ∝ a^{−1}: σ/J ∝ a. The one dimensionless number is
     Γ = (σ/J)·w, w the width of the packet in sites: the continuum family is σ/J = Γ/w, w → ∞. The benchmark is
     Γ ≈ 2.3 at w = 1: a lattice-scale problem, far from this limit. A constant shift of the energy drops out
     of the channel ρ ↦ UρU*, so the logarithmic energy renormalisation of the two-dimensional white-noise
     Hamiltonian should not appear in the averaged channel at all (unverified). Along the family, wide
     packets (Γ ≳ 1) see only energies with kℓ ≲ 1; narrow ones (Γ ≪ 1) contain energies whose localisation
     length is exponentially long in 1/Γ².
(S6) **Where proofs live.** Rigorous localisation with constants is available at large disorder and at extreme
     energies. An energy-filtered launch might put all but ε of its weight where such a bound holds at the
     benchmark's σ/J, although δ_o does not. That would be real leverage: an all-time statement at the
     benchmark disorder for a smeared launch.

## Targets
1. **Theorems (explicit constants).** (S1): the mean and variance of the energy distribution of a launch
   vector (averaged and per realisation), with the numbers for Gaussian packets; a quantitative statement
   that the averaged output depends only on the spectral window (weight outside an interval; what that
   bounds). (S2): the output density of a smeared launch in terms of the two-point launches, and how the
   project's finite-time certificates extend to them (what must be recomputed, the cost, whether the
   existing data for δ_o is reusable through translation covariance). (S4): the two inequalities for
   Lipschitz detectors, and a precise version of the resonance statement if one can be proved.
2. **The test of the owner's hypothesis (sampled, labelled; two-dimensional patches of side ≥ 41, several
   sizes).** At the benchmark σ/J = 2.309: launches δ_o and Gaussian packets of width w ∈ {1, 2, 3, 4} at rest
   and with carrier momentum at the band centre; detectors: the sharp box B_10, a larger sharp box, a
   smooth detector of the same scale, the second moment. For each: the plateau and its dependence on the
   patch; the time after which the curve stays within 0.01 of its plateau; the energy distribution of the
   launch; and an energy-resolved length (for instance the per-energy decay of E|G(x,o;E+ib)|² or of the
   eigenfunction correlator, or the per-energy stopping radius of the sweep of REPORT51/52) across the band
   at this disorder. Say plainly which part of the difficulty the smearing removes and which it does not;
   separate the effect of the launch from the effect of the detector (all four combinations).
3. **The continuum family.** (S5): the scaling, the statement that an energy shift cancels in the channel, what
   is known about the limit (cite only what you have read; a literature note may appear as
   `LIT_continuum.md`); sampled curves along σ/J = Γ/w for Γ ∈ {0.5, 1, 2, 4} and w ∈ {2, 4, 8} in the scaled
   variables (time in units of w²/J, length in units of w): do they collapse, and how fast?
4. **Where proofs live (S6).** With the project's own explicit bounds (and `in-aw`): the set of energies at
   which a localisation-type bound with explicit constants holds at σ/J = 2.309 in two dimensions (if any:
   give the threshold energy, or prove that the project's current bounds give none); the weight that δ_o and
   the smeared launches put there; hence whether an all-time statement for a smeared launch at the benchmark
   disorder follows, with what error.
5. **A soft benchmark.** Propose, with reasons, one or two precise targets of the form (disorder, launch
   state, detector, accuracy, all times) that are operationally meaningful, that no current method can
   certify (north-star shaped), and for which the project has more leverage than for the escape of δ_o from
   B_10; say what each needs and give your odds.
6. **Verdict.** Answer the owner's question in three sentences.

## Rules specific to this brief
- Two-dimensional patches only; small systems only as labelled checks of code.
- Sampled and floating-point numbers are labelled, with sample counts and standard errors; they are evidence,
  never certificates.
- The owner knows wave packets, the kinetic limit, Lifshitz tails, the fractional-moment method and the
  white-noise continuum model; do not explain or survey them.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.

## Correction by the owner model (2026-12-05, after the brief was issued)
(S1) is wrong as written. σ² Σ_x |ψ(x)|⁴ is the variance over the disorder of the MEAN energy ⟨ψ, Hψ⟩. The width of
the energy distribution of ψ is governed by E⟨ψ, V²ψ⟩ = σ², whatever the shape of ψ: exactly,
E‖(H − c)ψ‖² = ‖(H_0 − c)ψ‖² + σ² for every real c, so the averaged spectral measure of ANY launch vector has
standard deviation at least σ. A smooth packet is therefore not a narrow energy filter at lattice-scale
disorder: the potential is rough on the lattice scale and repopulates the whole band. The owner model's probe
(sampled; `scratch55_probe/summary_L31_L41.txt`; 64 fields, open squares of side 31 and 41) gives, for Gaussian
packets at rest of width 1, 2, 3, mean energy −3.6, −3.9, −3.95 J and pooled standard deviation 2.2 J (σ = 2.309 J),
with 11 to 13 per cent of the weight in |E| < 2J against 47 per cent for δ_o; the plateau of the escape from B_10
moves with the patch for every launch (δ_o: 0.223(9) → 0.306(12); width 2 at rest: 0.110(4) → 0.135(4); width 2
at the band centre: 0.266(3) → 0.367(4)), roughly in proportion to the weight near the band centre; a smooth
detector shows the same; the approach in time has the same shape for all launches. Treat these as a lead to be
tested, on larger patches. Consequences for the targets: in target 1 prove the correct variance identity and
say what a state-independent launch can and cannot filter; add the energy-resolved object that the project
already computes, E[G(E+ib) ρ G(E+ib)*] (launch at energy E with resolution b), as the natural narrow-band
quantity, and in target 2 measure its patch sensitivity and stopping radius across the band; in target 3 note
that along σ/J = Γ/w the same identity gives a width σ = ΓJ/w, large against the packet's kinetic scale J/w² (the
ultraviolet tail of white noise): quantify the weight at high energies instead of assuming it absent.
