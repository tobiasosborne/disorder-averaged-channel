# Three results and three conjectures

5 December 2026. A selection by the owner model from the record (`dag.md`), made after reading two independent
nomination notes by the two models that wrote and refereed the reports
(`theory/large_t/NOMINATIONS_astra.md`, `theory/large_t/NOMINATIONS_sol.md`). The two notes chose the same three
results, in different orders. The conjectures are the owner model's formulation; none of them is a row of `dag.md`
in this form, and the nodes they extend are named. Notation: `h = J/σ`, `ℓ = log(1/h)`, `p_t(x)` the averaged
population at `x` at time `t` for a launch at the origin, `Π_xo` its plateau value, `Q_d` the population of the
half-plane (half-line) at distance `d`, a bar a uniform time average over `[0,T]`, `F` the distribution function of
the range (maximum minus minimum) of a standard Brownian bridge, `F(ξ) = 1 − Σ_{k≥1} 2(4k²ξ² − 1)e^{−2k²ξ²}`.

Every statement below marked accepted or checked was written by one model and refereed by the other; the status
certifies the argument of the source report. The literature searches behind the novelty statements were made
from search engines, abstracts and, where stated, full texts; absence from them is not proof of novelty. The
older Russian literature on one-dimensional localisation (Berezinskii, Gogolin, Prigodin–Samukhin) and Pendry's
original papers were not read.

## The three results

### 1. The far tail is built on the clock of a Brownian bridge: log T ∼ √d

The averaged probability of finding the particle beyond distance `d` rises to its final value on the time scale
`exp(const·√d)`, and the whole rise, as a function of `log(JT)/√d`, is the distribution of the range of a Brownian
bridge.

- **Chain, every disorder** (`ch-plateau`, `ch-profile`, `cx-ordinary`, `cx-onset`, `u-rate`, `u-separation`;
  accepted; the constant `cr-scale` checked). On ℤ, for each fixed `h > 0`: `Q_d(∞) ∼ c_h β_h^{d−1} d^{−2}` with
  explicit transfer-operator formulas for `c_h > 0` and `β_h = 2Mhλ_max < 1`, a rate strictly different from the
  Lyapunov rate; and `Q̄_d(T)/Q_d(∞) → F(ξ)` when `JT = exp(ξ s_h √d)`, `s_h = 2√((log Λ)''(0))`, with error at most
  `30 (d−1)^{−1/20000}` for `d` beyond an explicit onset. At the benchmark ratio `σ/J = 2.309` on the chain,
  `1.308636 < s_h < 1.308644`: half of the tail at distance `d` is in place at `log(JT) ≈ 1.601 √d`.
- **Square lattice, joint limit** (`w-window`, `w-crossing`, `m-joint`, `l-sqrt`; accepted). For `h → 0`, `d → ∞`,
  `2 ≤ d ≤ ℓ/100`: `Q_d(∞) ∼ √(3π/8) [2Mh K_0(h²)]^d /(ℓ d²)`, and `Q̄_d(T)/Q_d(∞) → F(√3 ξ/2)` when
  `log(JT)/(ℓ√d) → ξ`; the first crossing of the fraction `f` is at `log(JT) ≈ (2F^{−1}(f)/√3) ℓ √d` (1.41276 at
  one half).
- **Every dimension D ≥ 3** (`cw-window`, `cw-chart`, `cw-proportional`; accepted): the same profile for the
  half-space and for the cube, through `d ≤ ℓ/(1000 H_0²)`, `H_0 = 100(2D+1)`.
- **Strips of every fixed width, every disorder** (`q-crossing`, `ts-crossing`; accepted):
  `log log(JT_f(d)) / log d → 1/2`; the scale and the profile are not proved there.

*Why it was not expected.* The time law known for localised systems is the linear one, `log t ∼ distance`, of a
resonant pair. The averaged tail is not carried by typical pairs. It is carried by rare configurations in which
the logarithm of the amplitude performs a driftless bridge from the launch site to the detector; the bridge
gives the factor `d^{−3/2}` at fixed energy (a further `d^{−1/2}` comes from the energy integral), and the time to
resolve such a configuration is the exponential of the range of the bridge, of order `√d`.

