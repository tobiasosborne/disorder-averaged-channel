# r-gap

## Verdict

REVIEW22 summary table (line 10), item 4: "**CORRECT**. ... The implications from (11) and from the marked-probability tail are valid. A strict gap remains open." Detailed verification: section 5 "Step 4" (line 129), "Step 5" (line 136). Accepted statement 6 (REVIEW22 section 7, lines 207-211): "In the setting of statement 5, if a, k > 0 and d_* give, for every d >= d_*, a nu_d-event of probability at least 1 - e^{-kd} admitting a partition of the distinct spectral energies into pairs and singletons with all paired gaps at most e^{-ad} and sum_{pairs} ||B_i + B_j||^2 + sum_{singletons} ||B_i||^2 <= e^{-2ad} p_omega, then r^A_0 - r_+ >= min(2a, k). The finite-width bound on the ratio expectation is the one in section 5 step 4 above. Also, writing g = r^A_0 - r_+, if g > 0, then for every fixed eta > 0 and 0 < b < g, limsup_d d^{-1} log nu_d{V_{d,eta} <= b} <= -(g - b). Conversely, if some fixed b, k > 0 give a limsup at most -k at every fixed width in a sequence decreasing to zero, then g >= min(b, k). These implications use the variational identities of statement 5 and the finite-volume spectral bound V_{d,eta} >= -log N/d, proved directly and also in a-width (b)."

## Repairs

None required. The referee's constants are written into the node: the pair norm bound ||B_i + B_j|| + u e^{-ad} ||B_j||, the ratio 2 N e^{-2ad}(1 + u^2), the Abel second moment 1/(2 eta^2) and the prefactor 2 N (1 + 1/(2 eta^2)) (line 129).

## Gaps

- The hypothesis (11) is not proved in the report or by the referee; the node states it as a hypothesis in words in the statement. The referee's closing paragraph (line 213): hypothesis (11) of REPORT22 remains open; a strict gap is not established. It is repeated in the node as a remark.
- The conjectures and subjective odds of REPORT22 section 10 are not accepted statements; the odds on (11) (under 10%) are in `r-conjecture` only.

## Checked

- The second moment of the Abel time density 2 eta e^{-2 eta u} is 1/(2 eta^2); the pair estimate by |e^{iz} - 1| <= |z|; Cauchy-Schwarz across at most N groups and (u_1 + u_2)^2 <= 2 u_1^2 + 2 u_2^2; sum over partners at most p_omega (line 129).
- The two-opposite-residue kernel: a/p = 1 - 4 eta^2/(delta^2 + 4 eta^2) = delta^2/(delta^2 + 4 eta^2) by integrating the cosine; this checks the spectral kernel only (line 134; REPORT22 section 8 item 2).
- The marked-probability implications: expectation at least e^{-bd} nu{V <= b} and at most N nu{V <= b} + e^{-bd} (line 136).
- The referee's independent rational script covers the opposite-residue constants. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
