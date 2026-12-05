# cu-diamond

## Verdict

REVIEW25 summary table, target 5 (Diamond expansion and matchings, §6 steps 2–6): "CORRECT", "Countable bounded-degree simple graphs, with (6.1), and 2D perfect matchings on the full lattice." Audit §3 ("§6 steps 1–2", "§6 steps 3–4", "§6 steps 5–6" and the transfer table). Accepted statement 5 of §7.

## Repairs

None required. The remainder is written E_b(h) in the node, the report's D_b(h), because D is the dimension.

## Gaps

- Part (e) (the volume comparison (6.3)) is included although the wording of accepted statement 5 does not list it; the referee verified it in §3 ("§6 steps 3–4"), and later nodes (cu-fixed-distance, cu-window) use it.
  The referee's lines (REVIEW25 §3, paragraph "§6 steps 3–4", REVIEW25.md line 88): "In (6.3) use the positive-width root pole with response w. The normalized response vector and log Poisson width have derivative norms at most one. Gaussian location smoothing and the norm of the root coupling yield the displayed Lipschitz bound, including signed self-adjoint tests. [...] Cauchy–Schwarz in the field and the edge sum gives the factor h^{s/2} sqrt((2bh^{L/2})(bN_L)(2c_s)). [...] For graph balls, N_L <= (2b)^{L+1} and K' = bh + sqrt(L) gives a vanishing bound. Testing P_j or (E_ij+E_ji)/2 with input P_i transfers the two edge moments, including the signed moment." Also §4, "§7 steps 1–3" (line 113), uses (6.3) at L = 8(m+3). The referee does not print the whole display (6.3); the prefactor 2K'(6+2h sqrt b) and the term 4e^{-(K'-bh)^2/2} are those of the report. Accepted statement 5 does not list (6.3) (see the audit, Unresolved).
- The trace-norm reading of (c) is the transcriber's: a site of maximal degree attains the leading norm without a reference system.
- The remainder is o(h) uniformly for fixed b; for large b the threshold h <= (16b)^(-128) is extremely small.
- The proofs of d-structure, d-four-site, d-plateau, s-remainder and s-distance are reused at new parameters (remark Transfer).

## Checked

REVIEW25 §3: the geometric-sum formula for the remainder; the closed form of E_b(h) was recomputed by the transcriber (L_c(40)^4 = (2b)^324, the sum 8(2b)^324 h^5/[1-(2b)^8 h^(1/8)]) and agrees. The matching identity for the 2D classes on Z^D. No computer check beyond the algebra.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