*What is in the literature.* Rare multi-resonant chains with of order `√L` resonant sites are Pendry's necklace
states (1987; abstract and secondary sources). The fixed-energy factor `r^{−3/2} e^{−r/4ξ}` is classical
(Gogolin; Ivanov–Skvortsov–Ostrovsky–Fominov 2012, arXiv:1111.0339, read in part). In Ivanov–Ostrovsky–Skvortsov
(2009, arXiv:0901.1914, full text read; `theory/large_t/LIT4_verify.md`) the Mott scale of the density-of-states
correlator of a localised wire is linear, `L_M = 2ξ ln(Δ_ξ/ω)`, with an error-function profile of width `√L_M`; a
second scale `x ∼ ξ ln²(Δ_ξ/ω)` appears there only as a change of behaviour in the far tail, of which the authors
write that "the physical origin of these super-Mott scales still remains to be clarified". That scale is
`log(1/ω) ∼ √x`, the scale of result 1; whether the bridge mechanism is its origin is a question the owner model
raises and has not examined. Not found: the limit law itself (the bridge-range distribution,
with parameter-free ratios of quantiles), any time-domain form, the `d^{−2}` equivalent with its constant on a
lattice at fixed disorder, or anything of the kind in two or more dimensions (`LIT4_timelaw.md`, `LIT_necklace.md`,
`LIT_logtime.md`, `LIT3_chain.md`).

*Weakest points.* On the plane the theorem lives where disorder grows with distance (`d ≤ ℓ/100`); its effective
forms need `h ≤ exp[−exp(10000)]` or `log ℓ ≥ 10^{310}`. On the chain the onset distance is astronomical. The chain
proof went through two referee readings and a supplemental one that found two false auxiliary statements
(corrected). The sampled two-dimensional data (`n-exp1`, `n-exp2`, up to `σ/J = 24`) do not show the bridge profile
at the distances reached.

### 2. The averaged populations converge without any time average, at every disorder

For every `J, σ > 0` and every pair of sites, the disorder-averaged signed measure of energy gaps seen by the
landing `o → x` is `Π_xo δ_0 + ψ_xo(g) dg` with `ψ_xo ∈ L¹`. Hence `p_t(x) → Π_xo` as `t → ∞`, and the escape from every
finite set converges, with no time average and no assumption on the spectral type
(`p-gap-measure`, `p-pointwise`; accepted). The same holds on every bounded-degree graph (`cu-gap`,
`cu-pointwise`; accepted), for every unit launch packet and every compact detector (`wp-plateau`; accepted),
and for every density wave in the Cesàro and Abel senses with a positive gap law (`df-gap`; accepted). A rate is
proved for `σ/J ≥ 11.85` only (`p-rate`; accepted; the exponent is `1/[64(100·32⁷ + 10)]`).

*Why it was not expected.* For one field the population at a site does not converge unless the spectrum is
suitably regular; Wiener's theorem and RAGE give time averages only. Convergence in ordinary time needs the
distribution of the *differences* of eigenvalues, weighted by two eigenfunctions, to have no singular part away
from zero, and both factors live in the same field. The proof varies two potentials at once and bounds,
uniformly in the volume, the weight of pairs of states whose local intensity profiles are nearly proportional.
It settles that the benchmark curve of the north star has an endpoint at `σ/J = 2.309`, which was not known to
this project before; it says nothing about its value.

*What is in the literature.* Wiener, RAGE (time averages). Bellissard–Hislop 2007 (Theorem 1, read): analyticity of
multi-energy correlations away from coincident energies, in a strong-disorder domain. Minami 1996 and
Bellissard–Hislop–Stolz 2007 (abstracts): level counts. Khalaf–Ostrovsky 2017 (abstract): saturation of the
return probability in wires, in physics. Not found: absolute continuity of the averaged gap measure down to
arbitrarily small non-zero gaps at arbitrary disorder, or the convergence statement (`LIT3_pointwise.md`,
`LIT4_structure.md`).

*Weakest points.* No rate at the benchmark. REVIEW15 repaired the two-variable change of variables (the count of
preimages). The exact finite checks test identities, not the uniform passage to infinite volume.

### 3. The long-time channel, in diamond norm: dephasing plus four bond measurements

For `0 < h ≤ 2^{−64}` on the square lattice (and on every finite open patch), the plateau channel is within
`D(h) = o(h)`, in diamond norm, of

    (1 − 4√π h) · (measure the position)  +  √π h · Σ over the four perfect matchings (measure each bond of the
                                              matching in its symmetric/antisymmetric basis),

and its diamond distance from pure position dephasing is `4√π h + O(D(h))`, attained to leading order by a
site input (`d-plateau`, `d-four-site`, `d-structure`; accepted). The plateau channel is entanglement-breaking
wherever the mass is conserved (`d-structure`).

*Why it was not obtainable by the evident route.* That nearest-neighbour resonances occur with probability of
order `J/σ` is the oldest heuristic of the subject. It gives a number for one bond. It does not give the map on
coherences, nor a bound that holds for inputs entangled with an arbitrary reference, on an infinite lattice;
a covariant channel can be small in every Fourier fibre and at diamond distance 2 (`fb-diamond`, accepted).
This is the one result of the project that is a statement about the channel as a channel.

