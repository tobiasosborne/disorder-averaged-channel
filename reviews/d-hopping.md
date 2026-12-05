# d-hopping

## Verdict

REVIEW17 summary table (line 9), item 3: "CORRECT. The fixed hopping-time channel expansions and errors, shrinking-window equivalent, variational norm, torus enclosure and reference comparison follow." Detailed verification: §5 "Steps 6.1–6.3" (lines 107-109), "Steps 6.4–6.5" (lines 111-118: "All bounds in (11)–(12) hold uniformly over induced patches, and are o(h) at each fixed a>0"), §4 "Steps 6.9–6.10 and 6.6" (line 103: "This gives the equivalent 2q_x = √π erf(x)/x for every shrinking hopping window, as well as the fixed-x absolute distance error 4hx"). Third accepted statement (§8 item 5, line 165): "With a=Jt>0, the instantaneous expansion is Δ+e^{-(a/h)²}(id−Δ)+hL_a with explicit diamond error r(a,h) in (12). With a=JT>0, the window is Δ+hW_a to within the window error in (12). ... The channel expansions are uniform over induced patches and have o(h) errors at fixed positive a. For JT→0 on the lattice, the diamond distance is asymptotic to √π erf(x)/x with continuous value 2 at x=0, x=σT. At fixed x, the absolute error from this expression is at most 4hx. Earlier nodes used are none."

## Repairs

None required. The explicit error function r(a,h) of (12) is transcribed from the report; the referee confirms "yields precisely (12)" (line 118) and gives the assignment of the coefficient errors (line 118: "errors in C, H_1, after division by h, of √π a(h²/8+w/2) and √π(h²/2+w)/2 ... √π(ah²/2+h/√π) for P").

## Gaps

- The expansions are for bounded hopping times (the Dyson bound (8a)^k/k!); the referee and report both say this is not an all-time absolute bound on animals (§6 step 2).
- The bound ‖L_a‖_◇ ≤ A_a, used in the shrinking-window step and by the composition node, is stated in REPORT17 step 6.7 ("from step 3") and in the referee's paragraph on steps 6.1-6.3 (line 109, "diamond norm at most four ... factor at most eight") and on step 6.7 (line 120, "‖L_z‖_◇≤A_z=8(|C(z)|+P(z)+|H_1(z)|)"); it is not part of the wording of §8 item 5, but it enters the accepted error bound (14) (§8 item 8). The node records it as part (d).
- Part (f) is stated for a=JT→0 with no condition on h, as the report (§6 step 10, "For a=JT→0") and the referee (line 103, "For a→0") state it; for x=a/h≥1 one has h≤a, and for x≤1 the bound 4a suffices. No separate limit h↓0 is imposed (corrected in the audit of this prefix).
- The norm of W_a is the object of d-constants.

## Checked

- Scripts rerun by the referee (REVIEW17 §7, line 142): edge script "81 matrix units, 12 edges, center trace norm 8, factorial identity through k=9: exact" (the full edge formula for C=−2, P=5, H_1=3 against its separate population, coherence and current actions, zero trace of each correction); identities only.
- The Fourier identity of step 6.4 was verified independently by multiplying the series for cos(zy) and J_0(√(v²−y²)): the coefficient is C(j+m, j)/(2(j+m)+1)! (lines 111-116), and against the kernel in Aimi et al., eq. (41), at the formula level.
- Bounds |dJ_0/d(z²)| ≤ 1/4 and |d(J_1(z)/z)/d(z²)| ≤ 1/16 (line 118).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
