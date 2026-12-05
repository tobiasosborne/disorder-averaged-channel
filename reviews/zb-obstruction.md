# zb-obstruction

## Verdict

Verdict table row 4 (REVIEW42 line 10): "4. Size obstructions | CORRECT | Strict failures of this score, uniform over the fractional exponent at the listed ratios." Section 3 (lines 64 to 78: "Steps 3-5", "Steps 6-7" and the table). Accepted statement 4 (line 148): "At E=0, for every 0<s<1, the buffered score exceeds one on centered squares for all the radii in the nine-row exclusion table above and on the corner-entry 2x2 plaquette at every listed disorder. In particular at w=2.309, 10.1, 11.13 it fails through radii 19, 2, 1, respectively. The undepleted plaquette term alone exceeds one at 10.1, 11.13, 11.249903. The lower recurrence is REPORT42 (4) with the singleton bound 48(h^s c_s)^2; the nine-row table supplies uniform numerical constants."

## Repairs

None required (the verdict is CORRECT).

## Gaps

The statements are about the buffered test at E = 0 with its depletion supremum; they are obstructions of a method and carry no inference about the model or about small patches. The referee did not write a second program for the numbers of the table; they rest on the author's constants.py, rerun byte for byte. The undepleted-plaquette argument is "used only where 2/5 > 2h" (line 66).

## Checked

Line 107: "The entire scalar output matches byte for byte, including the block upper bounds, the all-exponent recurrence, the three undepleted checks and the centered multipliers" (review42_scratch/constants.out). Lines 64 to 66: the compression coefficients (the factor 2Mh, the order i-j+(1-s)/2, the substitution u = h e^{v/2}); the second Cauchy-Schwarz on closed index paths; the Bessel recurrence of `z-obstruction` for B_c^2; the factors 4*12 and 2*16 of the singleton and corner-plaquette depletions; monotonicity of c_s and the exponent grid; the bound on the split integral for h^2 K_1(h^2); the three-site cavity inverse bound (2/5-2h)^{-1} and the lower bounds 2.748199, 2.445471, 2.413608. Table (lines 68 to 78): the nine rows reproduced, columns "Least square score lower" and "Corner plaquette lower". Interval arithmetic with directed rounding, every number a lower bound; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