*What is in the literature.* Kropf–Gneiting–Buchleitner 2016 (read in part): ensembles of Hamiltonians as
decoherence, for commuting disorder; Wobst et al. 2003 (abstract): perturbative participation numbers;
Imbrie; Johri–Bhatt (resonance counting). Not found: the coefficient `√π`, the matching representation, or any
diamond-norm statement for static disorder (`LIT3_channel.md`, `LIT4_structure.md`).

*Weakest points.* `h ≤ 2^{−64}`; the certified `D(h) ≤ h/100` starts at `h ≤ 2^{−512}`. The control of the four-site
remainder on the infinite lattice is the part no finite check can test.

### Next in line

- **Exact sampling on the infinite lattice, and why the plateau is different** (`cp-balls`, `cp-sampler`,
  `cp-plateau`; accepted). At every positive clock rate a landing site can be drawn exactly from the
  infinite-lattice law with finitely many queries of the field, at every disorder. At zero rate no algorithm
  that reads finitely many values of an already drawn field can reproduce the plateau weight of a finite
  detector whose mean weight is positive: after every finite reveal the conditional essential infimum of that weight is zero.
- **One exact rate on the plane at every positive clock width** (`a-abel-rate`, `a-width`, `js-enclosure`;
  accepted): the spatial rate of the Abel-averaged half-plane population exists at every disorder and equals
  the minimum over the energy of the fixed-energy rates.
- **Anderson's logarithm made exact** (`s-distance`, `s-coefficient`, `l-volume`; accepted): the mechanism is
  Anderson's (1958) and Schenker's (2015); the project's contribution beyond it is result 1.
- **Certified finite-time curves at the benchmark** (`fc-curve`, `fb-enclosure`, `df-grid`; checked): the escape
  to within 0.01 through `Jt = 4.700`; `sup_k |g_t(k)|² < 0.01` on `71/32 ≤ J|t| ≤ 27/8`.

## The three conjectures

They are meant as one picture in three parts: where the averaged particle ends up (A), how long the far tail
takes to form (B), and how the rest settles (C). Each is false if a stated test comes out the other way. The odds
are subjective; the two nomination notes gave odds for neighbouring formulations, quoted where they apply.

### A. One number governs the tail, at every disorder

*For every `σ > 0` on the Gaussian square lattice: (i) no mass is lost, `Σ_x Π_xo = 1`; (ii) the plateau tail has an
exponential rate, `r(h) = lim −d^{−1} log Q_d(∞) > 0`; (iii) this rate is the long-clock limit of the Abel rate,
`r(h) = lim_{η↓0} lim_{d→∞} −d^{−1} log Q_d^A(η)`, and so is the minimum over the energy of a fixed-energy rate of the
averaged squared resolvent.*

Clause (i) is equivalent to almost sure pure point spectrum (`cu-pointwise`: `Σ_x Π_xo = E⟨o, P_pp o⟩`), the
two-dimensional localisation problem (Abrahams, Anderson, Licciardello, Ramakrishnan 1979), and is not new. A preprint of 23 September 2026 (author given as "OpenAI"; full text
read for scope, proof not assessed, no public referee assessment found; `LIT4_verify.md`) claims pure point
spectrum on the square lattice at every disorder for the uniform distribution only; it states that it asserts
neither exponential decay of eigenfunctions nor dynamical localisation, and it does not cover Gaussian disorder.
Clauses (ii) and (iii) are the new content: the exponentially small averaged tail, which is carried by rare
resonant configurations and decays more slowly than the typical eigenfunction (`u-separation` on the chain;
Macera 2023), is nevertheless computed by a resolvent at one optimal energy.

*Grounds.* The right-hand side exists at every disorder and every width (`a-abel-rate`). Equality holds on every
strip of finite width at every disorder (`q-rate`) and on the chain (`u-rate`). On the plane the three numbers lie
in an interval of width `< 50 log ℓ/ℓ` for `ℓ ≥ 10⁷` (`js-enclosure`). The reports' own conjectures are
`r-conjecture`, `w-conjectures`, `a-conjecture`, `y-conjecture` (for `h ≤ e^{−6}`).
*Against.* The exchange of limits fails in an abstract example (`a-obstruction`); pairs with splitting
exponentially small in `d` are invisible at every fixed width (`r-gap`).
*Test.* The paired-residue criterion of `r-gap` at one disorder, under the plateau-weighted law of `r-variational`:
a certified positive separation of exponents refutes (iii).
*Odds.* (ii) and (iii) for `h ≤ e^{−6}`: 60% (sol), mine 55%. All three clauses at every disorder: 55% (astra),
mine 45%.

