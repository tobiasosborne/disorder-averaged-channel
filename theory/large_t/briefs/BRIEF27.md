# BRIEF 27: the chain at every disorder: the √d time scale, the sharp plateau asymptotics, the profile

Read `COMMON3.md` first. Report: `theory/large_t/REPORT27.md`; scratch: `theory/large_t/scratch27/`.

## State (refereed: REVIEW16, REVIEW20)
On the Gaussian chain ℤ (H = −JA + σ diag(v), h = J/σ), half-line population at distance d:
- the plateau rate exists at every h > 0, r = −log(2Mh λ_max(Γ)) (`u-rate`), and
  c′_h √(d/log(d+1)) ≤ log(JT_f(d)) ≤ log h + 30 K_h √(d log(d+1)) at every h (`u-crossing`);
- for 0 < h ≤ 1/16: c√d ≤ log(JT_f(d)) ≤ (C+1)√d for d ≥ d_0, with explicit constants, and
  Q_d(∞) = Θ_h(β^{d−1} d^{−2}), β = 2Mh Λ(0); the marked energies scaled by √(d−1) are tight (REPORT20,
  REVIEW20 accepted statements 1 and 2; node files `nodes/v-*.tex` may not exist yet: the report and the
  review are the source);
- the exact bounded Riccati representation of the Abel half-line population (REVIEW20 statement 3);
- at every h > 0 an auxiliary pinned angular loop converges to a Brownian bridge, and the critical
  curvature v_h = (log Λ)″(0) is explicit, s_h = 2√v_h (statements 4 and 5);
- NOT PROVED: the fixed-disorder profile, display (17) of REPORT20: the fraction of the plateau reached at
  log(JT) = ξ s_h √d tends to the distribution function of the range of a Brownian bridge.
Read REPORT16, REVIEW16, REPORT20, REVIEW20 in full.

## Targets (in order)
A. **Every disorder.** Extend the two-sided bound log(JT_f(d)) = Θ_h(√d) and Q_d(∞) = Θ_h(β^{d−1} d^{−2}) from
   0 < h ≤ 1/16 to every fixed h > 0, with explicit constants (they may be terrible). REVIEW20 says where
   h ≤ 1/16 is used: the explicit geometric upper bound and the volume-uniform fractional moment of an
   exterior column (a_s = h^s c_s < 1 at s = 1/2). Replace these by estimates valid at every h (on the chain
   a transfer-matrix or Furstenberg-type positivity is available at every disorder; anything used from the
   literature must be cited exactly, with the level of reading, and enters as an input). In particular the
   statement must cover the project's benchmark ratio σ/J = 2.309 on the chain.
B. **The sharp plateau asymptotics.** Is there a constant: Q_d(∞) β^{−(d−1)} d² → 𝔠_h as d → ∞, at fixed
   h? Identify 𝔠_h (energy integration of a local limit theorem for the marked walk should give d^{−3/2} from
   the bridge constraint times d^{−1/2} from the energy; the constant involves the eigenfunctions of the
   critical transfer and the curvature in energy). Prove it, or prove it modulo one named estimate.
C. **The profile (17).** REPORT20 section 8 item 3 and REVIEW20 section 4 ⟨1⟩6 say exactly what separates
   the auxiliary bridge from the physical law: the cyclic cut average (the sum Σ p_i/(1+p_i) depends on the
   heights), the open endpoint densities, the norm contributions of the two leads, the energy integration.
   Attack these one at a time: which of them change the limit law of the normalised range, and which only
   the normalisation? If the limit is not the Brownian-bridge range law F, say what it is (a size-biased or
   tilted bridge functional?) and prove that. A proof of (17), a proof of a different explicit limit law, or
   a proof that the normalised fraction has a limit that is a functional of a Brownian bridge together with
   an explicit description of the functional, are all results. The moving-width quadrature of the Riccati
   representation may be used to discover which (deterministic computation; label it; it decides nothing).
D. **Consequence for the square lattice.** One paragraph, no more, with proofs only if short: what of A–C
   survives for a strip of finite width (the companion REPORT21 treats strips; do not duplicate it).
