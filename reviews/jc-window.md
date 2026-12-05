# jc-window

## Verdict

REVIEW35 verdict table, item 1 (line 9): "CORRECT ... The joining ratio has a linear log loss. The two-sided energy restriction holds at the stated threshold." Detailed verification: section 1.3, last paragraph (lines 65-66, display (3.4): "The positive coefficient of n remains at each fixed h") and section 2 "Narrower energy window, 3.1" (lines 79-102), steps 1-3. Accepted statement 2 (REVIEW35 section 8, lines 254-263): for n >= n_1 and b = 2, 3, R_I(n,b) >= c_- e^{-bn Delta_h}/(1024 (bn)^2 v_n^{b-1} C_*^b (1+sqrt n)^b); with J_h = [-100 sqrt(log l/l), 100 sqrt(log l/l)], Theta = -log b_* + 20 log l/l, delta_h = Theta - theta_0, C^dagger = C_* with every theta replaced by Theta, D_tail = 256 4^5 49 C^dagger/c_-, n_J = ceil(max{n_1, (13/delta_h)^2, (2/delta_h) log^+(2 D_tail)}) one has R_I/2 <= R_{J_h} <= 2 R_I; "In fact each of the two retained fractions lies in [1/2, 1]." The pair-test proof of r-upper 1.6 with the changed test of section 2, r-floor, y-certified (c),(d) and sr-window (b),(d),(e) are used.

## Repairs

None required to the claim. The referee supplies the transfer of the pair test of r-upper step 6 (lines 81-83: density at most M e^{-E^2/8}, fraction > .95, factor 1 - E^2/16, excursion count, 50 l^{-27/8}) and the weighted contraction (line 85), which the report says "as in". The statement of the node is the referee's: each retained fraction in [1/2,1] and R_I/2 <= R_{J_h} <= 2 R_I for the original squares, with a threshold depending on h. The node states that the loss in the exponent is linear in n and that this bound does not give the existence of the rate (REVIEW35 lines 65-66 and 243).

## Gaps

- The bound (3.4) has a positive linear coefficient of n in the exponent at each fixed h; it does not meet the summability test of jc-criterion. Joining with square-root loss is open (jc-open).
- The statement is for the original squares at one fixed h; the threshold n_J depends on h (line 102).

## Checked

- delta_h = Theta - theta_0 = 8 log l/l > 0; (13/2) log n <= (13/2) sqrt n <= delta_h n/2 for n >= (13/delta_h)^2; 4^{2p-1}(7n^2)^{p-1} 128 C^dagger n^2 (1+sqrt n)/c_- <= D_tail n^{13/2}; 25^{40} < (10^7)^{31}; band contraction at most (25/2) l^{-31/40} < 1/2; 1152 l^{-23} < 1/2; exp[1/5 + 40 log l/l] < 2 (lines 79-102). Exact arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
