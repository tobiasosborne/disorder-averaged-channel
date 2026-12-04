# Plan A (Claude) — large-time theory of the Gaussian averaged channel and the road to the north star

> **Read with `SYNTHESIS.md`.** After comparison with Plan B (2026-12-04) three points here are revised: "fixed points" means the kernel of L in the dilation, not fixed points of Φ_t (the channel has none in Hilbert–Schmidt class); the Tauberian tail statement needs sign/monotonicity hypotheses and small s gives only the Abel/Cesàro limit; the odds for R5 drop from 40% to about 15%.

Written 2026-12-04, independently of Plan B (`PLAN_B_astra.md`). Status of every statement is marked:
**[T]** theorem or standard fact, **[D]** derivable here (sketch given, not written out), **[H]** standard physics
heuristic, **[C]** my conjecture, **[N]** number computed today (`scratch_A/tail_check.py`).

Decisions taken by the project owner (2026-12-04): Gaussian disorder only; disorder average taken analytically
wherever possible, sampling as fallback; preferred but not mandatory viewpoint: the channel itself at large t; target
picture: small-t expansion + large-t expansion + matched asymptotics.

Setting: H = −J A + σ diag(g) on Z², g iid N(0,1), J = 1, ε = J/σ. Φ_t(ρ) = E[U_t ρ U_t*].
P_esc(t; R) = 1 − Σ_{x∈Λ_R} K_{xx;00}(t). My default for the grid: variance-matched σ = W/√12 ∈ {0.289, 0.577, 1.155,
2.309, 4.619}, so the uniform-disorder atlas stays a usable guide; north star at σ = 2.309, R = 10.

---

## 1. Is the absence of large-t asymptotics weird?

Short answer: it is not an oversight, it is the problem.

- Large-t information is not absent from the literature. It exists as (i) Mott's resonant-pair argument for
  low-frequency response **[H]**, (ii) exact long-time results in 1D by the Berezinskii technique and in quasi-1D wires
  by supersymmetry (Khalaf–Ostrovsky: full diffusion-to-localisation crossover of the return probability) **[T, for
  those geometries]**, (iii) the self-consistent theory, where localisation is D(ω) ≃ −iωξ² **[H]**, (iv) rigorous
  dynamical localisation, which is a bound uniform in t **[T at strong disorder]**. The benchmark touched each (M12,
  M13, M11, M23, M22).
- What is absent is a **quantitative, controlled** large-t statement for the 2D lattice model at intermediate
  disorder, and any large-t statement **at the level of the channel**. Reason: the t = ∞ channel is non-zero exactly
  when H has eigenvectors (§2, F2). So the leading term of any large-t expansion *is* the localisation problem, and
  at σ ≈ 2.3 in 2D that problem has no small parameter: it is non-perturbative from the weak side (ξ ~ exp(c/σ²) is
  invisible to every order in σ) and resonances proliferate from the strong side (the leading strong-disorder loss
  2√π ε is 1.53 at σ = 2.31).
- Every exact formula on file (register CH-1 … CH-10) is an expansion around t = 0 or around large Laplace variable
  (Re p > 4dJ). None is an expansion around s = 0.

So the owner's instinct (go to the Laplace variable and look at s → 0) points at the right object. What has to be
faced is that the s → 0 behaviour is singular, and that one side of it is much harder than the other (F4).

---

## 2. The objects that carry large-t information

Notation: HS = Hilbert–Schmidt kernels on ℓ²(Z²); 𝔉 = L²(Gaussian measure) = Hermite Fock space; 𝓗 = HS ⊗ 𝔉;
(L F)(g) = [H_g, F(g)]; P_0 = projection onto constant functions of g.

**F1. Dilation and spectral measure [T, from CH-10 + spectral theorem].** L is self-adjoint on 𝓗 and
Φ_t = P_0 e^{−itL} P_0 on HS. Hence there is a positive operator-valued measure μ on ℝ, μ(ℝ) = 1, with

  Φ_t = ∫ e^{−itλ} dμ(λ),  R(s) := ∫_0^∞ e^{−st} Φ_t dt = ∫ dμ(λ)/(s + iλ)  (Re s > 0).

