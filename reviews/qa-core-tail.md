# qa-core-tail

## Verdict

REVIEW29 summary table, item 5 (line 13): **CORRECT** (``Separate quantum core and tail'', REPORT29 B.6, summary item 3): ``An exact symmetric broadcast of the postprocessed core/tail/blank channel exists at (5) for $0<h\le2^{-512}$.'' Audit: REVIEW29 §4, B.6 (lines 126–136). Accepted statement 4 (line 271). Direction (line 136): ``The pinching is a receiver postprocessing of the original plane channel. Antidegradability transfers downstream by applying the same processing to both broadcast marginals, and $Q$ is nonincreasing downstream. Transferring either conclusion to the original from this auxiliary channel would require the original to be a postprocessing of it. B.6 only uses the forward direction. In particular it cannot restore the core–tail off-diagonal block used in qc-reduction (f).''

## Repairs

None.

## Gaps

The node concerns an auxiliary channel; nothing follows for the original plane channel (REVIEW29 line 136). The postprocessing discards the coherences between the core, the tail and the six neighbours (REPORT29 §5 last paragraph). The tail weight bound $y\le h/50$ and the row bound of B.5 are used as sufficient conditions $4y\le1-z_c$.

## Checked

Exact register algebra (REVIEW29 lines 132, 254–257): the occupation partial trace and its right inverse (Gram eigenvalues $4/3,10/9,2/3$ with multiplicities $1,3,5$, norm $\sqrt{3/2}$), the core block of the leading model, and the broadcast marginals with a nondiagonal reference tail effect were reproduced by independent script; marginal entries, symmetry and normalisation of the extension were verified in the text (line 134). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q3** (section "Q3. The reflection and checkerboard transfer"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee wrote the transferred step: for an orthogonal receiver projection P commuting with the reflection R in x_1 = 1/2 and satisfying Z conj(P) Z = P, M = P_S E[U* P U] P_S satisfies M_00 = M_11, M_01 = M_10 = conj(M_01) (reflection) and M = Z conj(M) Z (field sign reversal with H(-v) = -Z H(v) Z), so M_01 = -conj(M_01) and M = (Tr M/2) I for either time law. `theory/large_t/reviewT4_scratch/check_t4.py` (item Q3/Q4: exact bond symmetry through order four) was run by the referee.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
