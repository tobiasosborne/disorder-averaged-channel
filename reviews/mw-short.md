# mw-short

## Verdict

REVIEW58 section 2, "§10A, 10B — correct" (lines 328 to 336): "(10.4): sqrt(Pi_oo) <= sqrt((1−q'')/3) + sqrt(2q''/3). (10.5): the decomposition of W D_u W^*, norms sqrt(3), total (1+sqrt3) sqrt(L') + sqrt(d_c) <= 2.91 sqrt(L' + d_c). Ballistic test: v_2 >= 6(1/36 + 2/289) = .2082 > .45^2 (numerically v_2 = .2803); at u = 30R, (.45 − .1)/(2 + 1.112/R) >= .1125 > .11; λu <= .08; so P_R(∞) >= (.03/3)^2 = 10^-4. Re-derived." Verdict table row 1b (line 52): "CORRECT". Statement A18 of section 6 (lines 580 to 583), "Uses: A1, A3. (reproduced: v_2 > .45^2, the .11 and .08 comparisons)", is the accepted wording; hence status checked.

## Repairs

None required (section 3).

## Gaps

None named by the referee for this statement. The second range of (10.4) is nonempty only at sufficiently small disorder (the report).

## Checked

v_2 >= 6(1/6^2 + 2/17^2) = .2082 > .45^2 = .2025 and numerically v_2 = .2803; (.45 − .1)/(2 + 1.112/R) >= .1125 > .11 at u = 30R; lambda u <= .08 on the stated range; P_R(infinity) >= (.03/3)^2 = 10^-4; the total constant (1+sqrt3) sqrt(L') + sqrt(d_c) <= 2.91 sqrt(L'+d_c) (the report writes 3). Floating formula checks: ref_clean.py (the cubic, the determinant and v_2 "all consistent", section 4 table). No sampled lattice evidence.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