t ↦ Φ_t is an operator-valued positive-definite function (Bochner); R is an operator-valued Herglotz function. This
is the "Stieltjes" structure the owner asked about. Moments of μ are the Taylor coefficients of Φ_t at t = 0 (CH-1).

**F2. The fixed points are the conserved fields [D].** ker L = { g ↦ F(g) : [H_g, F(g)] = 0 a.s., E‖F‖²_HS < ∞ }:
square-integrable, disorder-measurable conserved operators (local integrals of motion in the literal sense). By the
mean ergodic theorem, Φ_∞ := μ({0}) = P_0 Π_{ker L} P_0 = strong limit of s R(s) and of Cesàro means of Φ_t. For
simple pure-point spectrum Φ_∞(ρ) = E Σ_n P_n ρ P_n (averaged pinching in the eigenbasis). Consequences:
Φ_∞ ≠ 0 ⇔ H has eigenvectors with positive probability; P_esc(∞; R) = 1 − Σ_{x∈Λ_R} Q(0,x), with
Q(0,x) = E Σ_n |ψ_n(0)|²|ψ_n(x)|² the eigenfunction correlator.
 ⟨1⟩1. e^{−itL} acts fibrewise as F(g) ↦ U_g F(g) U_g*, so LF = 0 iff F(g) commutes with H_g for a.e. g.
 ⟨1⟩2. von Neumann's ergodic theorem on 𝓗; compress with P_0.
 ⟨1⟩3. A Hilbert–Schmidt operator commuting with H_g is a combination of eigenprojections of the point spectrum.

**F3. Tauberian dictionary [T for the Abel/Cesàro statements; D for the rest].** For a bounded matrix element
f(t) with transform f̂(s):
 - plateau: s f̂(s) → f_∞ ⇔ Cesàro mean → f_∞ (pointwise convergence needs an extra slow-oscillation argument);
 - tail: f(t) − f_∞ ~ c ln^k(t)/t ⇔ f̂(s) − f_∞/s ~ (c/(k+1)) ln^{k+1}(1/s);
 - oscillatory tails t^{−1/2} cos(ωt + φ) ⇔ square-root branch points of f̂ at s = ±iω.
 In spectral terms: plateau = atom of μ at 0; tails = regularity of the continuous part of μ near 0 and its
 singularities elsewhere on the axis.

**F4. The asymmetry [T].** From finitely many moments of μ, or from Φ_t on any finite window [0, T], one gets a
rigorous **upper** bound on the atom μ_v({0}) (Fejér or Abel averages are ≥ the atom; Christoffel-function bounds),
i.e. a lower bound on the escape plateau. One can never get a **lower** bound on the atom this way: the atom can
always be smeared into a narrow continuous peak without changing finite data. This is why M24's convex relaxations
"admit complete escape at every order" and M22 has rigorous Abel floors but no ceilings. A ceiling on P_esc(∞)
requires an input of a different kind: a regularity bound on the continuous part of μ near zero, or a localisation
bound. Any plan that does not say where that input comes from is not a plan for a certificate.

**F5. For the return probability the Abel average is monotone [D].** With v = |0⟩⟨0|,
s ∫_0^∞ e^{−st} P_ret(t) dt = ∫∫ s²/(s² + (λ−λ′)²) dν(λ) dν(λ′) (ν the spectral measure of δ_0), increasing in s,
with limit the atom as s ↓ 0. For R > 0 there is no such monotonicity (checked: the box observable is an off-diagonal
element of μ).

---

## 3. Compositional laws the averaged channel does satisfy

