# el-window

## Verdict

REVIEW56 section 1, verdict row 2 (line 19): "CORRECT. Uses only Theorem 17 and the accepted node f-cut (d), (4); all constants recomputed and verified against nodes/f-cut.tex, nodes/p-window.tex, nodes/h-spatial.tex, nodes/f-target.tex, nodes/z-table.tex." Statement 2 of section 4 (lines 245 to 254) is the final wording of the node. REVIEW56 Question 6 (lines 175 to 186) and REVIEW56b section 5 item 6 (line 198). Status in the node map: accepted.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required."

## Gaps

The report's "Additional check on the spatial interpretation" (the shell bound and the pure point spectrum), which the node map lists with this node, is in el-theorem (c) in Statement 1 of REVIEW56 and is not repeated here (reason in the node, remark Comparison). REVIEW56 Question 6 notes that p-window is proved only for sigma/J >= 11.85 and that the corollary does not cite it as an input; f-target stays open in the record (REVIEW56 line 184: equation (35) proves its inequality (1) with alpha = 1/2 and C_B = 16 m (2 + 4 W_1)). The report's proof of (35) is written for the m observation sites; Statement 2 words it for either the projection or its complement.

## Checked

REVIEW56 Question 6 (lines 177 to 183): f-cut (d), display (4), gives (N-1) m^{3/4} (M/w)/(JT) on any N-site patch for any m-site observation set and its complement at every sigma > 0; M/w = 1/(w sqrt(2 pi)) < 0.1995 < 1/5 for w >= 2; 2l + 1 <= 3 + (4/kappa) log(2s) <= (3 + 4/kappa) b(s) = sqrt(D_win) b(s); the cut comparison for the windows s, 2s at most 2(8l+4)/s each; the two f-cut errors at most 2(2l+1)^2 m^{3/4}/s; combined 18 D_win m^{3/4} b(s)^2/s; sum_{j >= 0}(j+1)^2 2^{-j} = 12 gives 216 m^{3/4} D_win b(s)^2/s <= W_m b(s)^2/s with W_m = 256 m^{3/4} D_win; [(2l+1)^2 + (4l+3)^2](M/w) <= 4(l+1)^2 for all l >= 0; s = (1/2) m^{3/8} sqrt(l+1) e^{kappa l/2} gives 16 m^{3/8}(l+1)^{3/2} e^{-kappa l/2} per doubling; the ratio 2^{3/2} e^{-2} = 0.3828 < 1/2 for kappa(l+1) >= 4, and the right side of (34) is >= 32 e^{-2} = 4.33 > 1 otherwise; the triangular return average with Cauchy-Schwarz and max_{s >= 1} b(s)^2/sqrt(s) = 16 sqrt(2) e^{-3/2} = 5.049 < 16 gives (35). Question 7 (line 202): dyadic sum 12, 2^{3/2} e^{-2} = 0.382786 < 1/2, max (1 + log 2 + y)^2 e^{-y/2} = 5.04886 < 16, M/w < 1/5. Analytic or exact; nothing sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
