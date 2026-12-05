# ft-enclosure

## Verdict

Verdict table rows 1 and 2 (REVIEW30 lines 7 and 8): "1. Width at most 0.009999983 through 4.629085 | **CORRECT** | The upper endpoint bounds the interval supremum. The exact lower function is valid through 4.7." "2. Wider enclosures through 9 | **CORRECT** | All fourteen entries are upward-rounded bounds on the interval suprema. The two positive lower functions cover the full range through 6." Sections (c) "§3.3 step 4" (lines 54 to 59: the lower functions), (d) (lines 61 to 95), (e) "Table and widths" (lines 97 to 99), (f) (lines 101 to 105), (h) (lines 125 to 127). Accepted statement 1 (lines 131 to 141): "Finite-time enclosure. On the infinite square lattice for $J>0$, iid standard Gaussian $v_x$, $\sigma/J=2309/1000$ and a launch at the origin, the following $U(T)$ bound $\sup_{J|t|\le T}P_{10}(t)$. For $0\le z\le4.7$ the lower bound is $L_{143,4.7}(z)$ defined in (c). For $0\le z\le6$ one may use $L_{233,6}(z)$, and $0$ is valid at every time. The two positive functions satisfy the exact $10^{-320}$ and $10^{-608}$ lower floors on the intervals in (c). In particular the interval widths are at most 0.009999983 through 4.629085, 0.019650379 through 4.85, and 0.244507900 through 6." with the table of fourteen pairs.

## Repairs

None required (rows 1 and 2 are "CORRECT"). The repairs of the method (the closed generator and the range bound) are those of `ft-certificate`. One discrepancy found by the transcriber, not a repair of the referee: see Gaps.

## Gaps

(i) REVIEW30 (c), line 47, prints the denominator of $A_2=\|\mathcal L b_{\mathrm{cur}}\|^2$ as `1250000000000000000000000000000` ($1.25\cdot10^{30}$), the author's file `gram.out` as `1250000000000000000000000000000000` ($1.25\cdot10^{33}$); the numerators agree, as do $A_1$ and $A_3$. Only the second has the size of a norm squared; the node records the value of `gram.out` and the review's string in the remark. The numbers appear in no statement, but they enter the computation of the table's endpoints through the current budget of ft-certificate (e); the endpoints are those of the author's files, computed with the value of `gram.out`, and the referee's `independent_current.py` asserts that its own exact triple equals `gram.out` (owner's note of 2026-12-05, after `consolidation/audit/ft.md`; the earlier sentence here, "The numbers do not enter the table", was wrong). (ii) The referee's sampled means (lines 75 to 86) are on a finite patch, with a different disorder sample and floating-point propagation, and are diagnostics. (iii) The lower floors are the author's exact factorial comparisons (`floor.py`, `floor.out`), replayed inside `reproduce.sh`; the review gives no separate derivation of the two floors beyond "exact factorial comparisons at 17/4 and 111/25" (line 59). (iv) No new plateau bound (line 127). (v) The near-edge witness at 4.62909 gave 0.010000140 and the trial-payoff intervals are diagnostics, not an optimal horizon (line 71).

## Checked

Line 63: full replay of the author's `reproduce.sh`, residual file `refined.out` and `final.cert` byte for byte. Line 65: orbit counts 2,115,612, 8,341,067 and 6,225,455. Line 71 (the referee's words: "I wrote an independent scalar implementation, independent_row.py. It imports no author code."; the word "rational" is not in the review: the script is written with Python `Fraction` and integer square roots, which the auditor read in `review30_scratch/independent_row.py`): `independent_row.py` gives 9999983 units of $10^{-9}$ at $T=925817/200000=4.629085$ and agrees on all fourteen rows; at that horizon the doubled trial payoff plus charge lies in $[0.008427532,0.008427533]$ and the doubled charge is at most 0.001167024; at 6 the corresponding interval is $[0.227008820,0.227008822]$; the frozen witness at 4.62909 gives 0.010000140 (`independent_row.log` lines for $T=17/4,\dots,9$). Line 59: the brackets $1162648519961/176769500000000$ for $(143,47/10)$ and $933381/646250000$ for $(233,6)$. Line 73: comparison with `z-finite-time` at 4.25 (0.002902765 against 0.009992392) and 4.44 (0.005559749 against 0.019453561), improvements 0.007089627 and 0.013893812, horizon of width 0.01 grown by 0.379085. Line 67: exact integer, rational and upward-rounded arithmetic; no floating-point number enters any certificate inequality. Lines 75 to 86 (sampled): six sampled means below the certificate by more than one standard error.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item F1** (section "F1. The current norm and the fourteen upper endpoints"). Verdict: CORRECT. Statement change: no change of statement (REVIEW30 has a denominator typo).

- Repair and where it landed: none required; one sentence added to the remark `Data of the current budget` of `ft-enclosure` and to the Reading remark of `ft-certificate`.
- Checked by the referee: the referee recomputed ||L b_cur||^2 exactly from the frozen witness (unnormalised monic probabilists' Hermites, squared norm prod n_y!): 12708378028933451739607764356846392/10^34 = 1588547253616681467450970544605799/(125 10^31), which is the value of `gram.out`; the denominator printed in REVIEW30 (c) is a misprint, smaller by the factor 10^3. `theory/large_t/reviewT4_scratch/check_t4.py` (3751 input keys, 25579 nonzero output keys) and the independent `independent_current.py` reproduce the Gram triple and all eighteen rounded affine budgets; the full author replay rebuilt the 60-cell forward/backward residual file byte for byte and reproduced `final.cert` byte for byte (`theory/large_t/reviewT4_scratch/replay30-full.log`); the scalar replay and the independent endpoint implementation reproduced all fourteen upper endpoints, compared with the node at exact 10^-9 resolution.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