| law | statement | what it buys | what it does not buy |
|---|---|---|---|
| Bochner positivity **[T]** | [Φ_{t_i − t_j}]_{ij} ≥ 0 for any times; e.g. ‖Φ_{t+s} − Φ_tΦ_s‖ ≤ ‖1 − Φ_tΦ_t*‖^{1/2} ‖1 − Φ_s*Φ_s‖^{1/2} | Certified constraints linking different times: the feasible set for interpolation (R2 below). Semigroup law holds exactly on the fixed-point space | No rate of approach; no lower bound on the atom (F4) |
| Memory-kernel (Nakajima–Zwanzig) equation **[T]** | ∂_tΦ_t = −iL_0Φ_t − ∫_0^t M(t−τ)Φ_τ dτ, M(τ) = σ² B* e^{−iτQLQ} B; Laplace: R(s) = [s + iL_0 + M̂(s)]^{-1}; M is again positive-definite, and so on (= CH-10) | The fixed-point condition in closed form: Φ_∞ ≠ 0 iff the zero-frequency "rate" M̂(0⁺) vanishes on the relevant sector, M̂(s) = sΞ + o(s). Ξ is a static polarisability (∼ ξ²). This is the channel-level statement of D(ω) ≃ −iωξ² | M̂(s) near 0 is as hard as the original problem; fixed-depth truncations give a non-zero rate (diffusion) |
| Scaling **[T]** | Φ_t(J, σ) = Φ_{λt}(J/λ, σ/λ) | t → ∞ at fixed ε is the same as σ, J → ∞ at unit time | nothing by itself |
| Convolution in the variance **[T]** | N(0, σ₁² + σ₂²) = N(0,σ₁²) * N(0,σ₂²): Φ^{σ²} obeys a heat equation in σ² over background potentials | Exact flow in disorder strength (M29's interpolation is a special case); a possible continuation method in σ | Infinite-dimensional; starts from the clean system, which has no fixed points |
| Site factorisation **[T]** | E = Π_x E_x and one-site averages of resolvent products are explicit (CH-6, CH-9) | Decoupling inequalities with explicit Gaussian constants; exact treatment of one site's resonance | Resummation over sites is the hard part |
| Strip transfer operator **[T in quasi-1D]** | In a strip of width M the two-resolvent average obeys an exact transfer recursion along the strip | Exact small-s analysis in 1D and narrow strips: the test bed | 2D needs M → ∞ |

On "channels are contractive, so fixed points can be approached": contractivity gives existence of the Cesàro limit
(F2). It gives no rate, and there is none of the usual kind: the spectrum of L is continuous down to zero, so the
approach is algebraic with logarithms (§4), not exponential. And whether the fixed-point space is non-trivial is not
decided by contractivity.

---

## 4. What the large-t expansion looks like

**Strong disorder: a hierarchy of resonances with separated time scales [H + D; partly N].**
A pair of sites at distance r is resonant with probability ∼ J_r/σ, J_r ∼ J ε^{r−1} (times entropy and logs), and then
oscillates at frequency 2J_r.

- Leading order, all t (from AM-4 by stationary phase) **[D]**:
  E L_0(t) = 4ε [ √π/2 − cos(2Jt + π/4)/(2√(Jt)) ] + O(ε² log). The approach to the first plateau is an oscillation
  at frequency 2J decaying like t^{−1/2}.
- **[N]** Check at σ = 20 and 40 (30,000 samples each, 9 × 9 box, t ≤ 400): the sampled loss follows the
  resonant-pair integral through every oscillation; the difference is (2 … 24) ε² and itself oscillates. At t = ∞
  the excess over 2√π ε is (6.0 ± 0.5) ε² at σ = 20 and (8.8 ± 1.4) ε² at σ = 40, where a pure ε² law would give the
  same number twice and the Gaussian flattening term alone gives −4. So the next order is positive, of size ≈ 10 ε²,
  and probably carries a factor log(1/ε), as expected from distance-2 pairs (E 1/|Δ| is log-divergent).
- Structure in time: at t ∼ 1/J_r the pairs at distance r are active, shorter ones have dephased to their plateau
  value, longer ones are frozen. In the variable log t / log(σ/J) the curve is a staircase whose step heights decay
  geometrically. This is matched asymptotics with **many layers**, one per resonance scale, not two regions.
- Summing the frozen pairs gives the late tail **[H]**: P(∞) − P(t) ∼ c ρ ξ^d ln^{d−1}(t)/t; in 2D, ln(t)/t, i.e.
  s f̂(s) = f_∞ + (c/2) s ln²(1/s). This is Mott's argument in the time domain. It is not new to the project: M22
  gives the same argument (and notes that oscillatory cancellation may lower the log power, and that Klein, Lenoble
  and Müller proved a rigorous upper bound of Mott type for the ac conductivity in the localisation regime). M22
  fitted 1/t, ln²(t)/t, ln(1+t)/t and log-normal tails to t = 16, 32, 64; at W = 8, R = 10 every form predicts
  0.13–0.24 at t = 256 against the observed 0.248 ± 0.008. So either t ≤ 64 is far from the asymptotic regime
  there, or the form is different. Both readings matter for §5.

**Intermediate disorder (σ ≈ 2.3) [C].** The staircase blurs into the continuous law, with f_∞ and c
non-perturbative numbers. On M22's evidence the asymptotic regime for R = 10 begins well beyond t = 64 (the box is
as large as the localisation length, so the particle first has to explore its localisation volume: a diffusive,
weak-localisation-like stage). Between t ≈ 2–4 (end of certified series) and t ≳ 10³ there is no small parameter,
and there may be an intermediate regime with its own law.

