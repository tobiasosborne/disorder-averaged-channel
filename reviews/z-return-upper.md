# z-return-upper

## Verdict

Verdict table rows 3 and 4 (REVIEW14 lines 9 and 10): "3. ... CORRECT AFTER REPAIR | All the printed endpoints."; "4. Mechanisms and tail-mass obstruction | CORRECT AFTER REPAIR | The recursions, scalar and matrix excursion bounds, return trials, and tail-mass ceiling." Section 3 paragraphs "6.1--6.3" (lines 47 to 51) and "6.4 and scope repair" (line 53). Accepted statement 3 (line 162): "The upper return uses `h-return-upper`." Accepted statement 4 (line 163): "The averaged root spectral mass of $|E|\ge3.46\sigma$ is at most $.00979720$, rounded up. The latter sector alone contributes at most that value to return or retained Cesàro population. The mass majorant is a direct local moment calculation, with `h-bands` identifying the previously certified tail edge."

## Repairs

Line 53 ("scope repair"): "The contribution from any subband of these two tails to plateau retention or return is bounded by the source spectral mass in the two tails. Thus no lower bound for either population obtained solely from that source sector can reach $.01$. The certified remainder `h-bands` and the mass bound are distinct ingredients." Applied in part (d) of the statement and in step $\langle2\rangle3$ of step $\langle1\rangle5$ (the report states the obstruction in terms of "the entire two-tail sector"; the referee's wording is the scoped one). No change to the witnesses.

## Gaps

Line 51: "Inclusion of trial spaces gives the monotonicity claim by orthogonal projection. It does not supply a convergence rate." Line 51: "Floating-point refits select witnesses and contribute no numerical assumption." The referee's expansion of the trial is independent of the report's code but is not a derivation of the witness.

## Checked

Line 139: `return14.py`: "Five exact check lines match. Independent expanded-trial computation gives the same ceilings." Line 47: "I independently expanded the dihedral orbits first and then commuted the full trial. All orbit normalizations were exact divisions. The 3,059 benchmark rows expand to 44,112 nonzero matrix/Hermite coefficients. The exact benchmark residual norm squared is $4392098263514198101432558336243264/10^{34}$, which rounds up to $.43920983$ at scale $10^8$. The four other trials give upward endpoints $.60942578,.74339746,.82440525,.87449616$." Line 140: `dos14.py`: "Reproduced $.00979720$." Line 53: polynomial square majorizes the indicator, Hermite moments to degree 12. Exact integer and rational arithmetic; no sampling. What the reproduction covers: the five return trials were recomputed by an independent expanded-orbit computation (benchmark: exact residual 4392098263514198101432558336243264/10^34, 3,059 rows expanding to 44,112 nonzero coefficients; the other four ceilings .60942578, .74339746, .82440525, .87449616 likewise); the mass bound .00979720 was reproduced by rerunning the report's `dos14.py`, not by a second implementation. Time: five frozen checks 39.45 s (line 150).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
