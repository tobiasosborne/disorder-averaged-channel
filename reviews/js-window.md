# js-window

## Verdict

REVIEW36 verdict table, item 2 (line 8): "**CORRECT**. The original-square ratio has the stated prefactor and linear loss." Detailed verification: section 2 step 2 "Joining and the source of the exponential cost" (line 66). Accepted statement 2 (REVIEW36 section 9, lines 189-194): with the constants of statement 1, I = [-2,2], v_n = 1 + 2M(2n^2+1), n >= n_1 of sr-window (d), b = 2,3, the ratio of int_I q_{bn} to int_I q_n^b is at least c_- e^{-bn(theta_+ - theta)} / (1024 (bn)^2 v_n^{b-1} C^b (1+sqrt n)^b).

## Repairs

None required. The node writes the floor at bn (Q_{bn} >= c_- e^{-theta_+ bn}/[128 (bn)^2]) as step 1, using the Abel floor at the right endpoint which the node js-enclosure records as its part (c); the referee states it in section 2 step 1 (line 64) and uses it in step 2 (line 66).

## Gaps

- The ratio is a lower bound with a linear loss; it is not a summable-loss estimate: the cost divided by n tends to b(theta_+ - theta) > 0, so each tail supremum in jc-criterion (1) is bounded below by a positive constant (line 66). Whether the loss can be improved is open (js-open).
- The comparison with jc-window is for the novelty claim only; its quotient proof was reproduced with the new constants (line 158).

## Checked

- 4 x 2 x 128 = 1024. The quotient proof of jc-window reproduced by the referee with the new constants (REVIEW36 section 7, line 158). The deterministic scripts of section 8 check constants and finite identities only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
