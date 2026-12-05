# fc-taylor

## Verdict

REVIEW38 verdict row 7 (line 17), "**CORRECT**" ("Nine Taylor coefficients and signed remainders"); section 4 steps 1 and 2 (lines 91 to 109). Statement for the record 5 (line 213): "**Checked, Taylor.** The nine nonzero Taylor coefficients at degrees $22,24,\ldots,38$ are the exact fractions in `taylor38.out`. For $0\le z\le2.539$ the degree-22 polynomial and signed remainder imply $0\le P_{10}(t)\le0.009965960299$. The additional degree-34 and degree-38 uniform endpoints and signed widths are in section 4. The short intervals have enclosures $[4.7475\cdot10^{-22},8.5439\cdot10^{-22}]$ on $[0.50,0.51]$, $[1.044445344\cdot10^{-17},1.993021718\cdot10^{-17}]$ on $[0.80,0.81]$ and $[4.6880704798\cdot10^{-16},2.52361377623\cdot10^{-15}]$ on $[1,1.001]$. The Gaussian representation is as in `ft-certificate` (a). The remainder proof is in section 4. The light-cone bound of `ft-positivity` is a comparison."

## Repairs

None required.

## Gaps

The coefficients of degrees 32 to 38 were reproduced only by exact replay of the author's code (`packed.py 38`); the first seven also by `taylor.py 34`; the independent monomial computation covers the first five (degrees 22 to 30). The remainder sums (the moment bound and the summation, lines 105 to 107) and the three short intervals of the report's section 4 were replayed with the author's scripts; the referee read the mathematics of the remainder. The statements "the next thousandth fails" are statements about the tests, not thresholds (line 107).

## Checked

Line 93: "I reproduced all nine rows of `taylor38.out` by exact replay of `packed.py 38` and the first seven by its separate tuple-key predecessor `taylor.py 34`. Independently I computed the first five coefficients through degree 30 in ordinary Gaussian monomials with no Hermite multiplication." (independent script `independent_taylor.py`; output `independent-taylor.out`, degrees 22 to 30; the five fractions are printed in lines 97 to 101; in line 101 the denominator of the degree-30 fraction is printed with three zeros fewer than in `taylor38.out` and `independent-taylor.out` (46 instead of 49 digits), a misprint of the review; the node uses the file). Line 109: "Exact replay gives the directed degree-22 errors 0.00499846052918 and 0.00499636271164 through 2.488, and degree-38 errors 0.00540676987821 and 0.00443345465055 through 2.268, all rounded up. The uniform upper endpoints from the same signed bounds and $P_{10}\ge0$ are 0.009965960299 at 2.539 (degree 22), 0.009906921266 at 2.394 (degree 34), and 0.009990021168 at 2.317 (degree 38)." Line 153: "The separate degree-36 and degree-38 replays matched the archived eight and nine exact rational rows byte for byte. The first eight rows of the degree-38 output also match the degree-36 replay." The scalar replay passed "the shorter Taylor calculation, both symmetric remainder tables, signed remainders and interval endpoints"; line 109: the small-time positive lower endpoints "replayed as stated in section 4 of the report". Line 109 also: accepted `ft-positivity` gives the stronger uniform upper bound 0.000002005986354618 through 2.539 (a comparison).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
