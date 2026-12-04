# e-split

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-split, line 4, and section e-split, lines 35-58). The table: "Both majorants and the Cauchy tail hold in induced trace norm. The infinite-lattice construction and its relation to the bridge Taylor series need to be supplied." The referee notes (line 37) that the source leaves the norm implicit and the passage to the lattice unwritten, and that the node's use of the front estimate requires the bound for a time-dependent sigma outside the front theorem's stated alpha<1 regime; the estimate itself has the required scope.

## Repairs

1. (a), step <1>1: the block argument holds for all positive t, sigma including sigma = sqrt(b)/t; the two terms become b log^2(2+t)/t and b^(3/2) log(2+t)/t; for fixed J, b the sum is o((Jt)^(-2/3)), compared with the scale of the second coefficient, which may depend on z. Applied (statement (a), step <1>1).
2. (b), steps <2>1 to <2>4 and <1>3: replace the norm sentence by the operator norm on trace class induced by the trace norm, uniformly in volume. Applied (statement (b)).
3. Construction of F(mu,t) = E exp[-it ad(H_0 + sqrt(mu) V) - eta Q], measurement vertices, Wick pairing with W(k), degree-n bound (2|mu|b)^n/n!, odd degrees vanish, measurement factor. Applied (step <1>2, sub-steps <2>1 to <2>3).
4. Passage to Z^2 by the normalised torus integral, identification with the bridge expansion, factor exp[-(1-mu)b int|chi|^2/2 - mu b|u|^2/2], extension e^(8a). Applied (step <1>2, sub-step <2>4).
5. Cauchy estimate on |mu| = r > 1 (2|mu|+|1-mu|-1+Re mu <= 4r), tail sum e^(4rb) r^(-K)/(r-1), and K >= (2/3+eps) log t / log r giving o(t^(-2/3)). Applied (step <1>3).
6. Dependencies: PL-7 and PL-10 identify the provenance and are not proof inputs. Applied: x-pl-ko removed from the dependency list; cited in the Repair remark.

## Gaps

The referee does not determine the constants of the estimate in (a) (constants c_J of the front node are uncalibrated). The identification of the infinite-lattice series with the actual channel at mu = 1 is given as stated (density, local uniform convergence); no further detail beyond the repaired steps.

## Checked

Analytic estimates only; no computation is recorded. The referee verified the degree-n majorant, the measurement factor and the Cauchy summation by hand.

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