### B. The bridge clock is universal: the plane at fixed disorder

*For each fixed disorder in the localised regime of the plane there is one number `s₂(h) > 0` with
`log(JT_f(d)) / √d → s₂(h) F^{−1}(f)` for every `0 < f < 1`, where `T_f(d)` is the first time at which the fraction `f` of the
tail at distance `d` is in place. In particular `log T_{3/4} / log T_{1/4} → F^{−1}(3/4)/F^{−1}(1/4) = 1.3465`, with no free
parameter.*

*Grounds.* Result 1: the plane in the joint limit, the chain at every disorder, every strip at the level of the
exponent. *Against.* In two dimensions the number of competing paths grows with the distance, and the
fluctuations of the logarithm of the density of a localised packet are reported on the scale `d^{1/3}` of the
directed polymer (Mu–Gong–Lemarié 2024, abstract): a clock `exp(c d^{1/3})` is the serious competitor, and the
resonant-pair clock `log t ∼ d` another. The sampled data of `n-exp2` do not show the bridge profile.
*Test.* At one strong disorder (`σ/J = 24`, or `h = e^{−6}`), the three quartile crossings on nested patches with
sampling weighted towards the plateau: one scale must fit all three, and the ratio above must appear.
*Odds.* 40% (both notes, and mine). A refutation in favour of `d^{1/3}` would be as informative as a proof.

### C. The approach to the plateau is Mott's law in the time domain

*In two dimensions, at every disorder at which the particle is localised, and at the benchmark in particular:
the density of the escape gap measure of a fixed square has a logarithmic singularity at zero gap and nothing
worse, `ψ_R(g) = c_R log(1/|g|) + w(g)` with `w ∈ W^{1,1}` and `c_R ≠ 0`. Consequently*

    P_R(t) = P_R(∞) + π c_R/(σt) + o(1/t),      P̄_R(T) = P_R(∞) + π c_R log(σT)/(σT) + O(1/T).

*In dimension `D` the singularity is `log^{D−1}(1/|g|)` and the correction `log^{D−2}(σt)/(σt)`; on the chain the density is
regular at zero and the approach is faster than `1/t`.*

*Grounds.* The density exists and is integrable at every disorder (result 2); the conditional law is proved
(`p-moments`); the conjecture is `p-open` (a), (b) made dimensional. Mott's resonant pairs at distance
`∼ ξ log(1/g)` give the factor `log^{D−1}`: Mott's conductivity `ω² log^{D+1}(1/ω)` with the rigorous bound of
Klein–Lenoble–Müller (2007, abstract), and the `ln^{D−1}(δ_ξ/ω)` enhancement of the two-eigenfunction correlation
of Cuevas–Kravtsov (2007, Eq. 28, read). In wires the approach is a higher power (Khalaf–Ostrovsky 2017,
abstract), consistent with the last sentence. No time-domain form of Mott's law was found
(`LIT3_pointwise.md`). *Against.* The author of the report gave the strict form 20%; other singularities at
zero are not excluded; nearly identical intensity profiles at small gaps are where the proof of result 2
loses its grip (`f-target`). The sampled benchmark curves (`wp-numerics`) show a slow approach with no
established time of permanent 0.01 accuracy through `Jt = 8192`, on patches whose plateau still moves with
the side.
*What it would give.* The north star as a finite computation: with an effective form, the certified curve up
to a time of order `100π|c_R|/σ` together with the tail bound encloses the curve at all times, and the
plateau with it. A weaker form suffices for that: an effective Hölder modulus in `L¹` of the gap density
(70%, sol), or the volume-independent bound of `f-target` (65%, astra).
*Test.* The absolute pair weight in dyadic gap bins on nested squares, the volume refined at each gap before
any fit: growth like `δ log(1/δ)` supports the law; a lower bound of order `1/|log δ|` refutes every power.
*Odds.* The logarithmic form with `c_R ≠ 0`: mine 30%. A power-law approach of some exponent at the benchmark: 70%.

### Two further conjectures, not selected

- **The coherent beam dies uniformly** (`fb-open`): `sup_k |g_t(k)| → 0` at every disorder; proved, with an
  exponential rate, for `σ/J > 4√(π/2) ≈ 5.0133` (`fb-strong`). 85% (both notes). Likely true and less ambitious; with an
  effective rate it would give the first curve of the channel certified at all times at the benchmark.
- **Sudden death of the quantum capacity** (`qa-open`, `qc-open`): at strong disorder the channel from one bond
  to the whole plane becomes antidegradable after a finite time, while its two-way assisted capacity stays
  positive at every finite time (`qc-distillable`). 45% (both notes).
