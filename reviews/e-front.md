# e-front

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-front, line 6, and section e-front, lines 98-122). The table: "The bounds and all three sufficient exponents hold. The Airy error needs a summable estimate, and the large-time regime and fixed-disorder scope need clarification." Line 100: the explicit projector inequality and the one-sided Bessel sum are the node's readings of the source prose, and both are correct; "weak-disorder large-time regime" is undefined; the node's Scope remark repeats the report table's claim about a growing block error, whereas it is the upper estimate that grows at fixed sigma.

## Repairs

1. (a), step <1>1: kernel K(u) = J_0(2Ju)^2; bound |J_0(x)| <= 4/sqrt(x) by removing arcs and integrating by parts; |K(u)| <= (1+8/J)/(1+u); B_J = 2(1+8/J); Duhamel remainder, Wick bound E|V_x Y|^2 <= 3 sigma^2 E|Y|^2; C_B = 2 sqrt(B_J); short-time C = sqrt(3)/2; justification on the lattice by finite boxes. Applied (step <1>1, sub-steps <2>1 to <2>6).
2. (b), step <1>2: replace "in the weak-disorder large-time regime" by "for t>0, sigma>=0" (claim at sigma = 0 by D = 0); doubling, dyadic iteration with C_1 = 4 C_B^2, bound 2 C_1 sigma^2 L log^2(2+L) also for L<1; equal blocks with n = max(1, ceil(sigma t)); population 4 Theta. Applied (statement (b), step <1>2, sub-steps <2>1 to <2>4).
3. Scope sentence about the fixed-sigma block error replaced by "At fixed positive sigma the right side of (2) grows, so the estimate gives no vanishing comparison." The actual propagator differences are bounded by two. Applied (Scope remark).
4. (c), step <1>3: Bessel law, critical points, characteristic function J_0(4Jt sin(nu/(2t))), exponents. Applied (step <1>3).
5. (d), step <1>4: uniform summation detail: contour shift by i a^(-1/3), phase and exponent bounds, |J_n(2a) - a^(-1/3) Ai(z_n)| <= C'' a^(-1) e^(-z_n), |Ai(z_n)| <= C e^(-z_n), Euler-Maclaurin with mesh a^(-1/3), square escape 4Q - 4Q^2, exponents alpha > 7/9 and alpha > 8/9. Applied (step <1>4, sub-steps <2>2 to <2>5).
6. Dependency list unchanged (dictionary); CH-2 and CH-3 are cited in a remark only.

## Gaps

The estimate gives no vanishing comparison at fixed positive sigma and does not address the kinetic time t ~ sigma^(-2). The referee leaves the constants c_J as written (not calibrated). The sampled diagnostics do not measure the sufficient exponent or control the infinite-volume error of the sampled runs.

## Checked

From Ai'' = z Ai: I(z) = Ai'(z)^2 - z Ai(z)^2; with the gamma values of Ai(0) and Ai'(0): I(0) = 0.06698748378 and second coefficient 0.23414054616. Clean deterministic Bessel sums 0.2366331, 0.2359758, 0.2348408 at J = 1, t = 32, 256, 8192. The three sampled diagnostics use 24 Gaussian draws each; the reported sizes, standard errors and clean differences agree with the archived output.

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
