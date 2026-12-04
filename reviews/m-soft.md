# m-soft

## Verdict

REVIEW13 summary table (line 5), item 1: "CORRECT AFTER REPAIR. The soft reference gives the claimed plateau and endpoint correction. The finite time comparison needs to include the large-product exceptional chart rows in its absolute error." The repair concerns the time comparison (\S5 step 6), not this node. The detailed verification of \S3 is REVIEW13 \S1 (lines 12-28), paragraphs "\S3 steps 1-3" (lines 14-18) and "\S3 steps 4-6" (lines 20-22), ending (line 28): "Together these estimates give (3) at $L\ge10^{10}$, including $10^{300}$. Its supremum error for $\ell^{.001}\le d\le\ell^{3/2}$ is bounded by $2\cdot10^{300}L^2 e^{-L/2}$." Accepted statement 2, first sentence (REVIEW13 \S6, line 117): "For $L\ge10^{10}$, $\ell^{.001}\le d\le\ell^{3/2}$, the isolated path satisfies $|\Pi_{\rm path}/(DI)-1|\le10^{300}(1+d/\ell)L^2/\ell$." Inputs named there: g-path, w-upper, b-soft.

## Repairs

None required for this node. The referee checks, and the node records in remarks, three small points: the integral $\int\mathsf g=\pi^2/2$ (the report states $\int\mathsf g<10$), the fugacity-$e^2$ sum evaluated as $d[e^2\beta_1+(e^2\beta_2)^2/(1-e^2\beta_2)]\le5\cdot10^7(1+d/\ell)L^2/\ell<1$ (the report's constant $10^8$ is larger), and the choice $A_1=10^8(1+d/\ell)L^2/\ell$ as the bound for the nonempty mass.

## Gaps

- The report's \S3 step 4 contains typographical slips (stray dollar signs around "at most (2^j) possibilities" and "including a possible full-circle interval"); the referee does not comment; the node transcribes them as the corresponding words.
- Part (d) of the node (the form of the upper measure $\nu^+$) is the transcriber's summary of steps 3 to 5; the referee verifies the ingredients (REVIEW13 lines 18-22) but gives no single statement of it. The numerical content that later nodes use (the mass $A_1$ with fugacity $e^2$, the rotation invariance) is the referee's.
- The path plateau $\Pi_{\rm path}$ is not defined in the report's \S2 table; the node reads it as the plateau of g-path.

## Checked

- Referee: the denominator of $W_i/(e^{\upsilon}\pi_i)$ is $1+(a-1)P_i+a\pi_i$, at most $1+a$, at least $\min(1,a)$ and at least $1+(a-1)t$ on $[P_i,P_i+\pi_i]$, for both signs of $\upsilon$ (line 16); the envelope $g(v)=v/\sinh v$ integrates to $\pi^2/2$ by the expansion $1/\sinh v=2\sum e^{-(2n+1)v}$ (line 16; REPORT13 \S8 states the same value).
- Referee: $K=\ell^3$ exclusion by a Gaussian union bound at $K-4h$ (line 18); active-index bound $\exp(200dL/\ell)$ and the cut at $k=\lceil10^4(1+d/\ell)L\rceil$ (line 18); the $\alpha=1-\ell^{-4}-2k/(d+1)>1/2$ projection estimate (line 20); the constants $\beta_1$, $\beta_2$ bounds (line 20).
- Nothing was sampled; no exact computation of the bound itself (the step estimates are analytic).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
