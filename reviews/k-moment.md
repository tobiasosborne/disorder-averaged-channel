# k-moment

## Verdict

REVIEW8 table: line 12 (row "§5.1 and §5.3, current representation (9) and the two-way criterion"): "Correct as written" ("The current divided difference gives the Cesàro kernel including at zero, and its lower bound on [-1/T,1/T] gives 60/19."); line 13 (row "§5.2, ballistic constants and 'throughout the averaging window'"): "Correct with a stated repair" ("Apply the constants containing 1/3 to Cesàro populations, and use the stated instantaneous moment bound for individual times."); line 14 (row "§5.4–6, marginal limitation, bond determinant, and narrow-strip bound"): "Correct as written" ("Two flat Schur integrations give pi^2, and the resulting one-bond estimate leaves interbond correlations in the total current."). Detailed review: REVIEW8 §5, lines 122 to 134.

## Repairs

One repair (table line 13; line 124): the constants containing 1/3 apply to Cesàro populations (region fixed during the window), and the bound at a particular time uses 2 J^2 t^2 per coordinate; the sentence "These statements hold throughout the averaging window with its region held fixed" (REPORT8 line 128) is replaced. Applied in `k-moment`: part (b) of the statement and the remark `Repair.`.

## Gaps

No transport estimate is proved: no finite D_j at the benchmark, no all-disorder diffusive moment estimate, no claim of superdiffusion (REPORT8 §5.4, REVIEW8 line 128). The one-bond estimate leaves the correlations between distinct bonds uncontrolled; a volume factor is lost in the Cauchy–Schwarz step and uniform control of spatial correlations and of the energy tails would be needed (line 134). The strong-disorder bounded-moment statement for sigma/J >= 11.85 rests on REPORT4 §3 and REVIEW4 (line 128).

## Checked

Line 122: Duhamel in the diagonal gauge, double spectral multiplier 2(1 - cos(t omega))/omega^2 with value t^2 at zero. Line 124: kernel bound; instantaneous coordinate second moment divided by t^2 tends to 2 J^2 as t tends to 0. Line 126: superlevel set 2/sqrt(u) giving 4 D_j T/sqrt(3); 1 - sinc x >= x^2/6 - x^4/120 on |x| <= 1 giving 19 T^2/60. Lines 128 to 134: C_j(I,R) <= 4 J^2 W |I|; determinant reduction, scalar Poisson kernel, Schur pole with Im xi >= det B/B_22, flat integrations giving pi^2; strip bound 18 pi^2 J^2 W^2 s^2 ceil(2K/s). No numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