---

## 5. Matching: what is realistic

- **Strong disorder:** genuine matched asymptotics exists. Small parameter ε; inner problems are exact finite
  clusters averaged over finitely many Gaussians; overlap regions exist between consecutive layers
  (1/J_{r−1} ≪ t ≪ 1/J_r). The short-time series (CH-1/2) overlaps with the first layer. A uniformly valid composite
  to a given order in ε is a well-defined, provable target.
- **North-star regime:** there is no overlap in t between a certified small-t expansion and the asymptotic large-t
  form. What replaces matching **[my proposal]**: a *constrained interpolation*. The unknown is a positive-definite
  function (F1). Known: its moments (small t, certified), the form of its tail and the atom (large t), and whatever
  regularity near λ = 0 can be proved. The set of functions consistent with all of this is convex; its upper and lower
  envelopes at each t are computable by semidefinite programming (the machinery of M17/M18/M24, now with constraints
  at both ends). Where the envelope is wider than 0.01, sampling at a few intermediate times enters as extra
  constraints with their confidence intervals. This is "matched asymptotics with error bars": analytic ends,
  sampled middle only where needed, and the width of the envelope tells us exactly where it is needed.

---

## 6. Routes

Odds are my honest guesses of reaching (a) a controlled result at strong disorder, (b) a useful result at σ ≈ 2.3.

**R1. Resonance expansion of the fixed point and of the tail (analytic average).**
Idea: inclusion–exclusion over bond sets (as in IC-2) applied directly to Φ_∞ and to the Laplace transform, each
term an exact finite-cluster quantity integrated against finitely many Gaussians. This is "perturbation theory for
the fixed point" in a regular form: the expansion parameter is ε, and resonances are solved exactly inside each
cluster instead of appearing as divergent denominators.
First test (1 day): the ε² log(1/ε) and ε² coefficients of the return plateau from three-site clusters, against the
numbers above; then the box R = 1.
Error control: cluster terms bounded by (Cε)^{|S|} using localisation bounds at large σ; numerically, by order-to-order
differences.
Odds: (a) 85% for a theorem "uniform in t to order ε^{1+δ}", 60% for the next order; (b) 10% alone: needs clusters
of ≳ ξ² ≈ 50–100 sites.

