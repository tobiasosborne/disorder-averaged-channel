# qa-annulus

## Verdict

REVIEW29 summary table, item 6 (line 14): **CORRECT** (``Annulus conditioning'', REPORT29 C, summary item 4): ``Conditional coherent information tends to one qubit per success with the bounds (8)–(9). The erasure completion at the certified radius is antidegradable and has zero unassisted quantum capacity.'' Audit: REVIEW29 §5 (lines 144–174), C.1–4. Accepted statement 5 (line 273). Line 174: ``The new conclusion relative to qc-conditioned is the coherent four-sided annulus, with a far-side error and the factor three in the tiny success probability. The method is inherited \ldots The one-qubit number concerns the normalised success channel.''

## Repairs

None of the mathematics. The referee adds the explicit rate $\mathfrak d_L=O_{a,s}(L^{-1/2})$ and the explicit inequality for $e_L$ at $L\ge\max(1,a^2)$ (REVIEW29 line 165), which the node states in part (c).

## Gaps

The one-qubit statement is per successful conditional use; the success probability tends to zero. The inherited bound $-h\ell/8$ of `qc-mixed` ``is inherited and does not settle optimised block codes''; the two-way assisted rate is ``a separate inherited result'' (REVIEW29 line 174). At zero time every positive-radius annulus has zero success probability (line 172).

## Checked

The referee recomputed the explicit prescription $L\ge\lceil65536(1+a^2+s^2+2a)\rceil$ term by term: the exponential term bounded by $2/65536$, the square-root term by $\sqrt{2/65536}$, the tilt term by $1/65536$ using $u_L\le1/(L+1)$, $q_L\le1/131072$, $2\mathrm ea/L\le\mathrm e/65536$, and hence $d_L<1/32$, $v_L'<1/961$, $p_L\le3(33/32)^24^{-L}<1/2$ (REVIEW29 line 167); the erasure broadcast was checked by identity (line 172). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q3** (section "Q3. The reflection and checkerboard transfer"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee wrote the transferred step: for an orthogonal receiver projection P commuting with the reflection R in x_1 = 1/2 and satisfying Z conj(P) Z = P, M = P_S E[U* P U] P_S satisfies M_00 = M_11, M_01 = M_10 = conj(M_01) (reflection) and M = Z conj(M) Z (field sign reversal with H(-v) = -Z H(v) Z), so M_01 = -conj(M_01) and M = (Tr M/2) I for either time law. `theory/large_t/reviewT4_scratch/check_t4.py` (item Q3/Q4: exact bond symmetry through order four) was run by the referee.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
