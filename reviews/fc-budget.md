# fc-budget

## Verdict

REVIEW38 verdict row 4 (line 14), "**CORRECT**" ("$P_{10}\le0.198652972$ through 6, largest prefix, six correctors"); section 1 steps 1 and 2 (lines 26 to 50: "Domain and the new current inequality" and "Exact costs and averaging"). Statement for the record 2 (line 210): "**Checked, current budgets.** For any time cell with hypothetical mean squared $J$-time $m$, including evolution paused at any earlier target, the mean instantaneous horizontal second moment is at most $F(m)=\min(Aa\,m+(B/12)b_0)$, with the six exact upward pairs in section 1, the eighteen previous pairs and the nine sinc choices in section 1. The pointwise version takes $m=z^2$. Uses `k-moment` (a), `ft-certificate` (e), `z-finite-time` (b) and the frozen prior lines checked in `ft-enclosure`."

## Repairs

None required. The domain argument is that of `ft-certificate` (e) (line 26). The referee's addition to the report, the weighted Cauchy-Schwarz proof of the scalar factor $\mathrm{sinc}^2x(A^{-1}+4x^2/B)$ (lines 28 to 32), is transcribed in step $\langle1\rangle1$.

## Gaps

The eighteen earlier lines are those checked in `ft-enclosure` and `ft-certificate` (e); the referee did not recompute them here (line 45: "Adjoin the eighteen checked lines of `ft-certificate` (e) and `ft-enclosure`"). The analytic steps (domain, weighted Cauchy-Schwarz, interval test for $u\le4$ and the bound for $u\ge4$) were read. The floating-point search that proposed the correctors enters no inequality.

## Checked

Line 34: "The six lines below were reproduced by the author's verifier and by independently computing the left and right columns separately, subtracting and then evaluating the exact factorial-weighted quadratic norms." The independent script is `independent_current.py`; its output `independent-current.out` lists for the six corrector files (7, 12, 16, 20, 28, 32) the keys and the integers $10^{12}a$, $10^{12}b_0$ of the table of the node: 53980, 654812071405, 1405620890971; 69481, 604790253706, 1814193224320; 53982, 599582692342, 1967752802075; 219625, 534242511654, 2397832777687; 69815, 573211285579, 2362108308037; 53982, 580929625278, 2372752816117. The eight pairs $(A,B)$ of line 47 and 48: `independent_aux.py` prints "eight sinc pairs verified by exact multiplication". Line 153: the scalar replay of the author's script passed "the reported current lines and sinc envelope". Not recomputed: the eighteen earlier lines (see Gaps).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
