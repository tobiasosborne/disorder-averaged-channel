# q-ladder

## Verdict

REVIEW21 verdict table (line 12), item 6, "Stationary transfer and ladder obstructions": **CORRECT**. Detailed verification: "§4 steps 5–6 and §8 steps 1–3" (line 42) and the paragraph beginning "On the clean two-row example the two traces are 1 and 3" (line 44); accepted statement 7, second to fourth sentences (line 189): "At W = 2 a bounded marked trajectory can coexist with transfer norm at least [(3+√5)/2]^n. At fixed 3m−1 ≥ 5 columns the two modes of §8 can have arbitrarily small gap … with the stated nonvanishing mark and bounded radial ratios. The finite elimination statement and real two-port identities (18)–(20) also hold as scoped above."

## Repairs

- None. The referee adds the proof of the endpoint-sine and two-column radial bounds ("the squared sines are 0 or 3/4 and the smaller squared transverse component exceeds 3/8", line 44), which the node uses in step ⟨1⟩2.

## Gaps

- The two-port identities (18)–(20) are proved in `q-rate` (the node's part (d) restates them by reference and depends on `q-rate`); the overlap with the row `q-rate` of NODEMAP is resolved that way.
- The obstructions are deterministic statements about configurations in the Gaussian support; for fixed m they hold on a Gaussian-positive open set (line 44). The example does not compute the weight of the exceptions in the annealed plateau (REPORT21 §8 step 2).

## Checked

- REPORT21 §14 item 1 verifies, in exact rational arithmetic on a five-column ladder, both eigenvectors used for the small-gap example and the identity 2(√(h²+ε²) − h) = 2ε²/(√(h²+ε²)+h) at ε = 1/20; the referee reran it (line 165). Finite deterministic matrices; identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
