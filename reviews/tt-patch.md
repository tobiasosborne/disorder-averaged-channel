# tt-patch

## Verdict

Verdict table row 2 (REVIEW48 line 10): "2. Open square | CORRECT | Two crossings give the stated probability bound, including the factor 8. The three radii are sufficient uniformly over the time intervals." Audit of §3.2, both steps (lines 40 to 46) and statement 2 (line 136). Status checked.

## Repairs

None required. REVIEW48 line 44 notes the dependence on the detector radius: the bound cannot be used as the error of the whole wave (recorded in the remark Scope).

## Gaps

The referee did not claim a necessary radius: line 46 "None of these comparisons determines a necessary radius". The comparison with ft-costs (c) (prefactor 6: radii 21, 24, 27) and with mm-cutoffs (L = 28 at 7 for charge 738·10^-6) is a remark. Neither mm-cutoffs nor an orbit enclosure is a premise (line 136).

## Checked

Exact rational arithmetic, script theory/large_t/review48_scratch/exact.py, output exact.out: for T = 4.7, 6, 7, 8 the integer comparison 8T^{2L-8}/(2L-8)! ≤ 1/1000 over every integer L ≥ 10; first sufficient radii 14, 15, 17, 18. Exact charges (REVIEW48 line 46 for 6, 7, 8; exact.out line 1 for 4.7): at 6, L = 15: 102036672/108919435625; at 7, L = 17: 27368747340080916343/146972106824564736000000; at 8, L = 18: 4611686018427387904/9086380738369043484375; at 4.7, L = 14: 2766668711962335809450748011342401/30411275102208000000000000000000000000. The charges at the previous radii in exact.out all exceed 1/1000. Not recomputed: the half-plane and two-crossing inequalities themselves (audited, proved analytically).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
