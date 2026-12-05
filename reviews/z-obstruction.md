# z-obstruction

## Verdict

Verdict table row 2 (REVIEW14 line 8): "2. Obstruction | CORRECT AFTER REPAIR | The tests with specified multipliers and the true-walk obstruction at the five points and at $10.1$. Scope the $11.02$ statement to the specified multiplier." Section 2 (lines 29 to 37): paragraphs "3.8", "3.9.1--2", "3.9.3--5 and scope repair". Accepted statement 2 (line 161): "For every $0<s<1$ and sandwich weight satisfying the universal signed condition, the constant edge weight is at least $2MhK_0(h^2)$ and at least the centered-pivot bound with $S_{2048}$ ... In particular with true walk growth the criterion and a convergent constant-weight walk susceptibility cannot both hold at $2.309,4,6,8,10,10.1$. The last factor is at least $1.001636$. At $11.02$ use the factor at least $1.000588$ for any prescribed multiplier at least $2.683138$. ... The proved bound $\mu_{\rm SAW}\ge2.544$ and the new obstructions can be recorded unconditionally at the stated scopes. A true-connective-constant assertion at $11.02$ based on replacing the prescribed multiplier by $\mu_{\rm SAW}$ is conditional as specified in section 2."

## Repairs

(1) Scope of the 11.02 statement (line 37): "The corrected statement at $11.02$ is a necessary factor at least $1.000588$ for every prescribed multiplier $m_{\rm walk}\ge2.683138$, including $2.683139$. Substituting the true $\mu_{\rm SAW}$ in that last statement would be conditional on a separate proved lower bound $\mu_{\rm SAW}\ge2.683138$." Applied in the statement (parts (d), (e)) and in the remark "Repair." of the node file. (2) Line 37: "The obstruction concerns the universal scalar signed criterion and constant-weight susceptibility" - applied in the remark "Scope." (the sentence "No necessity for localization itself follows" is the report's, REPORT14 line 93, and is kept in the same remark; the referee does not say it).

## Gaps

The report's summary says the necessary factor exceeds one at 11.02 "using the numerical walk multiplier from this report"; that wording is not accepted (see Repairs). The one-step obstruction at $\sigma/J=10.25$ with the smaller multipliers does not hold (line 152: $2M(2.683147)hK_0(h^2)<.9965$). The proof does not depend on `h-obstruction` (line 37).

## Checked

Line 133: `obstruction14.py` "All values match." Line 134: `rank14.py` "The bridge count and both multiplier columns match." Line 37: one-step lower bounds for 2.693851: 1.688554, 1.554047, 1.325492, 1.148545, 1.014721 and 1.000325 at 10.25; for 2.683147: 1.681845, 1.547872, 1.320225, 1.143981, 1.010689; times 2683139/2683147 for the final multiplier; iterated: 1.988883, 1.649855, 1.353222, 1.152162, 1.007798, and 1.001636 at 10.1; 1.000588 at 11.02. Line 35: exact weight $2\sum_{m=1}^7 B_m-z>1.000114$ at $z=1/2.544$. Line 152: independent upper check at 10.25. Interval arithmetic and exact rationals, lower bounds rounded down; no sampling. Times: 80.46 s and 152.57 s (line 150).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
