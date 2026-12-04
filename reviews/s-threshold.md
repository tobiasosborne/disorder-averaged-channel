# s-threshold

## Verdict

REVIEW2 table line 12 (section 3 step 8, memory bound and threshold 17.40): ``Correct as written''. Reason: ``All true self-avoiding walks are admitted. Exact transfer arithmetic and the Gaussian moment bound certify strict contraction.'' Line 13 (section 3 step 9, constants at 21): ``Correct as written'': ``Block counts, rational supersolutions and an independent scalar enclosure reproduce the claimed allowances.'' Line 14: a comment in \texttt{scratch2/exact\_cert.py} on the two-box energy tail: ``Wrong''. Argument in REVIEW2 section 3, lines 86--90.

## Repairs

The comment in \texttt{exact\_cert.py} marked ``Wrong'' (stated $4\times10^{-17}$; the Chernoff expression at $K=9$ is $5.62031\times10^{-17}$) has no effect on the statement; the node records it in the remark \emph{Withdrawn}. The referee's remark that the floating-point maximal tilt of the block test is $0.3789836$, so a strictly smaller tilt must be used, is recorded in the remark \emph{Scope}; the statement uses the certified tilt $\log1.43$.

## Gaps

The claim that perfect self-avoiding-walk counting cannot reach $\sigma/J=12$ by this test is supported by the monotone-column subclass bound (threshold $14.74$ recomputed by the referee in floating point). The report's sentence that the analytically specified criterion with the true connective constant is slightly better was not recomputed. The ``stronger admissible exponent near $0.379$'' is a floating-point optimum.

## Checked

Recomputed by the referee (lines 86--90): recompiled and reran the integer enumeration, reproducing $1{,}604{,}149$ states and $2.693851$; the integer values stay below $2^{64}$ through iteration $36$; stationary equation for the minimiser, giving $s=0.6705704147$, $\sigma/J=17.3975350869$, and $17.3994187502$ at $s=2/3$ (certified below $17.40$ by the rational check); the monotone-column subclass, growth $1+\sqrt2$, ratio $14.7415307503$; the $17$-step block histogram byte for byte with $31{,}164{,}683$ final extensions; reruns of \texttt{exact\_cert.py} and \texttt{certificate.py} reproducing $a_s<0.3275$, $X<17$, $X_\theta<205$ at $e^\theta=1.43$; the final inequality at $K=9$, $L=224$ (squaring the rational central bound, separately enclosing the Gaussian tail): below $3.590\times10^{-13}$. Outputs in \texttt{review2\_scratch/} (\texttt{memory.out}, \texttt{scalar\_checks.out}, \texttt{exact\_cert.out}, \texttt{certificate.out}).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
