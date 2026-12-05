# r-floor

## Verdict

REVIEW22 summary table (line 7), item 1: "**CORRECT**." Detailed verification: section 3 "Step 1" (lines 68-77) and "Step 2" (line 79). Accepted statement 2, second paragraph (REVIEW22 section 7, lines 165-174): "For every l >= 128, define p = sqrt l, W = l p, a = v_* = l^{-2}, k_0 = ceil(100 p), Delta = l - 8x, zeta = e^{-10W}, g_* = 32 e^{-6W + l}, l_0 = 1 - 2Ma, t_* = zeta + 16 h^2/a, l_1 = (1 + t_*/a)^{-1}, b_1 = 4 M h Delta e^{-5 l^{-16}} (1 - 1/l), and c_- = zeta^2 h^{-2} e^{-3W} l_0^{8 k_0^2 + 4 k_0} l_1^{8 k_0} b_1 e^{-2(v_* + pi sqrt g_*)}. On the lattice at eta = zeta/2, A_d(eta) >= c_- [l_0^{4 k_0} l_1^4 b_1 (1 - v_*)^3 e^{-2(v_* + pi sqrt g_*)}]^d >= c_- b_*^d (e^{-12 x d/l}, l >= 1024; e^{-d}, 128 <= l < 1024). This uses the proofs of b-shell, b-walk and y-abel-lower, with the inequalities checked at l >= 128." The statement of the node is the floor only (the enclosure is `r-enclosure`).

## Repairs

None required. The referee's explicit values are written into the node: log(a/(4h)) >= .9 l, k_0 - 3 >= 90 p, the reconnection error (2/a) e^{10W - 81 p l} (line 68); chi_k, 96 h^2 l^2 <= l^{-8}, 3 l^{-4} + 98 h^2 l^8 <= v_*, the gradient sum 128 h^2 l^4 (1 + 4 l^{-6})/(1 - 4 l^{-6})^3 (lines 70-75); the metric singular values and the sum pi n sqrt(g_*) (line 77); the loss decomposition (line 79).

## Gaps

- `b-shell`, `b-walk` and `y-abel-lower` are stated at l >= e^{10000} (and with other parameters in the first two); the referee verifies their proofs at l >= 128 "without using their stronger disorder thresholds" (line 75) and says "The theorem statement of y-abel-lower starts at l = e^{10000}" (line 68). There is no separate referee report on those nodes at the new parameters.
- The width eta = zeta/2 depends on h; the node gives a lower bound at that one width only.

## Checked

- Shell sizes 2d + 4k and the exponent 4 k_0 d + 8 k_0^2 + 4 k_0; the reconnection error at most 2/a; the shift t_* = zeta + 16 h^2/a; l_1^2 per deletion (line 68).
- chi_k, the change 2 zeta of the segment operator, 2 h e^Delta = 2 l^{-8}, the density floor M e^{-5 l^{-16}}; the minor with q = e^l l^{-4}; the gradient sum (lines 70-75).
- The per-step loss: shell 647 l^{-3/2}, deletion 4 t_*/a <= 4 l^2 e^{-10 l} + 64 l^4 e^{-2 l}, height 2 pi sqrt(g_*) <= 36 e^{-5 l/2}, 8/l + 5/l^15 <= .064; at l >= 1024 the total is at most 12 x/l; on 128 <= l < 1024 it is below one (.45, .37, .016; line 79).
- The rational scripts of the author and the referee (REVIEW22 section 6) both passed. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
