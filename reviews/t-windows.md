# t-windows

## Verdict
REVIEW11 row F, section 7.1-2, ordinary windows and a fixed horizon (line 7): "Correct as written" ("Two choices of positive Abel width give the two rate bounds, and half-plane Duhamel gives the factorial estimate at any fixed horizon"). Row F, section 7.3 and line 20, zero endpoint and tau <= 0 (line 8): "Correct with a stated repair" ("The body states the short-time Abel bounds, and the one-page claim should identify the observable or include the direct ordinary-window comparison below"). Detailed in REVIEW11 section 4, lines 91-104.

## Repairs
Section 7.3 and the one-page line 20 (REVIEW11 lines 97-104): specify the Abel observable or include the short ordinary-window comparisons. Applied in parts (e) and (f) of the statement, in proof step 4 and in the Repair remark: r_-^ord >= ell - log 100 - 2h/eta from the upper population comparison with Abel width h on S = d/eta, eta >= h; and, if ell + O(1) is intended for ordinary windows at tau = 0, the lower comparison at eta_+ = 20h on S = d/h with the tail bound 2 eta_+ integral_S^infinity e^(-2 eta_+ s) q_d(s/sigma) ds <= 20 e^(-38 d) Q^A_d(h), giving r_+^ord <= ell + log(20/c).

## Gaps
The explicit change of error for the variant JT_d/d = e^(tau ell) ell^k is not quantified in the report; the referee says only that the shifted widths must fit in the enlarged interval (line 93). For eta larger than 1 the report asserts a positive exponential base with eta-dependent constants without displaying them (line 97).

## Checked
Both comparison directions of (1), parameter shifts at most 2 log ell/ell, dilation bound 0 <= log rho(t) - log rho(s) <= log(t/s) (line 93); fixed horizon (J T)^(2d)/(d!)^2 and the Taylor coefficient (iJ)^d/d! (line 95); Abel bounds: 32 pi M h^2/eta < 100 h^2/eta, the numerical coefficient (.2/25)^2 (.48/25) = 1.2288 x 10^-6 > c = 10^-7, the shift bound 2 eta + 2h^2/eta <= 4 (line 97). By hand; no computation.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