**R2. Spectral-measure calculus: certified interpolation between the ends.**
Idea: §5. Needs the "other-side" input of F4: a bound on the continuous part of μ_v near 0, i.e. on the density of
small level differences weighted by eigenfunction overlaps. Precedent: Klein–Lenoble–Müller's
rigorous Mott-type bound, which combines Minami's estimate with localisation bounds (so it presupposes the
localisation regime). Proposed tool for explicit constants: integration by parts in the Gaussian variables
(Malliavin-type; the session's Theorem 5A already uses it for dephasing): ∂E_n/∂g_x = σ|ψ_n(x)|², so level
differences have explicit gradients. A weighted two-level estimate with explicit Gaussian constants is the lemma to
aim for **[C that a usable one exists; at intermediate disorder it will need R5's localisation input]**.
First test (2 days): the semidefinite program for R = 0 with moments to order ≈ 20 plus an assumed atom and assumed
density bound, to see how wide the envelope is at σ = 4.62 and 2.31. If it is hopeless even with generous
assumptions, drop the route.
Odds: (a) 70%; (b) 35% for a rigorous envelope narrower than 0.1, 10% for 0.01 without sampling constraints.

**R3. Zero-frequency memory kernel: self-consistent termination of the continued fraction (channel-level
self-consistent theory).**
Idea: CH-10 at fixed depth gives a rate; a terminator that encodes M̂(s) = sΞ makes the hierarchy capable of having a
fixed point. Solve for Ξ self-consistently; expand around that localised reference. This is the owner's fixed-point
idea in the one formulation where the reference already has the right fixed-point structure.
First test (2–3 days): 1D chain, where the exact answer is computable (R4): does the terminated hierarchy converge
to the exact plateau as depth increases, and how fast?
Error control: none a priori; empirical convergence in depth; R2's envelope as an external check.
Odds: (a) 60% for a convergent scheme at strong disorder; (b) 20% for 0.02-level accuracy at σ ≈ 2.3 (the
benchmark's cluster media with 16 sites failed there, M21).

**R4. Transfer-operator test bed (1D and strips).**
Idea: in 1D the two-energy Riccati (phase) transfer operator gives R(s) at small s deterministically. Use it to
(i) establish the exact large-t form and the Tauberian dictionary on a solvable case, (ii) validate R1–R3 against
exact numbers, (iii) see the diffusion-to-localisation crossover in narrow strips.
First test (2 days): Gaussian chain at σ = 1 and 3: plateau, tail exponent and log power, to 4 digits.
Odds: 90% as a test bed; it does not reach 2D.

**R5. Hybrid certificate for the north star (sampling fallback, analytic error control).**
Idea: the role of localisation theory is not to bound the answer (constants are far too poor at R = 10) but to
bound the **finite-volume error** of a computation in a box L ≫ R: |P(t) − P_L(t)| ≤ A e^{−μ(L−R)} uniformly in t.
A and μ come from a fractional-moment finite-volume criterion with explicit Gaussian constants (one-site density
bound 1/(σ√(2π)) gives the decoupling constants in closed form), verified by a certified computation. The finite-L
curve is sampled; the t → ∞ tail is controlled by R2's regularity lemma.
First test (3 days): redo M23's criterion for Gaussian disorder at σ = 4.62 and 2.31 with the best published
criterion, and report the box size at which it would close.
Odds: (b) 40% that a probabilistic certificate at 0.01 can be assembled with modest compute; this is the only route
I rate above one in three for the north star itself, and it is the least "analytic".

**R6. Large-t limit inside the stochastic-integral series (Zeno asymptotics).**
Idea: at fixed target time the leading Kurečić–Osborne channel is a Lindblad semigroup with dephasing rate
b = σ²t². As t → ∞ it is in the Zeno regime and converges to a t-independent classical random walk run for unit
time with rate 2J²/σ² per bond **[D, to be checked]**: the leading term has a fixed point, but its loss is
8ε², not 2√π ε: it misses the resonances, which live in the bridge-fluctuation orders. Question: do the correction
orders have t → ∞ limits, and can the series be resummed in 1/b?
First test (1 day): the Zeno limit of the leading term and of the first pair correction, against the strong-disorder
numbers above.
Odds: (a) 30% that it gives a usable large-t series; (b) 5%. Worth one day because it is the owner's own
representation and the answer is unknown.

Ranking for effort: R1 and R4 first (cheap, decisive, build the test bed), then R2 (the lemma decides whether a
certificate is possible), R5 in parallel once Gaussian references exist, R3 as the exploratory bet, R6 as a one-day
probe.

---

## 7. Staged programme

| stage | deliverable (falsifiable) | effort | publishable? | decision |
|---|---|---|---|---|
| 0a | Gaussian reference data on the variance-matched grid: P_esc with intervals for R ∈ {0, 3, 10}, t ≤ 1024, plus finite-box plateaux; hard cells to ± 0.003 | sampling worker, ≈ 10–30 CPU-h niced | no | — |
| 0b | Independent check of CH-8, CH-10, AM-1, AM-3, AM-4 (re-derivation + numerics on small systems); F1–F5 written out with proofs | 2 proof workers | no | stop and repair if any fails |
| 0c | 1D test bed (R4): exact plateau and tail for the Gaussian chain | 1 worker, days | minor | fixes the form of the tail |
| 1 | **Theorem S1:** sup_t \|E L_0(t) − 4ε C_1(Jt)\| ≤ C ε^{1+δ} for σ > σ_0, explicit constants; and the ε² log, ε² terms of the plateau (R1), checked against sampling | 1–2 weeks | yes: first uniform-in-time asymptotics of the averaged channel | go/no-go for R1 |
| 2 | Tail law in 2D at strong disorder: derive c ln(t)/t from the pair hierarchy, measure it at σ = 4.62 and 2.31; composite (matched) formula uniform in t at strong disorder | 1–2 weeks | yes, with stage 1 | if the measured tail at σ = 2.31 is not of this form, §4 is wrong at intermediate disorder |
| 3 | Breakdown map: order-n resonance expansion and terminated hierarchy (R3) versus references as σ goes 20 → 2.3; where each loses 0.01 | 1 week | part of a methods paper | decides whether any analytic scheme reaches σ ≈ 2.3 |
| 4 | Regularity lemma (R2) and the interpolation program: certified envelope for R = 0 at σ = 4.62, then R = 3 | 2–4 weeks, uncertain | yes if the lemma holds | if no lemma: certificates only via R5 |
| 5 | Ladder rung 4 analogue for Gaussian disorder: proof that P_esc(t; σ = 4.62, R = 3) ≤ 0.25 for all t | after 4 or via R5 | yes | — |
| 6 | North star: σ = 2.309, R = 10, all t, 0.01, probabilistic certificate (R5 + R2), analytic ends + sampled middle | months | yes | — |

First week: 0a, 0b, 0c in parallel (three workers), plus R1's first test and R6's one-day probe, which need nothing
else.

---

## 8. Risks and where the premises may be wrong

1. **A purely analytic large-t expansion at σ ≈ 2.3 probably does not exist in usable form.** There is no small
   parameter; I expect the analytic part to supply the *form* (atom + ln t/t tail + certified short time) and error
   control, and sampling to supply two or three numbers. If the owner needs sampling-free at the north star, the
   honest odds are below 10%.
2. **The fixed-point idea is right about the object and optimistic about the method.** The fixed points are the
   conserved fields (F2), and perturbing around them is regular only from the strong-disorder side (R1) or around a
   self-consistent localised reference (R3). From the weak side there is nothing to perturb around.
3. **The tail form is a heuristic, and the asymptotic regime may be out of reach.** Mott's argument is not a theorem
   in 2D, and M22's forecasts from t ≤ 64 failed at the north-star cell. If the tail only sets in at t ≳ 10³–10⁴, a
   large-t expansion says little about the curve where it is hardest (t = 30–1000), and the middle has to be carried
   by sampling.
4. **The regularity lemma may be false or useless.** Level differences of states living on the same sites can have
   vanishing gradient in every single g_x; the weighted density may only be bounded with constants growing in ξ.
5. **Unverified foundations.** Everything in the register is unchecked agent output; stage 0b comes first.
6. **Compute.** Stage 0a and R5 are the only compute-heavy items; both fit in niced single-thread runs of hours,
   not days, if the hard cells are limited to the eight that matter.
7. **The claimed 2D pure-point theorem** (register §9) would, if correct, guarantee Φ_∞ ≠ 0 at every σ; it gives no
   constants and does not shorten any stage.

## 9. References relied on

All from memory unless stated; none was looked up today.

- Kurečić, Osborne, Phys. Rev. A 107, 042213 (2023), arXiv:1809.04341 — in `refs/`, read.
- Session manuscripts (register CH-, AM-, IC-) — read, unverified.
- N. F. Mott, resonant pairs and σ(ω) ∝ ω² ln^{d+1}(1/ω) (Phil. Mag. 1968/1970) — from memory.
- Klein, Lenoble, Müller, "On Mott's formula for the ac-conductivity in the Anderson model" (2007) — as cited in
  M22's report; not re-read.
- V. L. Berezinskii, Sov. Phys. JETP 38, 620 (1974); A. A. Gogolin, long-time density correlations in 1D — from memory.
- Khalaf, Ostrovsky, arXiv:1707.03369 — in the database (ref 125), cited by the session.
- Vollhardt, Wölfle, Phys. Rev. B 22, 4666 (1980) — in the database.
- Aizenman, Molchanov (1993); Aizenman, Schenker, Friedrich, Hundertmark (2001), finite-volume criteria; Minami
  (1996) — in the database; constants not re-read.
- OpenAI manuscript of 23 Sept 2026 — in `refs/`, first four pages read; unverified claim.
- Padé/moment bounds for Stieltjes functions (Baker; Chebyshev–Markov–Stieltjes inequalities) — textbook, from memory.
