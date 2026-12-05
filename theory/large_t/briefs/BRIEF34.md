# BRIEF 34: the chain profile with an error bar: a rate of convergence, and uniformity in the disorder

Read `COMMON3.md` first. Report: `theory/large_t/REPORT34.md`; scratch: `theory/large_t/scratch34/`.

## State (refereed twice: REVIEW27, REVIEW27b; nodes `ch-leads`, `ch-crossing`, `ch-local`, `ch-plateau`,
`ch-marks`, `ch-shear`, `ch-profile`, `ch-open`; audit `consolidation/audit/ch.md`)
On the Gaussian chain at every fixed h > 0:
- `ch-plateau`: Q_d(∞) ∼ 𝔠_h 𝖻^{d−1} d^{−2}, with 𝔠_h given by (6) of the node;
- `ch-profile`: the Abel fraction at the width η_d = u h e^{−ξ s_h √d}/2 and the ordinary fraction at
  JT = e^{ξ s_h √d} tend to F(ξ) (the distribution function of the range of a standard Brownian bridge),
  s_h = 2√v_h, locally uniformly in ξ > 0; the quantiles log(JT_f(d))/(s_h√d) → F^{−1}(f).
- `ch-profile` (e) and `ch-open`: NO finite-distance error bound is proved, and there is no uniformity in h.
  The limits are obtained by compactness and by successive removal of boundary arcs.
- At strong disorder the profile with the scale ℓ√d was proved separately, as a joint limit (`u-strong`), and
  s_h/ℓ → 2/√3 (`v-curvature`).
- The only computed values (REVIEW27b section (f), floating point, d ≤ 48, h = 1000/2309) are far from the limit:
  fractions .272 and .770 at d = 48 where the limits are .0217 and .5. A deterministic test at large distance is
  being run separately (REPORT32, not yet available; if `theory/large_t/REPORT32.md` exists when you start, read
  it and use its numbers as a test of your formulas, labelled as that report's unrefereed numerics).
The author of REPORT27 gave subjective odds of 75% for a power-law error at each fixed h (REPORT27 section 10).

## Targets (in order)
A. **A rate.** Prove an explicit bound, at each fixed h > 0, of the form
   sup_{ξ ∈ [ξ_1, ξ_2]} |f_d(e^{ξ s_h √d}/J) − F(ξ)| ≤ C(h, ξ_1, ξ_2) d^{−α} (or with logarithms: say exactly
   which), with α > 0 explicit and C explicit in terms of the constants of the ch nodes, for all d ≥ d_1 explicit;
   the same for the Abel fraction (2) of `ch-profile`, for the plateau equivalent (|d² Q_d(∞)/(𝔠_h 𝖻^{d−1}) − 1|),
   and for the quantiles. Go through REPORT27 sections 5 to 7 step by step and replace each soft limit
   (compactness, "sufficiently large", dominated convergence, removal of arcs) by a quantitative one: the local
   limit theorem for the killed/conditioned walk on the cylinder with an explicit Berry–Esseen-type error
   (the spectral gap of the stochastic transfer and the regularity of its Fourier family are in `v-bridge`,
   `v-pinned`, `v-curvature`, `ch-local`), the boundary functionals, the shear comparison of `ch-shear`, and the
   passage from the Abel average to the ordinary average (a Tauberian step: say what its quantitative form
   costs; if it only gives a logarithmic rate, say so and prove that).
B. **The true size of the correction.** The computed fractions suggest a correction much larger than d^{−1/2}.
   Derive the leading finite-distance correction: is it a shift of the scaling variable,
   ξ → ξ − (a log d + b)/(s_h √d), coming from the polynomial prefactors and from the boundary layers (the
   endpoints of the bridge are not pinned at zero but at heights with finite first moments), so that the natural
   statement is f_d(T) = F((log(JT) − a_h log d − b_h)/(s_h√d)) + O(d^{−1/2})? If so, prove the corrected
   statement with its constants a_h, b_h (or prove bounds on them), because a centred statement with a small
   error is worth far more than an uncentred one with a large error. A proved two-sided bracket
   F(ξ − δ_d) − ε_d ≤ f_d ≤ F(ξ + δ_d) + ε_d with explicit δ_d = O(log d/√d) and ε_d is a result.
C. **Uniformity in h.** Is the convergence uniform for h in compact subsets of (0, ∞)? As h ↓ 0, with the scale
   s_h√d (and s_h ∼ 2ℓ/√3): prove a statement uniform on 0 < h ≤ h_0 that contains both `ch-profile` and
   `u-strong`, or say exactly which constant of the ch nodes blows up as h ↓ 0 or h → ∞ and at what rate (many
   of them are towers such as 𝖣 = exp(𝖡^{100}): the question is whether the blow-up is in the proof or in the
   truth).
D. **The constant.** Any certified enclosure of v_h, s_h, κ_h or 𝔠_h at h = 1000/2309 (interval arithmetic, script
   saved), or a proof of a two-sided bound in closed form. Even s_h alone to four certified digits is a result
   (the record has floating-point values only).

## Rules specific to this brief
- Every quantitative step is written out with its constant. "By the same argument with rates" is not a proof.
- If the honest rate from the method is logarithmic, state and prove the logarithmic rate, and say what would be
  needed for a power.
- Deterministic computations test formulas and are labelled; they prove nothing about the limit.
- If you find an error or an unjustified step in REPORT27 or in the ch nodes while making it quantitative, that
  is the most important finding of the report: state it first, with the exact location.
