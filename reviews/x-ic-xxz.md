# x-ic-xxz

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D2.md`, table row `x-ic-xxz`, and section `x-ic-xxz`): "Parts (a)-(h) with the support restriction in (5), explicit bulk geometry and uniformity in the crossover." The referee checked IC-1 to IC-8 against Register section 4 and `Interacting_Chain_full.md` sections 1 to 6, its cutting and dressing sections, and the crossover and typical-sample sections. The status column is not changed by this record.

## Repairs

All applied in `nodes/x-ic-xxz.tex`:

1. Setting repair: both spectators present for each incident bond (a chain containing -2, ..., 2); part (e) requires -4, ..., 4; centred interaction differs by -2vN + v(n_left + n_right) and a constant; physical Pauli Z gives half the coefficient. In the setting sentence and the remark "Repair".
2. Part (a), (1)-(2): g <= 1 and g(u) <= A_M/(1 + u^2), A_M = 2(1 + M^2); flattening cost per singleton at most 4 A_M h^2/sqrt(pi), and for k >= 2 at most A_M^2 sqrt(pi) h^3/2. In the proof of (2).
3. Part (b), (3): the Gram determinant is the product over forest components of their numbers of vertices. In step <2>1 of the proof of (b).
4. Part (c), (4): the boundary iteration uses only the deterministic adjoint Duhamel formula; commutator costs at most twice the boundary norm; fewer boundary terms at a clipped boundary. In the proof of the lemma.
5. Part (c), (5) replaced by the version restricted to subsets of the retained bond set B, with the counterexample for B empty; the same restriction in the log-window singleton sum; the box argument with diameter 2m, the exterior spectators, the locality error m_0 log[m_0/(4e beta_v a)] = (m + 3 + o(1)) D_h, the window argument with K and c, and c = 0. In the statement of (c) and in steps <1>2, <1>3 of its proof.
6. Part (e), (8): the seven pairs, supports fitting in [-4, 4], use of the repaired (5) with m = 2, and the integrable envelope 2(1 + c^2)(1 - e^{-y^2})/y^2. In the statement setting and in steps <1>2, <1>3 of the proof of (e).
7. Part (g), (10): first sentence replaced by "Use the estimate of part (l) of x-am-strong with constants uniform on each fixed bounded set of v"; E Y = O(h) at k = 1 since I_1 <= pi; the Taylor bound a v^2/2 on the phase linearisation. In the statement and proof of (g).
8. Part (h), (11)-(12): the constant in (12) is strictly positive at cos^2(va) = 1; the limiting mean is infinite while (2) gives a positive order-h unscaled mean; fixed-time statements for the full normalised trace. In step <1>5 of the proof of (h).
9. The remark on the dependence between nodes is updated: the infinite-volume step of x-am-strong now has its own locality argument.

## Gaps

- The referee notes that the manuscript's longer-window arguments are not in this node (they are cited from x-am-strong), that the rare-event law and the literature comparison are omitted, and that the support coefficients are described as defined by a convergent formula where the manuscript calls them computable.
- No second-order coefficient was obtained from numerical data; the coefficients omega_S are defined but not evaluated.

## Checked

- The referee's text derives the weights and integrals of (f) (9 pi/128, pi/[4(4 + v^2)], pi/[16(4 + 4v^2)], the limit 19 pi/128 at v to 0, the merged value 3 pi/16), the crossover values B(0) = 3 pi/16, B(infinity) = 19 pi/128, ratio 19/24 and fractional decrease 5/24, and the isolated-bond arithmetic at u = 0, v = 1 (shifted time means 1/4, 1/2, 1/4, g mean 3/8, memory mean 5/8), the last stated as "This checks the calculation from the model"; the report does not describe a separate numerical computation. No sampled number enters.

## Scope of this record

The referee read the node file and its source; the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
