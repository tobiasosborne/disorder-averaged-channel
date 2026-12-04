# d-windows

## Verdict

REVIEW17 summary table (line 8), item 2: "CORRECT. The growing-window asymptotic holds along every JT→∞. Ordinary windows also converge in diamond norm at each fixed σ/J ≥ 11.85, with (9a). The microscopic distance and its absolute error hold on the lattice." Detailed verification: §4 (lines 85-103): "Steps 5.1–5.2" (lines 87-89), "Steps 5.3–5.5" (lines 91-93), "Step 5.6" (line 95), "Step 6.8" (line 97), "Steps 6.9–6.10 and 6.6" (lines 99-103). Second accepted statement (§8 item 4, line 163): "For 0<h≤1/11.85 fixed and x=σT≥2, ‖Φ̄_T−Φ_∞‖_◇ ≤ 2Σ_{k≥0} g_{2^k x} ... For 0<h≤2^{-64}, x≥2 and any integer L≥40, the strong-disorder window error about Δ+p Σ_e S_e is bounded by (9) with (5),(6), and G_N can be reduced to the minimum with (14a) for 16h≤r≤1. These bounds are uniform on finite induced patches. Along every h↓0, JT→∞ the error is o(h) ..."

## Repairs

None required. At line 95 the referee records the growth of the polynomial factor of g_y ("at most (1+log(2y))^{23/2}") as the check of summability; the node records it in step <1>6.

## Gaps

- The nonlocal identity part visible at J=0 decays only as 1/(σT) (REPORT17 §11 item 3); a sharper window-to-plateau bound is a conjecture of the report's author (70%), not refereed.
- (9a) holds at fixed h with no uniformity in h.
- The use of the Combes-Germinet-Klein estimate: the referee checked Theorem 2.1 and Appendix A of the cited full text, and the report gives a direct proof of the one-interval case (line 91).

## Checked

- The estimate E[n_I(n_I−1)] ≤ (NM|I|)² against Theorem 2.1 and Appendix A of Combes, Germinet and Klein, including the bounded-density normalisation (line 91).
- Threshold arithmetic of the four time ranges (lines 99-101): r = h(1+ℓ)^6 satisfies 16h ≤ r ≤ 1 at ℓ = 64 log 2 and e^{-ℓ}(1+ℓ)^6 decreases for ℓ > 5; the layer-cake integral of min(r, 2/(xy)) over 0<y<1 is at most (2/x)[1+log_+(xr)].
- No computation of the window errors themselves; the estimates are analytic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
