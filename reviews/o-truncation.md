# o-truncation

## Verdict

REVIEW24 verdict table, row 5 (line 11): "**CORRECT**. Both trace-norm estimates and the cutoff hold. The uniform per-word hopping rescaling is **WRONG**, as witnessed by the close-hop example." Detailed audit: §4 (lines 72 to 82): "⟨1⟩1–2" (line 74), "⟨1⟩3–4" (line 76), "⟨1⟩5–6. Matching lower bound" (lines 78 to 80), "⟨1⟩7. Close-hop obstruction" (line 82). Accepted statement 5 (lines 127 to 131).

## Repairs

None required in the mathematics. The upper bound in the node is written with $L=Da$ as in the referee's accepted statement 5; the referee gives the induced norm as the minimum of $2$ and $v_*(L+2L^2)$ with $v_*=4b/(\pi^2N)$ (line 76), which is the report's $4b(L+2L^2)/(\pi^2N)$. The cutoff rule with the stated ceiling holds also when the numerator vanishes (line 76).

## Gaps

- "Sharpness at growing $a$ or $b$ is not inferred" (REPORT24 §6 step 6); the lower bound is for $0<a\le10^{-5}$, $0<b\le1$.
- The bound is for whole Gaussian mode averages; "it supplies no contraction claim for Taylor polynomials" (REPORT24 §6 step 4).
- Individual compensated real bridge trajectories are not contractive (the referee confirms the witness, line 76).

## Checked

- REVIEW24 line 80: $\sum_{m\ge2}m^2u^m/m!=(u+u^2)e^u-u\le2u^2/(1-u)\le3u^2$ for $u\le1/3$, giving the factor $384$; the margin $1/8-384/10^5=3029/25000>1/10$; $e^{1+2/\pi^2}<4$ from $\pi>3$, $e<3$, $e^{2/9}\le9/7$.
- REVIEW24 §5 (line 87): the script compares one-hop integrated tails at $N=1,7,100$ and checks exact inequalities for the mode margins; formula checks, no disorder sampling.
- REVIEW24 line 82: the ratio of $2/N^2$ to $4/(\pi^2N)$ tends to zero and is below $1/2$ for $N\ge10$ since $\pi^2<10$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
