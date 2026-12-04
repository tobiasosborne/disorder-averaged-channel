# e-saddle

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-saddle, line 3, and section e-saddle, lines 12-33). The table: "Exact conditional shift and fixed-history mode tail. The history dependence and the spectral gap claim need precise statements." The referee's source-and-record paragraph (line 14) adds that both (b) and the report's sec. 1.1 can be read as asserting distinct shifts for distinct histories, and that both sec. 1.2 and step <2>3 infer an unspecified adiabatic gap claim from scale counting.

## Repairs

1. Steps <1>1, <1>2, statement (a): read (1) as the action in finite projections; the bridge integral is the increment functional with E[(int chi dz)^2] = int |chi|^2 - |u|^2; modes, completion of the square, Parseval, Cameron-Martin norm b int|chi-u|^2. Applied (statement (a), step <1>1 with sub-steps <2>1 to <2>3).
2. (b), steps <2>1 to <2>3: replace the background assertion by "The shift depends only on the centered indicator difference chi-u. It vanishes for every synchronous pair." Add the counterexample to injectivity, the remark that real Gaussian completion affects the weight of an already resolved word, and the commutator [A,P_x]|x> = A|x> != 0. Applied (statement (b), step <1>2).
3. (c), steps <2>1 and <2>2: coefficients by integration by parts; tail sum with the oscillating bound (N+1)^(-2)/|sin(theta/2)|; |zeta_j|^2 = 2; fixed-history factor exp[-hb/(pi^2 N)+O(b/N^2)]; the example with times separated by N^(-2) showing PL-13's unqualified hopping replacement is not justified. Applied (statement (c), step <1>4).
4. (c), step <2>3: replace the last assertion by the precise version (no adiabatic estimate; no spectral gap isolating zero in the frozen generator on lattice Hilbert-Schmidt operators, already for a synchronous history with b>0), with the fibre-by-fibre proof (Riesz projection on the circle of radius b/2, real part argument, test functions). Applied (statement (c), step <1>5 with sub-steps <2>1 to <2>3). The referee's remark that no gap theorem for a separately specified spectral band is supplied is kept in the Scope remark.
5. (d), step <1>4: reinsert exp[-b|u|^2/2]; phase (-1)^((m-n)/2); simplex volumes 1/m!, 1/n!; absolute sum bounded by e^(8a). Applied (statement (d), step <1>6).
6. Dependencies: the referee says AM-1 and PL-13 can be attributed in a remark without using the unrefereed x-nodes as proof inputs. Applied: x-pl-ko and x-am-strong removed from the dependency list and cited in the Repair remark only.

## Gaps

The referee did not prove a gap theorem for a separately specified spectral band. The fluctuation determinant statement and the Cameron-Martin step are justified by the referee only as written in the repaired steps; no uniform-in-history statement is made. The history dependence of the sum over pairs is not treated.

## Checked

Rerun of the mode sum and Parseval subtraction on the stored pair (16 distinct jumps of squared norm two, giving 32): 31.991582, 32.014205, 31.999460 at N = 1024, 8192, 131072. This is arithmetic on one fixed, originally pseudorandomly chosen schedule (review_d3_scratch/geometry.out). The referee checked the conditional factor against the bridge convention of the cited Kurecic-Osborne paper (covariance of increments, quadratic term in (20)-(26)).

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
