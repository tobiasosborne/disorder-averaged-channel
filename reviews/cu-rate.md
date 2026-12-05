# cu-rate

## Verdict

REVIEW25 summary table, target 4 (Effective convergence rate, §5): "CORRECT", "Dyadic majorant and explicit power at fixed disorder and radius in the confinement regime." Audit §2 ("§5 steps 1–4", table rows p-rate 1–3 and p-rate 4–5 with p-window 1). Accepted statement 4 of §7.

## Repairs

None required. The node follows the referee's single-power prefactors of §2 (the paragraph after "§5 steps 1–4"), steps 1 to 4 of the report plus the referee's step 5.

## Gaps

- The hypothesis (H) is the transcriber's way of writing the report's "assume (4.1) on hypercubic patches ... or the accepted planar certificate" and the referee's "use any parameters of statement 3 on the lattice and its patches". In dimension two it holds by h-spatial (c) (not cited, because (H) is the hypothesis).
- The half-space prefactor C_half in (c) is the transcriber's literal rendering of the referee's sentences.
- The exponent gamma = 1/[64(A_0+10)] is astronomically small; the node asserts a power and no sharper rate. The L^p refinements of the window rate are unused.

## Checked

The constants A_0 = 10m(4m)^m at m = 12 (A_0 = 120*48^12 = 17950481171770528235520) and 64(A_0+10) = 1148830794993313807073920 were recomputed by the transcriber and agree with the report and the referee. REVIEW25 §2: dyadic comparison, growth calculation, transfer rows. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item C1 (REVIEW_T3 lines 383 to 398). Verdict: "CORRECT". The half-space time prefactor of part (c): for x_j = 2^j u the j-th summand of Z(u) is at most A_Z W(x_j)^{8D} x_j^{-2 gamma}; with N(u) <= w_theta W(u)^D this gives N Z(u) <= w_theta A_Z sum_j W(x_j)^{9D} x_j^{-2 gamma}; the bound W(x) x^{-gamma/p} <= 1 + log 2 + p/gamma; the two tails 2 U e^{-theta L/2} <= 2 U u^{-gamma}; "There is one extra factor w_theta from N(u) in addition to the factors already in A_Z." The referee confirms the formula of the node as the transcriber's rendering. No replacement; a sentence was added to the owner's remark.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
