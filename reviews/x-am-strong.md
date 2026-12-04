# x-am-strong

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D2.md`, table row `x-am-strong`, and section `x-am-strong`): "Parts (a)-(l) with the bridge-bound wording, notation, bulk scope and locality repairs below." The referee checked AM-1 to AM-12 against Register section 3, `Anderson_Model_full.md` sections 1 to 8 and the appendix, the companion `Polynomial_Window.md` and `Dressed_Window.md`, and the Kurecic-Osborne signs against the supplied PDF. The status column is not changed by this record.

## Repairs

Each repair of the referee and where it is applied in `nodes/x-am-strong.tex` (all applied):

1. Part (b), last sentence: "The right-hand side of (2) can exceed 1 at finite order", with the reason (for fixed t > 0, n_0 the right-hand side tends to e^{2Jt} > 1 as sigma tends to infinity; the proof gives no example of an approximation value exceeding 1). Applied in the statement of (b) and in the remark on the scope of the rows.
2. Part (d): the exact threshold B_{2,2} = 1 at a = 0 on Z^2 is sigma/J = 8 sqrt(2 pi)/3^{1/4}, about 15.24; for escape through radius R, r = R + 1, the exact strict criterion is sigma/J > 8 sqrt(2 pi) exp(8a/r)/(r+1)^{1/(2r)}, "in place of the approximate 15-20". Applied in the statement of (d) and in the register-arithmetic remark.
3. Part (f): trial vector written xi_j(h) = sum h^n xi_{j,n}, symbol v_j kept for the scalar field. Applied in steps <1>1, <2>1, <2>2 of the proof of (f); also "almost surely nonzero denominators are differences of two fields in finite balls", the error O(h^2 + a h^{n_1}) = o(h), degree zero (losses vanish identically), infinite mean and no uniform integrability.
4. Part (i): explicit tail bound at m_0 = 4, C Q^4 (5 - 4Q)/(1 - Q)^2. Applied in the statement of (i).
5. Parts (k) and (l): scope "bulk site with both exterior spectator sites present for each incident bond" (an open chain containing the sites -2, ..., 2 after centring). Applied in the statements of (k) and (l).
6. Part (l): "dressed projector" replaced by "dressed observable" (leading term Z is an involution; the cancellation proves a commutator bound for Q_* without a projection identity). Applied in the statement of (l).
7. Part (l), proof of the chain theorem: the two places using G for the total moment errors read C_{k,v} (steps <2>1, <2>2 of step <1>4). The conditional Gaussian bounds keep the absolute constant G.
8. Locality repair for (k) and (l): inserted once at the infinite-volume step <1>5 of the proof of (16) and referred to from step <1>5 of the proof of the chain theorem of (l). It removes the hidden citation of the factorial locality lemma IC-3; the remark on the hidden dependency is replaced by a remark recording that the dependency is gone.
9. Explicit constants: the density bound (2 pi sqrt 3)^{-1} e^{-(s^2+u^2)/6} and the logarithmic integral bound 2d[1 + log(1/d) + 3] <= 8d[1 + log(1/d)] in step <1>4 of the proof of (16); the envelope f(u) <= 2(1 + M^2)/(1 + u^2) and flattening cost 8 zeta (1 + M^2) h^2/sqrt(pi) in the proof of (17); the explicit uniform constants of the proof of the chain theorem (new step <1>6, with sub-steps <2>1 to <2>7, and the statement of (l) pointing to it); the explicit window 0 < h a-bar L_h <= (1 + 4M)^{-2}. The statement of (k) says that explicit admissible constants for (16) are given there.

## Gaps

- The referee notes that the node omits the ring-trace estimate, the physical density rescaling and moment check, and the cutting-window rare-event corollary of the manuscript. The referee's own arguments for the omitted ring check and for the omitted rare-event statement of (k) are in the referee report and are not transcribed.
- The square-lattice arithmetic is from the register.
- The remarks on the polynomial time range and the Cesaro order of limits have the same scope as the source.
- The constants of (17) are not explicit; the explicit constant of the referee is for (16) and (18) and for the error of (l).

## Checked

- The referee checked the cited Kurecic-Osborne signs (their Eq. (37), Supplement Eq. (118)) against the supplied PDF.
- The referee's text derives, step by step, the Poisson-tail bound in (b), the Gram determinant r + 1, the density-flattening bound, the threshold 8 sqrt(2 pi)/3^{1/4} (about 15.24), the tail coefficient 4/pi^{3/2} and the explicit constants of (l); the report does not say that any of these was reproduced by a separate computation. No sampled number enters.

## Scope of this record

The referee read the node file and its source; the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
