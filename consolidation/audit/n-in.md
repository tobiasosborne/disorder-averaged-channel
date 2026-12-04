# Audit of n-exp1, x-bench and the ten input nodes (pass 3)

ROOT = the project directory. Compile tests: `nodes/test.sh n`, `in`, `x` all print COMPILED with no missing characters and no overfull box wider than 5 pt (the single "undefined" counted by the script in `in` is a font-shape warning, not a reference).

## n-exp1: corrected

Method. The numeric tokens of all tables of `theory/large_t/EXP1.md` were compared by script with those of all tabular lines of the node (1,444 against 1,466 tokens; the difference is the node's split of two source tables and the en-dash ranges, a multiset comparison leaves only the table headers "10, 50, 90%", the range endpoints and the labels). All prose numbers were compared by hand and by token set: nothing in the node is absent from EXP1.md, except the sum 1,816 (= 1,024 + 512 + 240 + 40, computed, and not printed in EXP1.md). The summary.json, the four `results/s*.csv` and the three `results/paired_*.csv` were used to recompute: decay and its error at each disorder (0.5383 ± 0.0129, 0.2810 ± 0.0053, 0.1736 ± 0.0022, 0.0917 ± 0.0019); the open return and `P_10` with errors; `b = 2.4478 ± 0.0624` (sigma/J = 4, log law, p = 0.1112); bridge quantiles 1.054930, 1.223488, 1.420467 and ratio 1.168611; the 8.9 per cent (0.005589/0.062521 = 8.94) and 16.2 per cent (0.005807/0.035750 = 16.24) shifts and their errors 2.5 and 4.3 points; the 24.0 and 61.3 per cent shifts (0.012301/0.051270 = 24.0; 0.013825/0.022568 = 61.3). All agree digit by digit with EXP1.md. `0.416(21)` and `0.333(10)` are in EXP1.md and in `s2309.csv`/summary (0.41594, 0.02062). The slope pair 1.693 -> 1.839 (change 0.146 ± 0.014) is in EXP1.md; 1.839 is also in summary.json; 1.693 and the paired error were not located in the result files (they are computed in `analyze.py` and printed in a log that is not in the archive) and are left as in EXP1.md.

Sampled and not-refereed wording: statement opens with "Everything below is a sampled numerical result"; Scope remark ends "The report was not refereed"; provenance says "not refereed". Fit model: stated as in EXP1.md (GLS with 95 per cent off-diagonal covariance, centred bootstrap, floor 1/2401, Bonferroni 0.0125); nothing added.

Figure data. `paper/data/exp1_crossing.dat` (73 rows) was compared row by row, all 73, against `exp1/results/s{6,4,3,2309}.csv`, columns `log_t25, log_t25_se, log_t50, log_t50_se, log_t75, log_t75_se` rounded to three decimals: 0 mismatches. The header of the file says "copied from tables of EXP1.md" and the numbers equal both. `paper/data/exp1_plateau.dat` (73 rows) against the columns `plateau` and `plateau_se` of the same csv files, rounded to four (plateau) and two (error) significant figures as in the EXP1.md tables: 0 mismatches except the rounding convention of three rows at sigma/J = 6, d = 10, 11, 12 (file 0.000932, 8.1e-05; csv 0.00093166, 8.13e-05), which is the rounding printed in EXP1.md. The figure in `paper/figures.tex` reads columns index 1, 4, 5 of the crossing file (d, ln JT_{1/2}, error), which are the `log_t50` columns.

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead 4th argument (`\nref{w-crossing}`, `w-window`, `g-strip`, `s-numerics`) | brief rule 6 | the four nodes are cited only in the Check remark, not in the statement; dependency list must be empty | C | corrected: argument now `none`; Check remark reworded; row of `dagrows/n.md` now has an empty dependency cell. `dag.md` (owner file, not touched) still lists the four; `tools/dag.py check` reports "n-exp1: dependencies differ" until the row of `dag.md` is updated |
| statement (f), "bridge-range law of the dictionary" | EXP1.md "The supplied bridge CDF" | attribution to the dictionary is not in the source | C | corrected: "the bridge CDF supplied in EXP1" |
| Check remark: "the finite-volume escape is of order 0.4 and the thermodynamic limit is not verified to 0.01 by either family" | EXP1.md has no such sentence | claim added by the transcriber | C | corrected: replaced by a neutral comparison |
| Check remark: "listed as dependencies because ..." | -- | consequence of the dependency change | C | corrected |
| Scope remark: "the data establish finite-square crossing behaviour and plateaux on the measured ranges" | EXP1.md last section | sentence quoted as the node's own words; rule: no sentence may say a law is established | C | corrected: attributed to EXP1 and limited to values sampled on these patches |
| `reviews/n-exp1.md`, last section | -- | "The referee read the source report" although no referee exists | C | corrected |

All other numbers, the four distance-law verdicts per disorder (survives/fails, ranges d = 4-10, 4-16, 4-19, 4-26, d = 7 and d = 1 sensitivity), the test level 0.0125, the quartile-width table (all p-values), the dominant-gap table, the three patch tables and the numerical-audit constants: identical to EXP1.md.

## x-bench: corrected

Checked against SPEC.md (model, uniform law, secondary laws, grid, observable, compute rules), METHODS_TABLE.md (all 29 rows, half-width ranges, 5e-7, 3.3 and 14 CPU-hours, M22 values, 0.82, M29 inequality), EVAL.md (primary variants, rows present), FRONTIER.md (0.04, M11), NORTH_STAR.md (banner, section 1, rungs 1, 2, 6, sections 2 and 6, 54-74 per cent), README.md (693, 0.03-0.11, known limitations), and `bench/reference/reference.csv` read directly: 144 data rows, all `uniform`, all `rigorous-probabilistic`, samples 256 to 32768, no t = infinity; rows W = 4, R = 3, t = 8 (0.7256); W = 8, R = 3, t = 16 (0.4595, interval [0.4475, 0.4714]); W = 1, R = 10, t = 16, 64 (0.871, 0.969); W = 8, R = 10, t = 16, 32, 64 (0.0248 [0.0189, 0.0307]; 0.0707 [0.0578, 0.0836]; 0.1325 [0.1061, 0.1589]). 29 methods counted: 11 + 10 + 8. The twelve bookkeeping items were each re-found in the sources.

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (b): "$\sigma=W/\sqrt{12}$: $W=8$ gives" | NORTH_STAR banner | did not say that W/sqrt(12) is the standard deviation of the uniform law, nor that W = 8 means 8J | C | corrected: sentence added, "$W=8J$" |
| (d) lead-in to the table of values, and M22 sentence | SPEC.md s.1 | reference values quoted without saying uniform disorder at the point of quotation | C | corrected: "all for uniform disorder of width W, not Gaussian" added at both places |
| (e) M26 verdict "best certified finite-time tool" | METHODS_TABLE row M26 and scorecard | "best" is not in the table; the table says probabilistic, rigorous, finite times only | C | corrected |
| (e) M29 verdict "completely positive and exact at short time" | METHODS_TABLE row M29 | "exact at short time" not in table (it says CP and trace preserving at all times; accurate through t = 4, 1, 1, 1, 0.25 with one correction; Zeno freezing) | C | corrected |
| `reviews/x-bench.md` | -- | said "the referee read the source report", mentioned n-exp1 | C | corrected; mentions this audit |

Verdicts "best averaged closure for localisation, uncontrolled" (M12) and "not usable at W <= 16" (M23) are condensations of the table ("only averaged-class method still within 0.01 at W = 8, R = 0 to t = 64", "W = 16: not certified"); left, see below. The quoted `±0.003` for W = 4, R = 3, t = 8 is NORTH_STAR's; the reference.csv half-width is 0.0035.

## Inputs

### in-ko: faithful
Read pages 1-8 of the local PDF (text and supplement). Displays (20), (21), (22), (23), (24)-(26), (27), (29), (30), (31), (34), (37), (42), (69)-(72), (75), det M = n, the Brownian bridge covariance, the covariance of increments, footnote [24] on non-Gaussian disorder, Figure 1 (30 sites, 100 samples), "one can argue" convergence and the DOS formulas are as in the node, including the numbering table of the Used-by remark. Citation key `kurecic2018` exists. No change except the review record (below).

### in-fm: corrected
Against LIT_strong_disorder_plateau.md (B1, B2) and `schenker2015`, `aizenman1993`, `aizenmannd` in references.tex.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (b) statement | LIT B1: Theorem 1, Eq. (2.5), uniform disorder of strength lambda > e, gamma = e ln(lambda)/lambda, condition mu_d gamma < 1, finite-volume G^(Lambda), C_gamma = sum_N gamma^N #SAW_N(y,x) | node said the definition of C_gamma and the hypotheses were not verified although the note read them; hypotheses omitted | B | corrected: all restored; marked what the note does not record |
| (a) statement | LIT B2: only "E\|G\|^s <= C e^{-mu\|x-y\|} for some s in (0,1) at large disorder", snippets | node added "sufficiently regular law" and "C, mu independent of x, y and of the spectral parameter" | A (adds hypotheses/uniformity not in source) | corrected: replaced by an explicit statement that hypotheses, uniformity in z and range are not recorded |
| (b) | LIT B1 last line | Aizenman-Graf optimisation not mentioned | C | added as one sentence |

### in-averaging, in-wegner, in-rage: faithful (not verified)
No local note or paper exists; each statement says "not verified against the source" and the row `checks` says memory. REVIEW2 lines 72-74 (Wiener, dominated convergence) and REVIEW8 line 192 (Wegner one-site bound) confirm the use remarks. Keys `simonnd`, `kotaninnd`, `wegnernd`, `wienernd` exist. Nothing added or deleted. The Simon-Wolff gloss in in-averaging and the description of the RAGE theorem in in-rage (c) are the transcriber's memory-level text; they are marked not verified in the node and left.

### in-minami: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement | REVIEW2 line 104 | bound (1) and "O((K+1)N^2 r)" are the referee's; "display (15) of REPORT2" is what the referee says the argument proves, not a display containing the stated inequality; constant C not given | C | corrected |

Keys `minami1996`, `combes2009` exist; theorem not verified (stated).

### in-bhk: corrected
Against LIT_local_times.md section 0 (the note read the extended version).
| location | source | what differed | severity | action |
|---|---|---|---|---|
| "Theorem 2.1 ... of the paper" | note: extended version math/0511169, published version abstract only | numbering belongs to the extended version | C | corrected |
| Prop. 2.5(ii) "(the paper's display (2.34))" | note: (2.34) appears only in item (b)9 ("(2.34) shows analyticity in l") and the lit.md inventory ("rescalable radius (their (2.34))") | attribution of (2.34) to (ii) not in the note's Prop. 2.5 line | C | corrected: marked as not recorded |
All other content (setting, (2.4)-(2.5), cofactor order |R| - 2 + delta_ab, T-independence, (2.35)-(2.36), no tree sum, Bessel only in Theorem 4.1, quote "quite hard to evaluate asymptotically", Re<phi, M phi> > 0) is as in the note. Keys exist.

### in-range: corrected
Against LIT_logtime.md Q2 and REPORT5 section 4.
| location | source | what differed | severity | action |
|---|---|---|---|---|
| provenance, Tygert | note: "[S]" snippet | no key and no verification level | C | corrected: marked as snippet only, no key |
| Used-by remark | REPORT5 line 153 | does not say that REPORT5 derives F by the Dirichlet heat kernel and reflection | C | corrected: sentence added |
(1) is the note's series [M], not checked; (b) is from REPORT5 lines 146-153 (centred walk over sqrt(d/3); z = sqrt3 xi/2), marked not verified. Keys `perman2014`, `biane2001` exist.

### in-layercake: corrected
Against LIT_hockey_stick.md sections ANSWER, 2, 4 and REVIEW8 lines 99-109, 138.
| location | source | what differed | severity | action |
|---|---|---|---|---|
| "Finite-dimensional layer cake" paragraph | note section 2: D log[S](T) = d/de log(S+eT)\|_0 = int 1{T>uS} du, finite dimension, T >= 0, S > 0, as quoted in Stottmeister Prop. 1; Cheng-Liu Thm B.1 not read | node said the notation was "not defined" and omitted hypotheses and the definition | B | corrected: restored |
Theorem 1, the four mechanism steps (i)-(iv), Lemma 1 and the sharpness remark are identical to note section 4. Keys `stottmeister2026`, `cheng2025a`, `cheng2025b`, `frenkel2023` exist. The PDF of Stottmeister is not in `refs/`; the node says so. The statement itself is labelled "as recorded in the note".

### in-stz: corrected
Against LIT_susy.md item 4 (full text of arXiv:1507.04660 via pdftotext, per the note) and Q4.
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (c) "Gamma(1/2, 1/phi^2)" | note | phi undefined in the node and in the note | C | corrected: marked as undefined in the note |
Theorem 1 (formula and density), Proposition 2, Theorems 2/3 and the Jacobian are identical to the note. Key `sabot2017` exists.

### Review records of the ten inputs
Each `reviews/in-*.md` ended "The referee read the source report, not the node file", false for a node with no report and no referee. Replaced in all ten by "No referee read this node. It records a result of the literature at the verification level stated in its provenance line; it is not a transcription of a refereed report." (C).

## Unresolved

1. `dag.md` row of `n-exp1` still lists dependencies `g-strip, s-numerics, w-crossing, w-window`; `tools/dag.py check` reports the mismatch with the node file and `dagrows/n.md`. The owner should edit the row (or re-run assemble) or decide to restore the four dependencies as non-formal.
2. Other errors printed by `tools/dag.py check` (x-ch-series, x-ch-laplace, x-pl-planb) belong to other auditors' files.
3. n-exp1: the paired slope shift 1.693 -> 1.839 (0.146 ± 0.014): 1.839 appears in summary.json, the other two numbers are in EXP1.md only and could not be recomputed from the archived results (the matched-field fits are made by analyze.py; no output file holds them).
4. x-bench: verdicts for M12, M23 condensed beyond the literal wording of METHODS_TABLE; no edit made. The reference.csv interval for W = 4, R = 3, t = 8 has half-width 0.0035 while NORTH_STAR says 0.003 (quoted as NORTH_STAR's).
5. in-averaging, in-wegner, in-rage, in-minami, in-range (b): no source exists in the project to check against; all remain "not verified" and are marked so.
6. The `\nref` citations of other reports inside the input nodes (Used-by lists) were not re-derived against the rename tables (outside this audit's scope: remarks only).

## Counts

Displays compared: n-exp1: 1,444 table tokens in 11 tables plus about 60 prose numbers; paper data files 73 + 73 rows (all compared; brief required 10); x-bench: 29 method rows, 9 reference values, 12 bookkeeping items, 5 displays; inputs: in-ko 5 displays and 12 supplementary/numbered displays, in-fm 2, in-averaging 1, in-wegner 1, in-minami 1, in-rage 1 (+2 statements), in-bhk 2 + 3 forms, in-range 1, in-layercake 1 + 4 steps, in-stz 4.

Corrections: severity A: 1 (in-fm (a), hypotheses added that the note does not record); severity B: 2 (in-fm (b) hypotheses, in-layercake layer-cake definition); severity C: 20 (n-exp1 6, x-bench 5, in-minami 1, in-bhk 2, in-range 2, in-stz 1, in-fm 1, ten review records counted as one group-correction, 1 more for the dagrows/dependency edit counted in n-exp1).
