# z-walk

## Verdict

Verdict table row 1 (REVIEW14 line 7): "1. Sufficient confinement threshold | CORRECT". Paragraph "3.7 and the suffix count" (line 23): "All true self-avoiding walks pass; forgetting earlier sites only adds extensions. ... The updates only propose $v$. The exact componentwise quotient check proves the bound, and the maximum-entry check below $2^{57}<3^{36}$ controls the three additions and rescaling. The 128-bit numerator safely covers the ceiling at scale $10^6$. The initial suffix has at most $4\cdot3^{18}$ possibilities, giving $c_n\le4\cdot3^{54}\mu^n$ including $n<19$ by the elementary count. The exact $\mu=2.683139$ is an upper bound on the connective constant." Accepted statement 1 of section 7 (line 160) lists the multiplier $\mu=2.683139$. Section 6 (line 130, 152): reproduction.

## Repairs

None required.

## Gaps

The referee does not separately state the elementary count for $n<19$ beyond "including $n<19$ by the elementary count" (line 23); the node writes it as $c_n\le4\cdot3^{n-1}$. The 36-update multiplier 2.683147 is not itself an accepted statement; it appears in the pivot run and in obstruction tables.

## Checked

Line 130 (table of scripts): `walk14.cpp`, exact integer enumeration and nonnegative vector certificate, "Fresh count 83,779,155 and all 22 printed quotient and maximum-entry records match through update 132, ignoring time." Line 152: independent bitset occupation DFS over all four absolute headings, divided by four: 5,916 length-eight walks, 1,479 with the first heading fixed, 335,116,620 length-19 walks, 83,779,155 with the first heading fixed; "the suffix iteration itself was reproduced at full depth, including the 36- and 132-update quotient bounds". Fresh time 605.93 s (line 150). Exact integer arithmetic; no sampling. What the reproduction covers: the count 83,779,155 was reproduced by a program independent of the report's turn-word implementation (bitset occupation DFS over the four headings); the supersolution iteration and its quotient and maximum-entry records were reproduced by rerunning the report's own `walk14.cpp` to update 132, not by a second implementation. The status `checked` rests on these two.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
