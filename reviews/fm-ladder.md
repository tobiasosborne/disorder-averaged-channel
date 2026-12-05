# fm-ladder

## Verdict

Verdict table row 5 (REVIEW47 line 11): "5 | CORRECT | Both forward interpolation bounds hold. Stable inversion on the abstract positive return class is false. The specific counterexample is outside the Gaussian lattice model." Section 5 "Forward Abel ladder and time inversion", steps 1 to 6 (lines 107 to 127). Accepted statement 6 (line 196), "Accepted, Abel interpolation and abstract inverse obstruction": "For signed gap data of TV at most V, on 0<lambda_min<=lambda<=lambda_max, accept the rational forward estimators and sample counts in section 5, with uniform errors 2V d_*^{2m}+(4+H_{m-1}/d_*)delta and 4 delta+10V 2^{-m}+6V(15/16)^m, respectively. For odd k and T=2 pi k/Omega, there exist compactly supported abstract spectral return autocorrelations with shared plateau 1/4, equal gap moments of order below k, return discrepancy at least cos(pi/8) at T, and Abel discrepancy at most 2^{1-k} uniformly over all positive widths. The example is outside Gaussian lattice returns as proved in section 5. No earlier node is needed. tn-time (c,d) supplies the comparison to its different inverse."

## Repairs

None required. The referee's wording of step 6 (line 127) is kept: "The constructed gap laws cannot be those of a Gaussian lattice return at any J,sigma>0 when the launch has a neighbor ... The class obstruction is to a method using the stated spectral shape and finite low moments alone. It leaves stability for the specific Gaussian model with additional constraints open." The final constant of the second estimator is written 4 delta+10V 2^{-m}+6V(15/16)^m in the accepted statement and 4 delta+5 a_m+6V(15/16)^m (a_m=2V 2^{-m}) in the report and in step 3 (line 121): they agree.

## Gaps

Each sampled width still needs a spatial, disorder and energy calculation and its error bound (line 121). The count concerns a finite positive width range, with no extrapolation through lambda=0. The inverse obstruction is on an abstract class; the stability of an inversion for the specific Gaussian model with additional constraints is open (line 127). The comparison with the inversion of tn-time (c,d), with amplification 8^m/(2m+1), is not a result of this review. Formula (3) (REPORT47 (13)) is conditional on the norm-constrained fit (line 121).

## Checked

Analytic; no script is reported by the referee for this node. The referee states the derivative constant (48e/sqrt(15)) m < 34 m in the text (line 121); no script. The author's script ladder.py (scratch47/ladder.log: "20 rational interpolation identities and 12 exact finite-difference inequalities passed") was among the programs of the author's arithmetic replay (REVIEW47 line 184, "... certificate.py, polarized.py, escape30.py, extra38.py and ladder.py"); the referee does not describe its output.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
