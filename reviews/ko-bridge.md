# ko-bridge

## Verdict

REVIEW40 verdict table, row 4 (line 10): "**CORRECT AFTER REPAIR**. **(d) FALSE** as a uniform per-hop rule or an exact channel replacement, and false as a universal linear-in-b necessity. Accept the exact correlated factor and both comparison bounds in D. The proof of failure of exact equality of the averaged channels is added in §5, independently of the timed-path example." Detailed audit: §5 (lines 107 to 145): §6 ⟨1⟩1–2 (lines 109 to 118), ⟨1⟩3 (line 120), ⟨1⟩4 (line 122), "Additional repair for exact averaged-channel equality" (lines 124 to 134), ⟨1⟩5 and ⟨2⟩1–2 (lines 136 to 145). Accepted statement D (§7, lines 221 to 245).

## Repairs

1. Added by the referee (lines 124 to 134) and applied in the node (part (e), step ⟨1⟩5): the matrix-entry estimate showing that exact equality of the averaged channels F_N and Φ_t^{(J')} fails on every bounded-degree graph with an edge, for N ≥ 1, 0 < b ≤ 1/2, 0 < a ≤ [4608 D²(1+log N)]^{−1}, with the lower bound ab/(96π²N²), and the countable exceptional set of a for fixed b.
2. (lines 122, 138) The two comparison channels are distinguished: reduced hopping J' = J e^{−b/(π²N)} (parts (d), (e)) and the original hopping J (part (f) and `o-truncation`); "The original approximation with hopping J and the approximation with reduced hopping J' are different channel comparisons". Applied in the remarks *Repair* and *Scope*.

## Gaps

- The estimates (17) and the fixed-path error need distinct interior jump times; they are not uniform under collisions (part (c)).
- The bound (19) of the report carries the factor e^{2L}; a polynomial in L is only conjectured (REPORT40 §8 (d)), recorded in `ko-open`.
- No sharp mode count at fixed h = J/σ and t → ∞ follows (REVIEW40 line 145).
- The induced-trace-norm version of (19) is not proved.
- The comparison with the original channel via `o-truncation` (a)–(c), (e) and the lower bound ab/(10π²N) belong to that node; the referee only restated their scope (lines 136, 157).

## Checked

- REVIEW40 §5 (lines 110 to 122): the representation of the Gaussian factor and Parseval tail, the order-m majorant (2L)^m/m!, the bounds on H_N, the constants 2m/[N(N+1)] and (4m²−2m)/[(N+1)²δ_*], the close-hop ratio π²/(2N) < 1/2 for N ≥ 10, the expectation bound with K_N = (1+log N)/N², and Σ m² u^m/m! = (u+u²)e^u at u = 2L.
- REVIEW40 §5 (lines 124 to 134): the one-hop coefficient, d_N ≥ 1/[2(N+1)²], the integration by parts for w_b, the bound 1/(8N²) − 1/(27N³) > 1/(16N²), the higher-order bound (u+u²)e^u − u ≤ 3u² for u ≤ 1/3.
- REVIEW40 §6 (lines 149 to 156): the author's script reproduced the simplex moment in (19) and the ordered time-volume factor in (20); the referee independently checked exact inequalities used in the channel counterexample. Identity and exact-inequality checks; the small finite graphs check algebra only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- KO2 ((e), the countable exceptional set): CORRECT. No change.
