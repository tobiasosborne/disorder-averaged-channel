# Referee report on REPORT58 (round 1)

- Report refereed: `theory/large_t/REPORT58.md` (853 lines), "A lower bound on escape in a magnetic field", rung 2.
- Round: 1 of at most 2.
- Author model: gpt-6.3-astra (maximum effort). Referee model: Claude Fable 5.2.
- Referee scratch: `theory/large_t/review58_scratch/` (a copy of the author's scratch is in `author_copy/`; the
  author's `scratch58/` was not touched and is byte-identical to that copy after my rerun).
- Files of the record (`nodes/`, `dag.md`, `paper/`, `reviews/`) and `REPORT58.md` were not edited. No status
  changes by this report; it only says what may be changed.
- REPORT57, REPORT59 and REPORT60 were not used as support for any step. REPORT58 does not rest on them:
  the one mention of REPORT57 (§1, "suggested the choice of invariant") is an attribution, not a premise.

## 0. Executive finding

I found no error in REPORT58 and no step that needs repair. Every statement marked PROVED was checked step
by step, every constant and threshold was recomputed, the four proof scripts were rerun (output identical to
the saved `checks.txt`) and cross-checked by independent programs, and the cited preprint was fetched and
compared with what the report quotes.

The main theorem is correct: on the infinite plane at flux `α = ±1/3`, for every `0 < σ/J ≤ .206`,
`P_R(∞) ≥ 3/(35000·max(R,R_*)²)` with `R_* = 55000` (through `.201`) or `3000000` (above), so a power-law
upper bound `C R^{-a}` on the plateau escape forces `a ≤ 2`. The lower bound counts any missing atomic mass
as escape; the report says so and does not claim continuous spectrum.

What limits the verdict:

1. **§12B cannot be accepted.** It is conditional on Theorem 1.1 of an unpublished preprint (Becker–Yang,
   arXiv:2609.25000v1, 21 September 2026) whose abstract says that the first version of the construction in
   its Section 2.3 was generated using ChatGPT 6, and whose proof neither the author nor I audited. The preprint exists and says what the report
   quotes. The conditional statement is clearly separated, and nothing in §§1–11 depends on it. It is to be
   recorded as `draft` (conditional).
2. **The certificate of §3 is computer-assisted.** Two of the four programs (`branch.py`, `constants.py`)
   I recomputed rigorously and independently from the text (interval and rational arithmetic). For the other
   two (`finer.py`, `overflow.py`) I read the source line by line, confirmed that all decisive arithmetic is
   Python integer / `Fraction` / NumPy `int64` with overflow assertions and outward rounding, tested the
   enclosures against high-precision integrals at random points of 120 random cells (no violation), and
   recomputed in floating point what they bound (floating supremum below every certified entry). I did not
   write a second rigorous implementation of those two enclosures.
3. **One published external input**: the Ten Martini theorem (Avila–Jitomirskaya), used only for the
   existence of an internal gap at irrational flux in 4B. It is used exactly as published.
4. §11C and the odds are opinions; the rung-3 target of §12 is a conjecture. Neither is a result.

A second round is not needed.

## 1. Verdict table

One row per numbered result of the report's summary, split where the parts differ.

| # | Statement (summary item) | Where proved | Verdict |
|---|---|---|---|
| 1a | `α = ±1/3`, every `0 < λ ≤ .206`, every integer `R ≥ 0`, `N ≥ R_*`: `P_R(∞) ≥ 3/(35000 max(R,R_*)²)` and `Σ_{R≤N}(2R+1)P_R(∞) ≥ (3+6 log((N+1)/R_*))/35000`; `R_* = 55000` for `λ ≤ .201`, `3000000` for `.201 < λ ≤ .206`; hence `a ≤ 2`; each of three disjoint windows contributes; escape includes missing atomic mass | §§3, 4, 5, 6 | **CORRECT** (computer-assisted in §3; see limit 2 above) |
| 1b | `10⁻⁴` floor for `1 ≤ R ≤ 1/(375λ)`; bound on `P_0(∞)` | 10B | **CORRECT** |
| 1c | Gap estimate, correlator outside the windows, strict escape ceilings; strip data `(ε,w) = (.003,.002)` through `.201` and `(.00005,.00005)` through `.206` at the cut `−(1+√3)/2` | §§2, 3C, 10A | **CORRECT** |
| 1d | "All proof arithmetic integer and rational; rerun with `run.sh`" | 11A | **CORRECT** (rerun, output identical; arithmetic types confirmed in the source) |
| 2a | A bounded interval with exponentially decaying mean projection and nonzero marker gives `D_R(I) ≥ 1/(35000R²)` above the onset `R_0(C,w)` | 5A, 5B, 6A step 5 | **CORRECT** |
| 2b | Finite energy partition: (6.1) with `c_0 = 1/3125000` | 6A steps 1–4 | **CORRECT** |
| 2c | Time windows (7.1), (7.2); ordinary and Abel means of `m_2` at least `(c/12) log(JT/(L_w R_*⁶))` and that divided by `e−1`, `c = 3c_0` at one third | 7A | **CORRECT** |
| 2d | `m_2(t) → ∞` at individual times; evaluable bound (8.5); logarithmic growth outside sets of explicit measure (8.4) | 8A, 8B | **CORRECT** |
| 2e | A uniform logarithmic rate at all large times is open | 8B | correctly stated as **open** |
| 3a | Every flux, every `λ > 0`: instantaneous convergence against compact tests on trace-class inputs to the averaged atomic pinching `Ψ` | 8A, 8C | **CORRECT** |
| 3b | Trace-norm convergence on every input ⇔ full mass ⇔ `P_pp = 1` a.s. ⇔ `Ψ` trace preserving; in the defect case weak trace-class convergence fails at the site launch | 8C | **CORRECT** |
| 3c | Band projections, their decay, markers and density of states do not decide the mass alternative and cannot improve the exponent two | 9A | **CORRECT**, as a statement about auxiliary operators outside the model family (the report says this) |
| 3d | Full mass and any positive lower bound on the decay exponent are open for this Hamiltonian | 9A, 10A | correctly stated as **open** |
| 4a | Every reduced `p/q`, `q ≥ 3`, has an internal clean gap; at any cut with `m` bands below, `p·𝔠 ≡ m (mod q)`, so `𝔠 ≠ 0` | 4B steps 1–2 | **CORRECT** |
| 4b | Irrational flux: every internal clean gap has `𝔠 ≠ 0` (proved); internal gaps exist (Ten Martini, published input) | 4B step 3 | **CORRECT** given the published input |
| 4c | Half-width `δ ≤ 2`: `λ ≤ λ_g(δ) = .9δ/√(2 log(10000/δ^{4/3}))` suffices; escape bound with factor two | 2A, 4B, 6B | **CORRECT** |
| 4d | Explicit small-field gap; every gap closes as the field tends to zero | 4C | **CORRECT** |
| 4e | No conclusion at flux `0` and `1/2` | 4B step 1 | **CORRECT** (the marker of any decaying real projection vanishes there) |
| 4f | Recommendation `(1/3, .2)` | 11C | opinion, **not a result** |
| 5a | REFUTED: for a wall site launch the signed mean drift parallel to the wall vanishes at every time, flux and disorder | 12A | **CORRECT** (the refutation is correct) |
| 5b | Coherent-input drift (rung-3 target) | §12 | **conjecture**, not refereed as a result |
| 5c | Conditional implication from the Becker–Yang preprint (absolutely continuous edge spectrum in the strip; positive continuous mass for a wall launch) | 12B | **NOT PROVED** for the record: conditional on an unpublished, unaudited preprint. The reduction to its hypotheses was read and no error found. Record as `draft` (conditional) |

No row is FALSE and no row is CORRECT AFTER REPAIR.

## 2. Detailed audit

"Re-derived" means I redid the inequality or identity myself; "recomputed" means with an independent program
(§4 below). Step labels are the report's.

### §1A (spectral facts in the presence of the field) — correct

- ⟨1⟩1 Core, strong resolvent convergence of open restrictions and in coupling/flux, convergence of projection
  entries at a cut without atom: standard and correctly argued.
- ⟨1⟩2 `‖ω_xy‖_TV ≤ 1`; ordinary and Abel kernels tend boundedly to the indicator of equal energies; the
  formulas for `Π_xo`, `P_R(∞)`, `Σ_x Π_xo = 𝒯(P_pp)` and the definition, positivity and additivity of
  `D_R(I)`: re-derived.
- ⟨1⟩3 Schur form `G_yy = 1/(λ v_y − ζ)`, `Im ζ ≥ Im z`, off-diagonal entries with the same denominator and a
  numerator independent of `v_y`; `E_{v_y} μ_y(I) ≤ M|I|/λ`, also for a null set depending on the other
  potentials: re-derived.
- ⟨1⟩4 The shifts `|x⟩ ↦ e^{iφ a_1 x_2}|x+a⟩` commute with `A_φ` in the stated gauge (re-derived on both bond
  types); trace per site, cyclicity, mass transport: correct.

### §2A (gap estimate (2.1) at any flux) — correct

- ⟨1⟩1 (2.2): Jensen lower bound `E f ≥ (1+|z'|²)^{-s/2}`, the two normalising inequalities, the substitution
  `|v| = A' + x/A'`, and the layer-cake bound `(2(j/e)^j)^s Γ(1+j)^{1−s}/(1−s)`. Recomputed: `2.550 ≤ 2.56`
  (`j = s`) and `3.279 ≤ 3.32` (`j = 1+s`).
- ⟨1⟩2 (2.3): the folded weight changes the hopping by `(cosh k − 1)K_0 + sinh k·B_r`, `B_r` a unitary
  conjugate of `K_0/i`; cost `D_0(e^k − 1)`; factorisation gives the conjugated resolvent norm `≤ 1/g`; Hölder
  with exponents `2/s`, `2/(2−s)` and `Σ_n e^{-a|n|} ≤ 1+2/a` give the factor `(1+2/(k−w/s))^{2−s}`. Re-derived.
- ⟨1⟩3 The identity `G = G_c − G_c D G` on a column, the truncated weight
  `min(|x−y|,n) ≤ |x−a'| + min(|a'−y|,n)`, a priori finiteness at fixed height, absorption: correct. No
  independence of `G_c` from the residual is used; (2.4) is the only probabilistic input.
- ⟨1⟩4 `g ≥ .1δ − 4k/(1−k) > .0412δ`; `K_c ≤ (25/δ)^{2/3}(158.42/δ)^{4/3} < 7330 δ^{-2}`;
  `A' = .9δ/λ ≥ √(2 log(10000/δ^{4/3})) ≥ 4.07 ≥ 23/8`; bracket `< 4(A')^{s−1}`;
  `b_* ≤ .53 δ^{2/3} e^{-A'²/2}` and `e^{-A'²/2} ≤ δ^{4/3}/10000`, so `K_c b_* < .424`; `B = 16000/δ²`.
  All re-derived.

### §2B (conversion to spectral statements) — correct

- ⟨1⟩1 (2.5): `|G| ≤ |η|^{s−1}|G|^s` on `|η| ≤ 1` gives `(1/(πs))B`; on `|η| ≥ 1` the off-diagonal entries are
  those of `G − (λV − z)^{-1}`, conjugated norm `≤ 8e^{.1}/η²`, contributing `8e^{.1}/π < 2.82 < 4`. Re-derived.
- ⟨1⟩2 Pure point type. ⟨2⟩1: `Re√(−iζ)` is positive harmonic and `≥ |ζ|^{1/2}/√2`; Poisson minorant on the
  half-plane above height `η`; `f(2i) ≤ 2` from `‖b_y‖ ≤ 2`; bound `2√2 π(b²+4)`. ⟨2⟩2: Fatou with
  `‖G_{·y}‖^s ≤ Σ_x |G_xy|^s`; boundedness of `‖w_y‖` on a subsequence, monotone and dominated convergence;
  the exceptional energy set depends only on the exterior. ⟨2⟩3: the set where `∫|a−E|^{-2}dμ < ∞` is
  `μ`-null (covering argument); at `λ v_y = ζ(E)` the limit vector solves the eigenvalue equation. Re-derived
  in full.
- ⟨1⟩3 Simplicity at every `λ > 0` and every flux (cyclic subspace independent of `v_y`, fixed restriction on
  the complement, spectral averaging of its countable eigenvalue set). Correct. The measurable enumeration of
  atoms through rational quantiles is standard; read, no independent write-up.
- ⟨1⟩4 (2.6): density `ρ(ζ(E)/λ)/λ` (re-derived from `μ_y({E}) = 1/ζ'(E)`); `e^{-a²/2}(1+a²)^{s/2} ≤ 1`;
  Fatou. Correct.

### §3A–3C (the certificate at `α = ±1/3`) — correct, computer-assisted

- 3A ⟨1⟩1. `det(E − K_f) = E³ − 6E + 2cos k_1 + 2cos 3k_2` (recomputed to `1e−14`); bands; `Δ`, `L_0`;
  `p(K_0) = −Σ_j (T_{3e_j} + T_{−3e_j})` (recomputed on a 9×9 torus, error `5e−15`; a check of the identity);
  factorisation `4 − p(E) = (1+√3−E)((E−γ)²−Δ²)` (re-derived); (3.1). Column norm: interval value
  `0.757897 < .76`; `∫(L_0+S_0)^{-2} = 0.0540779`, root `0.23255 < .27`. Clean Fermi projection bound
  `5e^{-.1|x−y|}`: correct.
- 3A ⟨1⟩2. `.182 (b/Δ)² = 0.149714 > a = .149`. The square completion
  `a|f_y+f_x|² + c|f_y|² ≥ (ac/(a+c))|f_x|²` and the two-stage transfer were re-derived; each bond and each
  site term is used once (the two stages use low–low and low–high bonds respectively). Relative bound with
  `q_0 = r_* b/Δ`. `|D_{z_0}| = (λ|v_{z_0}| − r_*√(b²+R'))_+` at every site, because `R'_{z_0}` is decided as if
  `z_0` were high and `λ A_0 ≤ r_* b`.
- 3A ⟨1⟩3. `A' ≥ A_0`, `(A')²/2 ≥ A_0²/2 + R'/.08`; coefficient `.2^s M e^{-A_0²/2}·bracket(A_0) = 0.0052632
  < .00531`; `r_*^s ≤ r_*` since `r_* ≥ 1`. The tilted one-site law (3.3) is the Möbius form of a rank-one
  perturbation; correct for entries away from the varying site too. ⟨2⟩1: I checked monotonicity of
  `e^{-R'/.08}` in every `|v_x|` case by case (first, second and third shell; a site becoming high only removes
  terms or raises a count; `L_m(U)` increases in `U` and decreases in `m`). The domination argument needs no
  independence under the tilted law: the conditional tail bound holds given all other variables, hence given
  fewer.
- 3A ⟨1⟩4. Geometry of the east direction and the three tests re-derived from the definition of `m_y`.
  Opposite directions have disjoint variables given the four flags, so Cauchy–Schwarz between the two pairs
  gives the product of `(E f_j²)^{1/2}`; the first low site is integrated before squaring. Recomputed
  independently from the text (`ref_branch.py`, interval arithmetic): `√(E f²) = 0.314721, 0.332324,
  0.332324, 0.354097` (author: `.3147407, .3323444, .3323444, .3541186`); sum over the sixteen flag patterns
  `0.0261315` (author `.0261366`, claimed `< .02614`). `K_c b_* ≤ .930, .966` for the two rows.
- 3B. The reduction to a real numerator root or slope and a real pole is valid (a tail inequality is linear in
  the unnormalised density; both factors are positive mixtures of real ones). `finer.py`: cells, the signed
  cube-root primitive, Gaussian Taylor enclosure (161 terms, remainder twice the next term, argument `≤ 33`),
  numerator extrema, far-pole row `a' ≥ 16`, tail allowance `10⁻⁶`, the test `(100−p)O_+ ≤ p I_−` on every
  pair of cells, and the overflow assertions were read. The program tests the inequality the text needs:
  `I_−` is a lower bound of the inside integral over cells wholly inside, `O_+` an upper bound of everything
  else plus the tail. Spot test of the enclosures (`ref_enclosure_test.py`): 120 random cells, random interior
  parameters, no violation; `I_−/true ∈ [0.939, 0.995]`, `O_+/true ∈ [1.015, 1.263]`. Floating recomputation
  of the suprema (`ref_tails.py`, decides nothing): `91.3, 87.6, 83.4, 78.9, 74.0, 69.0, 63.8, 58.6, 53.1,
  47.9, 42.6, 37.3, 32.3, 27.7, 23.3, 19.2, 15.4, 12.2, 9.4, 7.06` percent, each below the certified
  `93, 89, 85, 80, 76, 71, 66, 61, 55, 50, 45, 39, 34, 29, 25, 21, 17, 14, 11, 8`.
- 3C ⟨1⟩1 (3.4). The cases `y ≤ 0`, `y ≥ 8`, `0 ≤ y ≤ 8` re-derived; in `overflow.py` every monotonicity used
  for the cell endpoints was checked (`(1+y/A'²)/(2A'²+y)` increases in `y` and decreases in `A'`). Certified
  `2.4812, 2.3728, 2.2405 < 2.49`; floating supremum `≈ 2.158` (`ref_overflow.py`).
- 3C ⟨1⟩2. `E_tilt min(v², 24) ≤ 3` certified by `finer.py`; floating supremum `≈ 2.677`.
- 3C ⟨1⟩3. The tilt `F' = |D_{a'} G_{a'y'}|^s` leaves a one-site law of the form (3.3) at every `x` off the
  sublattice `a' + 3ℤ²`, because `D_{a'}` depends only on that sublattice; `V_c(x)² ≤ .04 r_*² min(v_x², 24)`
  since `b² + 4a = .926625 < .96`. The inverse `(K_0 − z_0')^{-1} = (K_0² + z_0'K_0 + z_0'² − 6)(p(K_0) −
  p(z_0'))^{-1}`; its compression to the sublattice is `(z_0'² − 2)` times the second factor (the diagonal of
  `K_0²` is 4 and neither one nor two steps return to `3ℤ²`); `|z_0'² − 2| ≤ .17415`; restriction norm
  `≤ .0405 < .05`; `(.12·.76² + .927·.05²)^{1/2} = .26764 < .268`. ⟨2⟩1: one resolvent step from the unweighted
  clean column, `‖G_c^W‖ ≤ 1/g`, Jensen under the tilt. All re-derived.
- 3C ⟨1⟩4. Recomputed rows (interval arithmetic, `ref_constants.py`):

  | `λ_*` | `g` | `K_av` | claimed | absorption | claimed | `K_av/(1−q)` vs `B` |
  |---|---|---|---|---|---|---|
  | `.201` | `.020106` | `8423.9` | `< 8700` | `.8466` | `< .90` | `87000 ≤ 100000` |
  | `.206` | `.014207` | `9241.0` | `< 9300` | `.9440` | `< .96` | `232500 ≤ 250000` |

  High branch `|η| ≥ .04` at `k = .0075`: `73849 ≤ 100000`, `37950 ≤ 250000`. The 3A rows: `K_c ≤ 6675.6,
  6901.1`. The margin of the second row is about 5 % in `K_av` and 1.7 % in the absorption coefficient; it is
  thin but it is certified.
- Unbounded disorder: nowhere is the Gaussian potential replaced by a bounded one. The residual `D` is kept,
  its correlation with the full Green function is handled by the tilt, and only one-site Gaussian integrals
  and conditional tails enter.

### §4A (the marker) — correct

- ⟨1⟩1 Loop bound by Hölder; absolute convergence; continuity. ⟨1⟩2 Schatten-3 membership: the phase
  difference bound, `Σ_x (1+|x|_1)^{-3} = 1 + 4(ζ(2) − ζ(3)) ≈ 2.77 < 10`, the displacement-diagonal identity;
  the pairing of the spectrum of `P − U_a P U_a^*` gives an integer; determinism by the zero–one argument.
  ⟨1⟩3 The triangle integral equals `2πi x∧y`: re-derived by Stokes and recomputed numerically (three cases,
  relative error `≤ 2·10⁻³` at the grid used; a check of the formula). ⟨1⟩4 Constancy along the coupling path
  and across a certified strip; additivity for orthogonal projections. Correct.
- Referee's check of the normalisation and sign of (4.1): the truncated real-space sum for the clean lowest
  band at `α = 1/3` gives `0.9233, 0.9944, 0.99955, 0.999973` at truncation radii `6, 9, 12, 16`
  (`ref_41.py`, floating), consistent with the lattice computation of the Bloch-bundle invariants `1, −2, 1`.

### §4B (clean gaps, markers, flux comparison) — correct

- ⟨1⟩1 Form of the characteristic determinant; simplicity of fibre eigenvalues at a nonreal wrap phase
  (real determinant-one transfer); if no internal gap existed, `(E² − b²)p_q'² = q²(p_q² − 16)`, hence
  `p_q(b cos θ) = 4 cos qθ`, `b = 2·2^{1/q}`, mean square of the roots `b²/2 = 2·4^{1/q}`; but the normalised
  second trace moment of every fibre is `4` for `q ≥ 3`; so `q = 2`, contradiction. Re-derived.
- ⟨1⟩2 The congruence. Read; the frame construction is the standard one. Independent check
  (`ref_clean.py`, lattice computation of the invariants, a check of the formula): `p·𝔠 ≡ m (mod q)` holds for
  every open gap at `1/3, 1/4, 1/5, 2/5, 1/7, 3/7, 1/6, 1/8` (the central gap for even `q` is closed and is
  not a case of the statement).
- ⟨1⟩3 (4.2): partition by squares, commutator sum `≤ 32/n`, gauge alignment cost `2n|φ − φ'|`. Re-derived.
  ⟨2⟩1: constancy of the marker as the flux varies at a cut of uniform positive distance. The Ten Martini
  theorem is used only for the existence of an internal gap at irrational flux, and exactly in its published
  form (Cantor spectrum for every irrational frequency and nonzero coupling; abstract of arXiv:math/0503363
  fetched and compared). The fibres are almost Mathieu operators at coupling one.
- The report states correctly that no threshold uniform over irrational fluxes follows.

### §4C (small field) — correct

All inequalities re-derived: `Σ_j ‖L_j f‖² ≤ 16θ² + 8θ^{3/2} ≤ 9θ^{3/2}`; the three commutator expansions;
`|‖Df‖² − ⟨f, 𝓛 f⟩ + θ| ≤ 10θ^{3/2}`; `‖([𝓛,D] + 2θD)f‖ ≤ 14θ^{7/4}`; the contradiction
`.49θ·.7√θ > .14θ^{3/2}` on `[1.5θ, 2.5θ]`; the Gaussian trial vector with quotient `< 1.5θ`. Every gap
closes in the small-field limit by (4.2).

### §5A, 5B (finite-distance test) — correct

- ⟨1⟩1 The multiplier `2(1−|n|/2m)_+ − (1−|n|/m)_+` is exactly `(1/m)·#{k ∈ I : k+n ∈ J}` for integer
  intervals of lengths `3m` and `m` centred together (re-derived), so its Schur norm is `≤ √3` per coordinate
  and `≤ 3` for the product. Commutator norm `≤` range × norm through the triangular-wave series (coefficient
  sum one). Truncation error of `∂_j P`: `(4C Σ_{n>R} n³ e^{-wn})^{1/2} ≤ √(24C) e^{-wR/4}/(1−e^{-w/2})² ≤ .01`
  for `R ≥ R_0(C,w)`.
- ⟨1⟩2 `‖∂_j Q'‖ ≤ 3πm`; `𝔠(Q') = 0` by the global frame; distance identity
  `‖P − Q'‖_2² = 𝒯(P) − 𝒯(Q) + 2‖(1−P)U(A')Q‖_2²`; `‖(1−P)U(W)Q‖_2² ≤ 𝓛_W` via `sin(πx/2) ≥ x`;
  `‖U(W) − U(A')‖_2² ≤ (π²/2)𝓔_W`. Re-derived.
- ⟨1⟩3 Cyclicity of `Ω`; `{G',D} = 2D²`, `G'D = −D(2Q'−1)` (re-derived); pure terms `≤ (H')²`, mixed
  `≤ 3(H')²`. Independent test of the three trilinear bounds on random finite matrices (`ref_algebra2.py`,
  2000 cases, largest ratios `0.870, 0.726, 0.215 ≤ 1`; a check of the algebra).
- ⟨1⟩4 `|𝔠(P) − 𝔠(Q')| ≤ 20π(H')²`; `3π/83 + .01 = .12355 < .124`; `20π(.124)² = .9661 < 1`.
- 5B: with `W^*W = Q` the factor improves to `(π²/2)𝓔_W`. Re-derived.

### §6A (escape theorem) — correct

- ⟨1⟩1 (6.3): `1_I ≤ a Im G(mid + ia/2)`; `Im(D − Z)^{-1}` has determinant `det Y'/|det(D − Z)|²`;
  `Im z_eff ≥ det Y'/Y'_{11}`; the two integrals give `π²`; so `E det ≤ π² M² a²/λ²`. Re-derived; valid with
  complex hopping and infinite exterior. Numerical test of the double integral (`ref_algebra.py`): ratio to
  `π²` at most `0.78` in six random cases.
- ⟨1⟩2 Selection: two selected tiles are at index distance `≥ 5`, so the `M'` are disjoint; every eligible
  tile lies in some selected `H'`. Ineligible: `a_j(C') ≤ 2 l_j(C')`. Selected: `1 − β ≤ 2 l_j(N)`. Both
  re-derived, including the geometry (a site outside `M'` and a site of `N` differ by at least `R+1` in some
  coordinate). Covariance of the labels by phase transport from the anchor. `𝓔_W ≤ 𝓛_W ≤ 2𝓛_R`.
- ⟨1⟩3 `a_j(S) ≤ 1 + Σ_{x≠y} det`; count `81² R⁴ b_λ |I_j|²/R² = 6561 b_λ R² |I_j|²`; the selection is dropped
  before (6.3) is used, so its dependence on the potentials is harmless.
- ⟨1⟩4 `2 + 8 + 4π² = 49.48 < 50`; `83·3 = 249 < 250`; `6561/50 < 132`; `c_0 = 1/(50·250²) = 1/3125000`.
  Mesh to zero: `𝓛_R → D_R(I)`.
- ⟨1⟩5 With eigenvector columns `W^*W = Q`; `𝒯(Q) ↑ 𝒯(P_I P_pp)`; `𝓔_W ≤ Σ_{x∉B_R} Π_I(x,o)` because the
  centre maximises the ball mass (transport argument re-derived); `83²π²/2 = 33995.9 < 35000`.

### §6B (one third) — correct

Outer cuts at distance one: `K_c < 9000`, `e^{-A'²/2} < 10⁻⁴` at `A' = .9/.206`, `B = 18000`, `w = .002`.
Markers: the checkerboard conjugation with `v → −v` maps the lower cut projection to the complement of the
upper one in law and preserves loop products, so the three windows carry `c, −2c, c`, `|c| ≥ 1`. Onsets
recomputed: `R_0(200008, .002) = 52228 ≤ 55000`, `R_0(500008, .00005) = 2715895 ≤ 3000000`. The sum in (6.5):
`Σ_{R<R_*}(2R+1) = R_*²` and `Σ_{R_*}^N 1/R ≥ log((N+1)/R_*)`. The general-flux version with factor two and
outer cuts `±6` is correct (`λ_g` increases on `(0,2]`, `λ_g(2) = .4422`).

### §6C (independent proof of the qualitative implication) — correct

Verified in full: the transport identity `2E Σ_{a(f)=o}(Var_f X + Var_f Y) = Σ_y |y|² Π_yo`; the first
curvature term equals `−𝒯((B_1')^* B_2')`; row Parseval and transport to centres;
`B_j' f = (1−P)X_j f` on occupied vectors; antisymmetry `T(g,f) = conj T(f,g)` and absolute summability by
`√(Var_f X Var_f Y)`.

### §7A (time windows) — correct

`|B_R| ≤ 9R²`, so the phase-modulated cell bound has coefficient `132 + 9 = 141`; split cells cost
`2 b_n M η/λ`; the same-cell probability of a uniformly shifted grid is the transform of `k_η`; (7.1) with
`η_R = c/(4A_w R⁴)`; tail `16/(π η_R L) ≤ c/(4R²)` for `L ≥ L_w R⁶`; (7.2); tail-sum formula for the sup-norm
second moment; (7.3); Abel factor `Σ_j e^{-j-1} = 1/(e−1)`. Re-derived.

### §8A (gap law on the magnetic plane) — correct

This is the longest argument that is not computer-assisted. I went through every step.

- ⟨1⟩1 (8.2): spectral averaging in the root energy; Boole's equality for the level sets of a transform with
  positive residues (the report's count `32 m⁴ h² n^{-10}` is generous: `32 m³` suffices); determinant bound
  `n^{11m}`; the coefficient of the product of the potentials off a shortest path has modulus `h^{|i−a|_1}`
  (re-derived: after deleting the other rows and columns the replaced-column determinant is triangular);
  `E|p|^{-1/2} ≤ 20^m |c'|^{-1/2}` (one-variable constants re-derived: `≤ 2`, `2√2`, `√2 + 3.12`).
- ⟨1⟩2 The witness. Costs of the cuts: `(2 + 8h² + 4·10⁶)/n²`; start bounds `< 2/n`. Row count:
  `1284 − 2·320 = 644` rows survive to column 321, at least `322 ≥ W'/4` nonadjacent tested rows. Net:
  `8W'+2` real parameters, `n^{(b_p+10004)(8W'+2)}` points; propagation error `≤ n^{-b_p-5000}`. The affine
  expression in `w'` has `v²`-coefficient `−2(E|r|² − E'|r'|²)/h⁴` (re-derived), of modulus `≥ n^{-3·10⁸}`
  under the start and separation constraints; the two cases give `≤ n^{-.32 b_p}` per test; tests within a
  pair of columns use independent pairs of potentials and `c', d'` are determined by untested rows and the
  past, so conditional bounds multiply; exponent
  `(b_p+10004)·10274 − .32 b_p·51360 = −6161.2·10¹² + 1.03·10⁸ < −1`. The event is a field event, so it
  bounds the pair mass.
- ⟨1⟩3 Jacobian `m_j(a) m_l(a) (|r_i'|² − |r_i|²)`; multiplicity at most two (two bilinear equations);
  `D(n) = 4·10⁶ M² n^{b_p+1}`.
- ⟨1⟩4–5 Passage to the plane on open sets; absolute continuity off zero; mixed products by (8.2) rooted at
  the other site; domination `|E(ω_xo ⊗ ω̄_xo)| ≤ (𝓡_x + 𝓡_o)/2`; evenness in time from
  `K(−v) = −S K(v) S`; (8.3) by translation in `L¹`. Correct.

The report reproves on the magnetic plane what the accepted nodes `p-gap-measure`, `p-pointwise` and
`cu-pointwise` give without field; it does not use them as premises (their proofs use real signs, which the
report replaces by the witness argument). I checked that no step silently imports them.

### §8B, 8C — correct

(8.4): the difference between `P_R` and its smoothing is the transform of the inside gap measure times
`min(1, λ|g|/η_R)`; split-off variation `≤ c/(8R²)` by the choice of `n_R`; Plancherel gives
`2π m_R² D(n_R)/λ`; Chebyshev at level `c/(8R²)` gives `E_R'`. Example: `n_R ≤ B_p R⁸`,
`Σ_{R≤N} E_R' ≤ C_e N^{a_p}`. (8.5): walk expansion with the Gaussian characteristic function; both
truncation errors `< e^{-u}`. 8C: complete positivity, entanglement breaking, the four equivalences, and the
failure of weak convergence in the defect case. All re-derived.

### §9A (obstruction) — correct, with its stated scope

`|det(e_0, K_f e_0, K_f² e_0)| = 2√(sin² k_1 + 3 sin² k_2)` (recomputed to `4e−15`); `‖P_j e_0‖ ≥ r/200`
(numerically the minimum of the ratio is `≈ 0.149`); second-derivative bound (I get `72/n + 80/n²`; the
report's `72/n + 96/n²` is a valid over-estimate); `5·10⁶/r²`, `10¹⁵ v²`, `8·10¹⁵/N²`, `10¹⁹/R²`; lower bound
through 5A with `𝓛_W = 0`. The two auxiliary operators (pure point with tail `≍ R^{-2}`; the clean operator
with defect one) share band projections, markers and density of states. They are outside the
nearest-neighbour Gaussian family, as the report states; the result is an obstruction to a class of
arguments, not a statement about the model. Floating illustration (`ref_wannier.py`): for the section of
⟨1⟩1, `m² 𝓔_W ≈ 0.068–0.081` (outer bands) and `0.135–0.161` (central band) for `m = 8…100`, against the
lower bound `2/(π² 83²) = 2.9·10⁻⁵` of 5B.

### §10A, 10B — correct

(10.1): `|I_loc ∩ [−5−n, 5+n]| ≤ 10 + 2n`, `2n e^{-w'n/2} ≤ 4/w'`, Chernoff tail `2e^{-(1+n)²/(2λ²)}` from
`E⟨x|e^{bK}|x⟩ ≤ e^{4|b| + λ²b²/2}`; `C_tail = C_loc(1+8/w')²`. (10.2): `p_b` by min–max on one checkerboard
parity; the uniform patch version with the one-sided Chebyshev bound `1/5`. (10.3). (10.4):
`√Π_oo ≤ √((1−q'')/3) + √(2q''/3)`. (10.5): the decomposition of `W D_u W^*`, norms `√3`, total
`(1+√3)√L' + √d_c ≤ 2.91√(L' + d_c)`. Ballistic test: `v_2 ≥ 6(1/36 + 2/289) = .2082 > .45²` (numerically
`v_2 = .2803`); at `u = 30R`, `(.45 − .1)/(2 + 1.112/R) ≥ .1125 > .11`; `λu ≤ .08`; so `P_R(∞) ≥ (.03/3)² =
10⁻⁴`. Re-derived.

### §11 — not results

11A: reproduced (§4 below). 11B: an account of what limits the argument, and a conditional reduction for an
upper bound on the tail that the report itself labels as conditional; it is not a claim. 11C: recommendation
and subjective odds; opinions, not to be recorded as results.

### §12A (refutation) — correct

Complex conjugation (time and field reversed), checkerboard conjugation with `v → −v` (time reversed), and
the reflection `x_1 → −x_1` (field reversed in the stated gauge, disorder law preserved) together make
`p_t` even in `x_1` for a launch at a wall site on the half-plane or on a patch symmetric about the
perpendicular through the launch. First moments are finite. So the signed drift is zero at every time.
Samplewise check of the reflection symmetry `p_t(x; v) = p_t(Rx; v∘R)` combined with conjugation on a 9×6
wall patch at flux `1/3` and at an irrational flux: agreement to `1e−15` (`ref_algebra.py`; a check of the
symmetry, not evidence about the lattice).

### §12B (conditional) — not acceptable as a result

- The preprint: arXiv:2609.25000v1, Simon Becker and Mengxuan Yang, "Don't mind the gap: Absolutely
  Continuous Edge Spectrum in a Mobility Gap", 21 September 2026, math-ph. Fetched (`web/`). Theorem 1.1,
  hypotheses (D1)–(D4), the class `B_1(J)`, `P_E = 1_{(−∞,E)}(H)`, the index
  `C(E) = ind(P_E Φ P_E + 1 − P_E)` with `Φ(x) = (x_1 + ix_2)/|x_1 + ix_2|`, and the conclusion
  `m_ac(E; Ĥ) ≥ |C|` for a.e. `E ∈ Δ` are as the report quotes them. The abstract and the paper's "AI usage
  statement" say that the first version of the auxiliary-space cut construction in its Section 2.3 was
  generated using ChatGPT 6 and later revised by the authors with further LLM assistance. It is unpublished.
  I did not audit its proof.
- The reduction (steps 1–4): bounded functional calculus through `arctan K`; (D1) and (D2) by the folded
  estimate at heights `≥ 1`; (D3) from the envelope `Z` summable in expectation; (D4) from simplicity;
  constancy of the index across the strip, including at atoms; transfer back and cyclicity of the wall row.
  I read these and found no error, but I did not certify them to the standard of the record, because the
  statement cannot be accepted in any case.
- Separation: 12B is announced as conditional in the summary, in its heading and in the literature list;
  no step of §§1–11 cites it (checked by reading and by searching the text for the citation).

## 3. Repairs

None is required. Remarks for the transcription, none of which changes a statement or a constant:

1. 8A ⟨2⟩1: the length `32 m⁴ h² n^{-10}` may be kept; `32 m³ h² n^{-10}` is what the argument gives.
2. 9A ⟨1⟩2: `72/‖q'‖ + 96/‖q'‖²` may be kept; `80` in place of `96` is what the differentiation gives.
3. Summary item 3 says §9 "proves why the band and marker data alone cannot decide the alternative or
   improve two". The node should carry the qualification of 9A itself: the comparison operators are auxiliary,
   outside the model family.
4. A cut projection is `1_{(−∞,γ]}` or `1_{(−∞,γ)}`; the two agree almost surely (no atom at a fixed energy).
   The node should say which is meant.

## 4. The referee's checks and how to rerun them

All files are in `theory/large_t/review58_scratch/`. From that directory, each runs with
`nice -n 10 python3 <file>` (Python 3.12.3, NumPy 1.26.4, mpmath 1.2.1, SciPy 1.11.4; one core; the largest
takes under two minutes). Checks marked FLOATING or SAMPLED decide nothing and are listed as tests of
formulas or of code.

| File | Kind | What it does | Result |
|---|---|---|---|
| `author_copy/run.sh` | integer / rational | the author's four scripts, in my copy (`bash run.sh`, 19 s) | output identical to `scratch58/checks.txt` (`rerun_clean.txt`) |
| `ref_branch.py` | interval, written from the text | four-direction sum of 3A step 4 from the tail list of 3B | `0.0261315 < .02614` |
| `ref_constants.py` | rational and interval | `Δ`, `L_0`, inverse moments, column norms, all rows of 3A and 3C, high branch, `λ_g`, onsets, constants of §§5–6 | every claimed inequality holds (values in §2 above) |
| `ref_enclosure_test.py` | test of the author's code | instruments a copy of `finer.py` in memory; compares `I_−`, `O_+` with mpmath integrals at random interior points of 120 random cells | 0 violations |
| `ref_tails.py` | FLOATING | suprema of the tilted tails and of `E min(v², 24)` | below the certified list; `2.677 < 3` |
| `ref_overflow.py` | FLOATING | supremum of the coefficient in (3.4) | `≈ 2.158 < 2.49` |
| `ref_clean.py` | FLOATING, formula checks | `p(K_0)` identity, determinant, lattice invariants and the congruence of 4B at eight fluxes, triangle integral, 9A determinant, `v_2` | all consistent |
| `ref_41.py` | FLOATING | truncated sum (4.1) for the clean lowest band at `1/3` | `→ 1` (`0.999973` at radius 16) |
| `ref_algebra.py` | FLOATING / SAMPLED, finite matrices | rotation identities of 5A step 2 and 5B, the double integral of (6.3), the symmetry of 12A | identities to `7e−15`; ratio `≤ 0.78`; symmetry to `1e−15` |
| `ref_algebra2.py` | SAMPLED, finite matrices | the three trilinear bounds of 5A step 3 | ratios `≤ 0.870` |
| `ref_wannier.py` | FLOATING, Bloch calculation | tail of the basis of 9A against the lower bound of 5B | `m² 𝓔_W ≈ 0.07–0.16 ≫ 2.9·10⁻⁵` |
| `web/` | sources | abstract page and PDF of arXiv:2609.25000v1 with extracted text; abstract pages of arXiv:math/0503363, math-ph/0412070, 1612.09552, 2107.10699 | fetched with a generic client |

Finite matrices and small tori appear only as checks of identities and of code (rule 5). No sampled lattice
evidence is used anywhere in the report or in this review.

## 5. Novelty and attributions

- The report does not overclaim. It calls its convergence and obstruction arguments "new proofs", marks the
  one unpublished dependency, and lists the reading level of each source.
- Ingredients that are classical and are reproved in place without a name: fractional moments
  (Aizenman–Molchanov), the Combes–Thomas conjugation, the Simon–Wolff criterion (2B step 2), rank-one
  simplicity, the two-site determinant bound of Minami type (6.3) (the record has `in-minami` as an input
  row; the report's version, valid for complex hopping and an infinite exterior, is proved in full and does
  not use that row), the relative index `Tr(P − Q)³` of Avron–Seiler–Simon and the real-space triangle
  formula (4A), the Diophantine relation of Thouless–Kohmoto–Nightingale–den Nijs and Dana–Avron–Zak (4B
  step 2), continuity of the Hofstadter spectrum in the flux (4.2), Boole's equality (8A). Since each is
  proved in the report, nothing is missing mathematically; the nodes should name them in a remark.
- Closest prior results on the implication "localised basis ⇒ zero marker", which the report's §§5–6 make
  quantitative. Monaco–Panati–Pisante–Teufel (arXiv:1612.09552, cited by the report at abstract level):
  periodic case, a nonzero Chern number forces an infinite second moment of any composite Wannier basis.
  Lu–Stubbs (arXiv:2107.10699, abstract fetched; not cited by the report): non-periodic gapped systems, a
  basis with finite `2+ε` moment forces the Chern marker to vanish. The report's 6C is the analogue for the
  random eigenbasis under full mass and finite second plateau moment, and (5.1), (6.1), (6.2) go further in
  three ways that I have not seen elsewhere: an explicit inequality at a finite distance, no assumption that
  a basis or even eigenvectors exist (the tiling and the two-site bound replace it), and a conclusion for
  the disorder-averaged plateau of a site launch. This is a statement about what I know and what I fetched,
  not a literature search.
- Dynamical delocalisation from a nonzero Hall conductance is established for random Landau Hamiltonians in
  the continuum (Germinet–Klein–Schenker, arXiv:math-ph/0412070, abstract fetched; the report cites the
  related Germinet–Klein–Mandy at abstract level). As I recall, those results give power-law growth of
  sufficiently high time-averaged moments of energy-filtered states; they do not give the second moment, the
  plateau tail `R^{-2}`, explicit constants, or the lattice Gaussian model. The nodes should cite this line
  as the context of 7A and 8B.
- The Ten Martini theorem is attributed and used correctly. The numerical thresholds quoted in 11C are
  correctly described as belonging to box disorder and not to this model.

## 6. Statements that may enter the record as `accepted`

Notation as in REPORT58 §1: `K = H/J = −A_φ + λV` on `ℓ²(ℤ²)`, `φ = 2πα`, `A_φ(x+e_1,x) = 1`,
`A_φ(x+e_2,x) = e^{iφx_1}`, `λ = σ/J`, `v_x` independent standard Gaussians, `M = (2π)^{-1/2}`, `s = 2/3`,
`G = (K − z)^{-1}`, `𝒯(B) = E B_oo`, `B_R = {|x|_∞ ≤ R}`, `Π_xo = E Σ_E |P_{{E}}(x,o)|²`,
`P_R(∞) = 1 − Σ_{x∈B_R} Π_xo`, `D_R(I) = 𝒯(P_I) − Σ_{x∈B_R} Π_I(x,o)`, `u = Jt`.
"Uses" lists the statements of this list on which the proof rests. **No earlier node of the record is used as
a premise by any of them.** `p-gap-measure`, `p-pointwise`, `cu-pointwise` and `in-minami` are comparisons
only (A13 and A9 reprove what they need). Statements whose constants I reproduced by rational or interval
computation are marked (reproduced); they qualify for `checked`.

**A1. Spectral facts with a field** (§1A). For every flux and every `λ > 0`: open restrictions converge to
the plane in strong resolvent sense; ordinary and Abel time means of `p_t(x)` converge to `Π_xo`;
`Σ_x Π_xo = 𝒯(P_pp)`; `D_R(I) ≥ 0` is additive on disjoint Borel sets and `P_R(∞) = D_R(ℝ)`;
`E_{v_y} μ_y(I) ≤ M|I|/λ` for Borel `I`, also for a Lebesgue-null set depending only on the other potentials;
the magnetic shifts `|x⟩ ↦ e^{iφ a_1 x_2}|x+a⟩` give a cyclic trace per site. Uses: nothing.

**A2. Gap estimate at any flux** (2A). If `dist(E, spec K_0) ≥ δ`, `0 < δ ≤ 2`, and
`0 ≤ λ ≤ λ_g(δ) = .9δ/√(2 log(10000/δ^{4/3}))`, then for every `η ≠ 0` and every `y`,
`Σ_x e^{w|x−y|_1} E|G_xy(E+iη)|^{2/3} ≤ 16000/δ²`, `w = δ/1000`. At distance one and `λ ≤ .206` the same
holds with `w = .002` and bound `18000`. `λ_g(2) = .4422`, `λ_g(1) = .2097`. Uses: A1. (reproduced)

**A3. From the fractional-moment bound to spectral statements** (2B). Let the bound of A2 hold, with
constants `B ≥ 1`, `0 < w ≤ .1`, at a cut `γ` (for all `η ≠ 0`), respectively at all energies of a Borel set
`I`. Then `E|P_γ(x,y)| ≤ (B+4)e^{-w|x−y|_1}`; and for `λ > 0`, almost surely `P_I = P_I P_pp`, and for `I` of
finite length `E|ω_xy|(I) ≤ 2Mλ^{-1/3}|I| B e^{-w|x−y|_1}`. At every flux and every `λ > 0`, almost surely
every eigenvalue of `K` is simple. Uses: A1.

**A4. Certificate at one third** (3A–3C; computer-assisted). At `α = ±1/3`, with `γ = −(1+√3)/2` or
`γ = +(1+√3)/2`, the bound of A2 holds with `s = 2/3` for every `z` with `|Re z − γ| ≤ ε`, `Im z ≠ 0`, and
every `0 ≤ λ ≤ λ_*`, with `(λ_*, ε, w, B) = (.201, .003, .002, 100000)` and `(.206, .00005, .00005, 250000)`.
Certified ingredients: under every one-site law with density proportional to
`e^{-v²/2}|c_1 v + c_2|^s/|v − z'|^s`, the probabilities of `|v| > j/8`, `j = 4,…,23`, are at most
`93, 89, 85, 80, 76, 71, 66, 61, 55, 50, 45, 39, 34, 29, 25, 21, 17, 14, 11, 8` percent and
`E min(v², 24) ≤ 3`; the single-site overflow coefficient in (3.4) is `< 2.49`; the four-direction bound is
`< .02614`; `K_av < 8700, 9300`; absorption coefficients `< .90, .96`. Clean data: bands
`[−1−√3, −2]`, `[1−√3, √3−1]`, `[2, 1+√3]`, `p(E) = E³ − 6E`, gap half-width `Δ = (3−√3)/2`. Uses: A1, A2
(its steps 1–3). (reproduced: all constants except the tail list, the capped moment and `2.49`, which rest on
the author's integer programs as described in §0, limit 2)

**A5. The marker** (4A). For a magnetically covariant projection `P` with
`E|P(x,y)| ≤ C e^{-w|x−y|_1}`, `w > 0`,
`𝔠(P) = 2πi 𝒯(P[∂_1 P, ∂_2 P]) = 2πi Σ_{x,y}(x_1y_2 − x_2y_1) E[P(o,x)P(x,y)P(y,o)]` is an integer, equal
almost surely to `Tr(P − U_a P U_a^*)³`; it is constant along a connected parameter interval on which the
bound is uniform and fixed entries are continuous in probability; it is additive on orthogonal projections
with such bounds; it needs no spectral gap of the random operator. Consequently, at a cut where A2 or A4
holds along the coupling path from zero, `𝔠(P_γ(K)) = 𝔠(P_γ(K_0))`. Uses: A1, A3.

**A6. Clean gaps and their markers** (4B). (i) At every reduced `α = p/q`, `q ≥ 3`, the clean spectrum has
an internal gap. (ii) At a cut in an open gap with `m` bands below, `1 ≤ m < q`: `p·𝔠 ≡ m (mod q)`, so
`𝔠 ≠ 0`. (iii) For every integer `n ≥ 1` the Hausdorff distance of the clean spectra at `φ, φ'` is at most
`4√(2/n) + 2n|φ − φ'|`. (iv) At irrational flux every internal clean gap has `𝔠 ≠ 0`; internal gaps exist by
the Ten Martini theorem (published input: Avila–Jitomirskaya, Ann. of Math. 170 (2009) 303–342). (v) At
`α ∈ {0, 1/2}` there is no internal gap and every exponentially decaying real spectral projection has
`𝔠 = 0`. (vi) For a clean gap of half-width `δ` (capped at 2), cut at its midpoint and `0 < λ ≤ λ_g(δ)`:
the disordered cut projection has the clean marker. No threshold uniform over irrational fluxes is given.
Uses: A2, A3, A5; input for (iv, existence): Ten Martini.

**A7. Small field** (4C). For `0 < θ = 2π dist(α, ℤ) ≤ 10⁻⁸` the clean operator has no spectrum in
`[−4 + 1.5θ, −4 + 2.5θ]` and has spectrum below and above it; one may take `γ = −4 + 2θ`, `δ = θ/2` in A6
(vi). Every clean gap closes as `θ → 0`. Uses: A6 (iii).

**A8. Finite-distance test** (5A, 5B). Let `P` be covariant on the plane with
`E|P(x,y)| ≤ C e^{-w|x−y|_1}`, `C ≥ 1`, `|𝔠(P)| ≥ 1`;
`R_0(C,w) = max(1, ⌈(4/w) log(100√(24C)/(1−e^{-w/2})²)⌉)`; `Q` a diagonal projection on covariant labels,
`W = PWQ` a contraction from labels to sites; `𝓛_W = 𝒯(Q − W^*W)`,
`𝓔_W = E Σ_{β at o} Σ_{|x|_∞ > m}|W(x,β)|²`. For integers `m ≥ R ≥ R_0(C,w)`:
`1/(83m)² ≤ 𝒯(P) − 𝒯(Q) + 4𝓛_W + 2π²𝓔_W`; if `W^*W = Q` the right side may be replaced by
`𝒯(P) − 𝒯(Q) + (π²/2)𝓔_W`. Uses: A1, A5. (reproduced: `20π(.124)² < 1`, `3π/83 + .01 < .124`)

**A9. Escape theorem** (6A). Let `λ > 0` and let `I` be a bounded interval with `P = P_I` as in A8.
(i) For distinct sites `x, y` and an interval `I_j` of length `a`:
`E det(P_{I_j}|_{{x,y}}) ≤ π a²/(2λ²)`. (ii) For every finite partition `{I_j}` of `I` into intervals and
every `R ≥ R_0(C,w)`:
`E Σ_j Σ_{x∉B_R}|P_{I_j}(x,o)|² ≥ 1/(3125000 R²) − 132·(π/(2λ²))·R² Σ_j |I_j|²`.
(iii) For every `R ≥ 0`: `P_R(∞) ≥ D_R(I) ≥ 1/(35000 max(R, R_0)²)`. The bound counts the whole continuous
part in `I`; no localisation or existence of eigenvectors in `I` is assumed. Uses: A1, A3 (simplicity), A8.
(reproduced: `83²π²/2 < 35000`, `2 + 8 + 4π² < 50`, `6561/50 < 132`)

**A10. One third** (6B; the main theorem). At `α = ±1/3` and `0 < λ ≤ .206`, with `E_b = 2+√3`,
`g_0 = (1+√3)/2` and `ε` of A4, the windows `[−E_b, −g_0−ε]`, `[−g_0+ε, g_0−ε]`, `[g_0+ε, E_b]` carry
markers `c, −2c, c` with `|c| ≥ 1` and satisfy A9 with `C = 2(B+4)`. With `R_* = 55000` for `λ ≤ .201` and
`R_* = 3000000` for `.201 < λ ≤ .206`, for every integer `R ≥ 0` and `N ≥ R_*`:
`P_R(∞) ≥ 3/(35000 max(R,R_*)²)` and `Σ_{R=0}^N (2R+1)P_R(∞) ≥ (3 + 6 log((N+1)/R_*))/35000`. Hence an
upper bound `P_R(∞) ≤ C'R^{-a}` requires `a ≤ 2`. At any flux with an internal clean gap of half-width `δ`
(capped at 2) and `0 < λ ≤ λ_g(δ)`: the same with `3` replaced by `2` and `6` by `4`,
`R_* = R_0(2(16000/δ² + 4), δ/1000)`. These are statements on the infinite plane with the time limit taken
first; escape includes any missing atomic mass. Uses: A2, A3, A4, A5, A6, A9. (reproduced: both onsets)

**A11. Finite second moment forces a zero marker** (6C). If the site plateau has full mass and
`Σ_y |y|² Π_yo < ∞`, then every band projection of `K` with the envelope of A5 (bounded interval or
half-line) has `𝔠 = 0`. Uses: A1, A3, A5.

**A12. Time windows** (7A). In the setting of A10 (`b_n = 3` or `2` windows) or A9 (`b_n = 1`,
`R_* = R_0`), with `𝓑` the total length of the windows, `c = b_n/3125000`,
`A_w = 141·(π/(2λ²))·𝓑 + 2 b_n M/λ`, `η_R = c/(4A_w R⁴)`, `L_w = 256A_w/(πc²)`: for `R ≥ R_*`, every real
`u_0` and `L ≥ L_w R⁶`, `∫ k_{η_R}(v) P_R((u_0+v)/J) dv ≥ 3c/(4R²)` with
`k_η(v) = (η/2π) sinc²(ηv/2)`, and `L^{-1} ∫_{u_0}^{u_0+L} P_R(u/J) du ≥ c/(4R²)`. For `JT ≥ L_w R_*⁶` the
ordinary mean of `m_2` over any interval of length `T` is at least `(c/12) log(JT/(L_w R_*⁶))`, and the Abel
mean at least that divided by `e − 1`. Also `m_2(t) ≤ 8u²`. Uses: A1, A9, A10.

**A13. Gap law on the magnetic plane** (8A). In units of `σ` (`h = 1/λ`), for every flux and `λ > 0`, with
`𝓡_a` the gap pushforward of `E(μ_a ⊗ μ_a)`, `b_p = 10¹²`, `n ≥ n_0 = max(2⁵⁶, 4h, 1/h)`,
`C_p = 2⁶⁰(1+h²)`, `D(n) = 4·10⁶ M² n^{b_p+1}` and Borel `I' ⊂ {|g| ≥ 1/n}`:
`𝓡_a(I') ≤ C_p/n + D(n)|I'|`. Every averaged product `E(μ_a ⊗ μ_b)` has an absolutely continuous gap law
off zero; the gap law of `E(ω_xo ⊗ ω̄_xo)` is `Π_xo δ_0 + ψ_xo(g)dg` with `ψ_xo` real, even, integrable and
dominated by `(𝓡_x + 𝓡_o)/2`; `|p_t(x) − Π_xo| ≤ ½‖ψ_xo(· + π/(σt)) − ψ_xo‖_1 → 0`; hence
`P_R(t) → P_R(∞)` for each fixed `R`, and every matrix-unit entry of the channel converges to its diagonal
spectral sum. Uses: A1.

**A14. Individual times** (8B). In the setting of A12: `m_2(t) → ∞`. With `m_R = (2R+1)²`,
`n_R = ⌈max{n_0, 8m_R R²(C_p + λ/η_R)/c}⌉`, `E_R' = (128π/(λc²)) m_R² R⁴ D(n_R)`: for `N ≥ R_*`,
`m_2(t) ≥ c log((N+1)/R_*)` outside a set of `u = Jt` of Lebesgue measure at most `Σ_{R=R_*}^N E_R'` on the
whole line; in any interval of length `L ≥ R_*^{2a_p}`, `a_p = 8(b_p+1)+9`, outside a set of measure at most
`C_e √L` the bound is `c log(L^{1/(2a_p)}/R_*)` (`B_p`, `C_e` as in the report). For every `t`,
`m_2(t) ≥ Σ_{R=R_*}^{⌊u⌋}(2R+1)(1 − S_R(u) − 2e^{-u})_+` with the finite walk sums `S_R` of the report, and
the right side tends to infinity. Uses: A10, A12, A13.

**A15. The limiting channel** (8C). At every flux and `λ > 0`, on trace-class inputs `Φ_t` converges
against compact tests, at individual times and in ordinary and Abel means, to
`Ψ(ϱ) = E Σ_E P_{{E}} ϱ P_{{E}}`, a completely positive, trace-nonincreasing, entanglement-breaking map. The
following are equivalent: full mass of the site plateau; `P_pp = 1` almost surely; `Ψ` preserves trace;
trace-norm convergence on every fixed input. In the defect case weak convergence in the trace class fails
for the site input. Uses: A1, A3, A13.

**A16. Obstruction** (9A). There are two covariant operators with the clean band projections at flux `1/3`
(hence the same exponential bounds and nonzero markers) and the same density of states: one of pure point
type, simple, with plateau tail between `1/(4π²(250R)²)` (for `R ≥ max(10¹⁰, R_0)`) and `10¹⁹/R²` (for
`R ≥ 1`); the other the clean operator, purely absolutely continuous with defect one. Both are auxiliary,
outside the nearest-neighbour Gaussian family. So band projections, their decay, markers and density of
states neither decide the mass alternative nor allow an exponent below two. Uses: A8.

**A17. Location and weight** (10A). With `I_loc` the energies where A2 or A4 applies,
`B_loc`, `w' = w_loc`, `C_loc = 2Mλ^{-1/3}B_loc(10+4/w') + 2`, `C_tail = C_loc(1+8/w')²`:
`E|ω_xy|(I_loc) ≤ C_loc e^{-w'|x−y|_1/2}` and `D_R(I_loc) ≤ C_tail e^{-w'(R+1)/4}`. For the remaining windows
`I_win ⊂ [−b, b]`: `𝒯(P_{I_win}) ≤ min{M|I_win|/λ, 1 − p_b}`, `p_b = ∫_{b/λ}^∞ ρ`, and
`P_R(∞) ≤ 1 − p_b + C_tail e^{-w'(R+1)/4}`; the version uniform over open patches with
`p_u = (2/5)∫_{6/λ}^∞ ρ`. Each window of A10 has mean launch mass at least `(1/3)(1 − λ²/(Δ−ε)²)`. The
inner-gap estimates hold on the plane only. Uses: A1, A2, A3, A4.

**A18. Short and intermediate distances** (10B). At `α = ±1/3`, `0 < λ ≤ .206`, `q' = (λ/Δ)²`:
`P_0(∞) ≥ 1 − (√((1−q')/3) + √(2q'/3))²`; `P_R(∞) ≥ 10⁻⁴` for `1 ≤ R ≤ 1/(375λ)`; and for every `R ≥ 1`,
`t`, with `S' = {|x_2| > 3R}`: `√(p_t(S')) ≤ 3√(P_R(∞))`. Uses: A1, A3. (reproduced: `v_2 > .45²`, the
`.11` and `.08` comparisons)

**A19. No signed drift from a wall site** (12A; the conjectured drift is refuted). On the half-plane
`x_2 ≥ 0` with an open wall, and on any patch symmetric about the perpendicular through the launch, for a
launch at a wall site: `p_t` is even in `x_1`, so the mean displacement parallel to the wall is zero at every
time, flux and disorder. The same holds for every mixture of site launches on the half-plane. Uses: nothing.

## 7. Statements to be recorded as draft, conjecture or open

| Statement | Status | The gap |
|---|---|---|
| 12B: if Theorem 1.1 of Becker–Yang (arXiv:2609.25000v1) holds as stated, then in the open strip of A4 the Dirichlet half-plane has an absolutely continuous component of multiplicity `≥ 1` almost everywhere and a wall launch has positive mean continuous mass | `draft` (conditional) | The imported theorem is unpublished and its proof is unaudited (by the author's own statement and by this review). The reduction to (D1)–(D4) and the constancy of the index were read without finding an error but are not certified. To raise the status: a refereed version of the theorem, or an audit of its proof for the discrete case, and then a referee report on steps 1–4 of 12B |
| Rung-3 target: a fixed coherent packet on the first two rows with `s'(Tr X Φ_t^{wall}(ψ) − ⟨ψ,Xψ⟩) ≥ 10⁻⁶ Jt − 10³` | `conjecture` | no proof; the constants are proposed targets |
| Full mass of the site plateau at `α = ±1/3`, `λ ≤ .206` (equivalently trace-norm convergence of the channel) | `open` | neither full mass nor a positive defect is proved; the proved bounds on the continuous mass are zero from below and the ceiling of A17 from above |
| A positive lower bound on a decay exponent of `P_R(∞)` (any upper bound `C R^{-a}`, `a > 0`) | `open` | would settle the mass alternative; A16 shows it cannot come from band data alone |
| An exponent strictly below two | `open` | A16 |
| A logarithmic lower bound for `m_2(t)` valid at all large times | `open` | A14 gives growth outside exceptional sets and an evaluable but non-explicit bound at every time |
| A disorder threshold uniform over irrational fluxes | `open` | A6 gives a threshold for each gap, not uniformly |
| The conditional reduction of 11B (an upper bound on the tail from localisation with controlled deterioration off a short list of energies) | not a result | stated by the report as conditional on an input it does not have; record at most as a remark |
| 11C: benchmark recommendation, odds, the expected scale of disappearance of the nonzero-marker regime, the scaling picture `a = 1/ν_loc` | not recorded | opinions and a physical heuristic |

## 8. Second round

Not needed. Nothing is asked of the author. If the owner wants the conditional statement 12B raised later,
what must be supplied is listed in its row of §7.
