# f-expansion

## Verdict
Accepted. REVIEW3 table line 23: "(3), (5)-(9), and patch-uniform fixed-a expansion: Correct as written. The overlap geometry gives the normal Gaussian constants, and the selected-coordinate Dirichlet bound controls the entire word tail." Table line 24: "section 3 fixed-disorder tilt and finite-patch cone extension: Correct as written. The linear normal phase must be retained. The shell bound uses the finite support size in the quadratic Gaussian suppression." Text: section 6, first paragraph (line 107): "The spatial shell estimate in section 3.6 follows from the prior comparison-simplex majorant using k<=N and v^2>=v, giving precisely its geometric sum."

## Repairs
None required.

## Gaps
- The statement that a fixed-a truncation fails along the physical ray (report section 3 item 5) is not separately judged; the referee only remarks (line 113) that "the expansion as a whole gives no physical-ray time asymptotic". The node keeps it in the remark Scope, not in the statement.
- The shell estimate is a modification of the cited prior proof (REPORT2 section 6.5, REPORT section 3); the referee checked the two changes (k<=N, v^2>=v) only.
- The range of the shell index j is not stated in REPORT3; the node uses j=0,1,2,... (the reading of REPORT2 section 6.5, display (16), where the sum is over j>=0 with v_j=1+j/8). The symbol b of the shell estimate is not defined in REPORT3; the node takes b = sigma^2 t^2 (transcriber's identification, recorded in the remark Scope).

## Checked
Lines 107-113: the referee derived independently the Bessel asymptotics a J_0(2 a r(s))^2 = [1+sin(4 a r(s))]/[2 pi r(s)] + O(1/[a r(s)^2]), r(s)=sqrt(s(1-s)), with the integrable majorant C/r(s) and the integral int ds/r(s)=pi, concluding L(a)/a -> sqrt(pi)/2 and that epsilon L(a) -> (sqrt(pi)/2) J/sigma along a epsilon = J/sigma, matching the first strong-disorder neighbour-plateau coefficient. This checks the coefficient only. The referee also notes only finitely many rooted small support shapes at fixed distance. No numerical computation.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
