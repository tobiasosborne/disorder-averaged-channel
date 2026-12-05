# zb-energy

## Verdict

Verdict table row 6 (REVIEW42 line 12): "6. Energy resolution | CORRECT AFTER REPAIR | Specify the local range of the modulus and justify passage of the energy projection to infinite volume for the stated bounded energy sets. Both repairs are given below." Section 5 (lines 86 to 103). Accepted statement 6 (line 150): "For any fixed finite template, 0<s<p<1, the all-depletion score tends to zero as |E| -> infinity and obeys the explicit modulus in section 5. On a bounded Borel set I covered by finitely many certified bands with a common s and per-band b_s(S(E),E) <= q(E) < 1, q(E)>0, the infinite-lattice mean square escape for the energy-projected initial vector obeys, at every t, E||1_{B_R^c} e^{-itH} 1_I(H/sigma) delta_o||^2 <= M int_I 4h^s C_s (2r(E)+3)^2/(q(E)(1-q(E))) q(E)^{d/(r(E)+2)} dE. Different exponents on finitely many bands give the Minkowski sum of the individual square-root bounds before squaring. A positive integrable envelope with rates a(E) >= 0 and essentially positive weight has logarithmic rate ess inf_I a, including zero."

## Repairs

(1) The range of the continuity estimate (lines 90 to 95): the substitution eps = |E-E'|^{1/3} needs Delta = |E-E'| <= 1; the referee gives |b_s(S,E) - b_s(S,E')| <= F{Delta^{s/3} + 2 C_p^{s/p}(4Mn)^chi Delta^{chi/3}} for 0 < Delta <= 1, with F = h^{2s} C_s |d_e S^+| |d_e S|, zero at Delta = 0 and the uniform bound 2 F C_s at Delta > 1. Applied in the statement (b) and in step <2>2 of the node. (2) Passage of the energy projection to infinite volume (line 97): finite unions of intervals (endpoint masses at the root vanish almost surely), then bounded Borel sets by compactly supported continuous g_j with ||g_j - 1_I||_{L^2(dE)} -> 0 and the root averaging bound M ||g_j - 1_I||_2^2. Applied in step <1>3 of the node. The referee also gives the limit of the positive envelope (line 99) in the form lim -d^{-1} log int g e^{-d a} = a_*; applied in part (d). Both repairs are recorded in the remark Repair of the node.

## Gaps

The finite-subcover conclusion for strict contraction of possibly different templates on a compact set is endorsed in line 95 but is not among the accepted statements; the node records it in a remark. The comparison with `h-bands` is context only (line 121). For a bound on the total escape the bands must cover the retained window (line 97); the node states only the energy-projected bound.

## Checked

No computation: the referee read and repaired the argument. Line 88: for |E| > 8h each moment is at most (|E|/2-4h)^{-s} + C_p^{s/p}(2n e^{-E^2/8})^{1-s/p}. Lines 90 to 95: the bound (1) of the node. Line 97: the passage to infinite volume. Line 99: the two-sided estimate giving ess inf a.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
