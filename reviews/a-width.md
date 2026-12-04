# a-width

## Verdict

REVIEW12 summary table (line 6), item 2: "Width dependence and comparison with the plateau: **CORRECT**. Monotonicity and concavity hold for all $h>0$. The plateau comparison uses $0<h\le20/237$." Detailed verification: \S2 (lines 37-45), paragraphs "§4 ⟨1⟩1" (line 39), "§4 ⟨1⟩2–3" (line 41), "§4 ⟨1⟩4" (lines 43-45). The accepted statement is statement 2 of REVIEW12 \S6 (lines 136-145): "Proof uses item 1, h-certificate (b)–(c) and h-spatial (b)–(c)."

## Repairs

None required. The node follows the referee's accepted statement 2: the coefficient $32$ in (1) comes from "$64/3<32$" (line 41).

## Gaps

- Only the inequality $r_+\le r_{\rm A,0}$ is proved; the reverse comparison is not (REVIEW12 line 106: "Neither that estimate nor another reverse comparison on the exponential scale is established").
- The plateau comparison is for $0<h\le20/237$ only.
- The referee does not review the estimates of `h-certificate` and `h-spatial` here; they are used as accepted nodes (`h-certificate` has status `checked`).

## Checked

- Rational enclosure $.999886<2.693851\,\alpha(h_0)<.999887$ (rational enclosures of $\Gamma(1/14)$ by alternating Taylor integrals and of $\pi$ by Machin's identity); the rational and exponential endpoint bounds (REVIEW12 \S5, line 115, script `theory/large_t/review12_scratch/check_exact.py`).
- $(1+4h_0^2)/(4h_0^2)=(237^2+1600)/1600=57769/1600$ (line 45).
- Abel mean of $e^{\eta u/2}$ is $4/3$, giving $64/3<32$ (line 41).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
