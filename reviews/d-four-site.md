# d-four-site

## Verdict

REVIEW17 summary table (line 7), item 1: "CORRECT. The signed edge expansion, explicit volume-uniform remainder, norm constant, site tests, coherence law and five-pinch channel all follow." Detailed verification in §3 (lines 65-83): "Step 4.1" (line 67), "Steps 4.2–4.3" (line 69), "Steps 4.4–4.6" (lines 71-75). The statements enter the record in the first accepted statement of §8 (line 155-161), which lists the constants K_*, B_*, b_* and the bound; the sub-estimates (four-site moments, neighbour pair) are verified in the paragraphs cited.

## Repairs

None required for these steps. The node follows the referee in two points: the bound on absolute four-moments is an expected bound (line 67: "the averaged absolute four-point bound is √B_* h^{n/8}"), and the neighbour coefficient √π/2 is the closed-form π∫ρ² (line 75).

## Gaps

- The assembly of the terms of b_* (the report says "These costs fit (3)") is accepted by the referee ("Both tails and this bound fit b_*", line 69; "the total fits b_* for all h ≤ 2^{-64}", line 73); no arithmetic beyond this is given in either document.
- The estimates are for h ≤ 2^{-64}; no statement for larger h.
- The step cites s-remainder (a), (d), (e), (f), (g) and s-distance (b), (e) as accepted/checked inputs (REVIEW17 §7, line 144); the node's dependency list names s-remainder and s-distance as nodes.

## Checked

- The value π∫ρ² = √π/2 was recomputed independently: bare edge detuning g_0 = v_i − v_j has density e^{-g_0²/4}/(2√π), the averaged two-level transfer factor is 2h²/(g_0² + 4h²), and after division by h the limit is ∫du/(2√π(1+u²)) = √π/2 (line 75).
- Numerical constants: c_{6/7} ≤ 1+14M < 7; 2.693851·7·h^{5/14} < 1 for h ≤ 2^{-64}; 2C_h√(2·2·324·5·2) < 1000 (lines 67, 71).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
