# Audit of the repaired draft nodes (REVIEW_D1, REVIEW_D2, REVIEW_D3)

Compared, for each node: `git diff HEAD` of the node file against the referee's section (every written-out repair, with the referee's formulas, constants, ranges and hypotheses); that nothing the referee judged unproved or wrong stays in the statement; the dependency list of `\nodehead` against the `\nref` citations in the statement and proof environments and against the "depends on" cell of `consolidation/dagrows/{x,e}.md`; `reviews/<id>.md` against the referee report. The mathematics was not judged. Status columns were not touched.

Method note: the dependency comparison was done by a script over all sixteen files. All heads equal the citations after the two corrections below; all heads equal the dagrows cells.

## x-ch-series (REVIEW_D1)

Compared: setting sentence (line 5), weighted divided-difference bound (c) with the supplied step, part (e) rounded values, check remark, positivity remark (referee's example), proof steps renumbered.

| location | discrepancy | correction |
|---|---|---|
| statement, setting | "Every part holds for every finite real time and every sigma >= 0" stood beside the new restriction "formulas with ordered time simplices are stated for t >= 0; negative-time entries follow from K(t)=conj K(-t)". The referee's repaired statement (REVIEW_D1, x-ch-series, source comparison) gives only the two sentences about t >= 0 and negative times. | Reduced to "Every part holds for every sigma >= 0." (changes the stated range of time; severity A). |
| proof, step <1>3 <2>1 | `\nref{x-ch-dilation}` inside the proof ("without a dependency back to x-ch-dilation") made x-ch-dilation a dependency by rule 10, creating a cycle with x-ch-dilation which depends on this node. The referee's phrase is a statement that there is no dependency. | Replaced by `\texttt{x-ch-dilation}` (plain text). Head and dagrows stay "dictionary". |

Other repairs present and exact: weights (-1)^n sigma^{2n} prod eta_{c_j}; the bound (2 sigma^2 t^2)^n/n! (4d|Jt|)^m/m!; the false-in-unweighted-reading example is in the review record; (e) values 0.239611757594059 i, 0.239611757594058 i, 9.0e-15; check.py sentence; subscript note for K_{13;03}; signed-truncation example (eigenvalues (1 +- (1 - sigma^2 t^2))/2, negative for sigma^2 t^2 > 2). Review record: faithful (note on the audit correction appended to repair 1).

Unresolved: none. Node states exactly what the referee accepted: yes (after the correction).

## x-ch-dilation (REVIEW_D1)

Compared: line 17 replacement ("Each Wick pair supplies one shared momentum variable, with opposite signed kicks at its two endpoints and the branch chosen separately at each endpoint"); generator domain in (c); the semigroup/Cesaro/Abel statement and its proof (step <1>4, <2>1-<2>3, Taylor expansion with 2 sigma^2 P_off, Phi_{2t} - Phi_t^2 = -2 sigma^2 t^2 P_off + O(t^3), multipliers T^{-1} int e^{-it lambda}, p/(p+i lambda), clean J != 0 counterexample); remark replacement ("The bound (5) applies for m > Lambda ..."; Lambda = 21856.6656, least integer 21857); non-uniform resolvent convergence at p = 0 (J = 0, vacuum coefficient e^{-sigma^2 t^2}, even N truncation, positive 1/p term).

No discrepancy. The "register comment" that Phi_t is not a semigroup and that the t = infinity value is carried by ker L is gone from the statement and replaced by the referee's qualified version. Dependencies (x-ch-series) agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## x-ch-laplace (REVIEW_D1)

Compared: w_in for the input site in lines 5 and 9 (setting, (1)); E exp(-i t lambda S_N); insertion after (7) ("(7) holds with the full resolvents for every p > 0; p > 4d|J| is the sufficient range for using the walk expansion (6)"); proof of (7) with the Fourier convention, adjoint resolvent, 1/p bound, p/2 > D|J|; replaced final scope remark (order-1/N contribution, finite evaluation at each cutoff in (1), absolutely convergent corrections in (4), no finite special-function representation established, p > 4d|J|); normalised Abel average p int e^{-pt} Phi_t dt with the meaning of x-ch-dilation (c).

No discrepancy. Dependencies (x-ch-anylaw, x-ch-dilation, x-ch-series) agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## x-ch-anylaw (REVIEW_D1, ACCEPT)

Compared: w_in in lines 5, 19, 26; "any common real probability law; no moments are assumed"; the absolute-sum sentence at line 29 (sum over alpha, beta of |J|^{m+n} int |d_z d_w Psi| dE dE' finite); line 50 (eta > 4|J|, eta > 4 at J = 1, exponentially increasing prefactor, formula and convergence hold for every fixed t > 0).

No discrepancy. Dependencies agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## x-ct-continuum (REVIEW_D1)

Compared: hypotheses of the Hsu-Labbe input in (a); scaling and unitary change of length (steps <1>1-<1>3 vs the referee's (a) paragraphs); the replacement reading of the determinant claim in (b) and the proof (step <1>4: Fourier convention, pair measure, signed transfers, matrix Q, box approximation, branch of the root); proof of (4) (step <1>5); exact replacement calculation for (5) (step <1>6, I_2, I_3, constants, t = 0); replacement text for (d) and its proof (step <1>7, exact t^2 coefficient sigma_wn^2 a^{-d}(1 - 1/M_sites), Born limit); literature qualifiers.

| location | discrepancy | correction |
|---|---|---|
| (d), after the replacement text | An added sentence "They are not a statement about the full lattice time series (see step <1>7)" is not in the referee's replacement text, which ends "These calculations concern the escape observable at second order in the disorder." | Sentence removed (severity C; it was an addition, not a change of constants). |
| (b), after the reading of the determinant claim | The original "Every momentum integral of every diagram is thereby a finite determinant at each order" had been changed to "The momentum integral of every diagram ...". The referee asked for no change there. | Restored "Every momentum integral of every diagram ..." (C). |

Dependencies: none (dictionary); agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes (after the corrections).

## x-am-strong (REVIEW_D2)

Compared: part (b) last sentence; (d) exact threshold sigma/J = 8 sqrt(2 pi)/3^{1/4} (about 15.24) and the strict criterion sigma/J > 8 sqrt(2 pi) e^{8a/r}/(r+1)^{1/(2r)}, r = R + 1; (f) trial vector xi_j and the recursion; (i) tail bound C Q^4 (5 - 4Q)/(1 - Q)^2; bulk scope in (k) and (l); "dressed observable"; C_{k,v} in place of G at the two total-moment errors (steps <2>1, <2>2 of <1>4); locality repair at step <1>5 of the proof of (16); explicit constants (density bound (2 pi sqrt 3)^{-1} e^{-(s^2+u^2)/6}, the logarithmic integral bound, the envelope and flattening cost 8 zeta (1 + M^2) h^2/sqrt(pi), the constants L, C, F, N_2, L_2, C_2, the constant of (16), the far and near event bounds, C_{m,k,M}, the window 0 < s <= (1 + 4M)^{-2}).

| location | discrepancy | correction |
|---|---|---|
| (a), end of the statement | The referee's scope qualification "These arguments apply for t >= 0, with time reversal giving the corresponding conjugate formulas" (REVIEW_D2, x-am-strong, (a), (1)) was not transcribed. | Added at the end of (a), marked as the referee's scope (restriction of the stated range; severity B). |

Decisions asked for:

* Omitted ring-trace and rare-event arguments. The referee writes (opening paragraph of the section) that "the node omits the ring-trace estimate, the physical density rescaling and moment check, and the cutting-window rare-event corollary from the manuscript", and gives the arguments for the omitted ring check and the omitted rare-event statement of (k). These are observations about the manuscript, not repairs; the verdict is ACCEPT AFTER REPAIR for "parts (a)-(l) with the bridge-bound wording, notation, bulk scope and locality repairs below", and the node's statement contains none of the omitted items. The acceptance does not require them in the node. Nothing to transcribe; `reviews/x-am-strong.md` lists them as a gap, which is right.
* "The (17) constants stay non-explicit". The referee supplies explicit constants for (16) (the constant 3 m^2 (k 2^k)(m+1) C^2 64/(2 pi sqrt 3)), for the envelope and flattening cost entering (17) (f <= 2(1 + M^2)/(1 + u^2); cost <= 8 zeta (1 + M^2) h^2/sqrt(pi)), and for (18) and the window, but writes no single closed constant for (17). The original sentence "The constants are not explicit" is replaced in the node by "The constants of (17) are not explicit; explicit admissible constants for (16) are given in step <1>6". This is consistent with the referee's report, which does not claim an explicit (17) constant, and the node's explicit constants are the referee's. The acceptance does not require an explicit constant for (17). No change.

Dependencies (in-ko) agree with citations and dagrows; the former hidden dependency on x-ic-xxz is gone (referee's locality repair). Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes (after the correction).

## x-pl-planb (REVIEW_D2)

Compared: J, sigma > 0 (and the J = 0 remark); finite detector B containing o; connected square lattice for (b); proofs of (2), (3), the zero-regulator claim (exact statement quoted, tail bound 4(sigma^2 + ||b||^2)/M^2 + 4/(pi M), Abel and Cesaro plateaux); F_B with E S_B; (b) proof (common fixed points, C = V* 1_{0}(L) V, non-projection via s-energy (c), I = [5 + 12h, 6 + 20h], Chebyshev, composition); (c) (||psi|| = 1, mesh with endpoints, norms sqrt 2 J and 2 J, concavity); (d) (resultant, Weyl, charts, Riemann-Lebesgue, replacement of the "no uniformity" sentence); sampled check remark (0.72577(151) vs 0.72718, 0.75067(149) vs 0.74988, 1.15 standard errors, reduction 2.4 to 5.3).

Observation, nothing changed: in step <1>3 of the proof of (b) the node adds "whereas the 1-eigenspace of C is zero by step <1>1; hence C is not a projection". The referee writes "A nonzero orthogonal projection must have a nontrivial 1-eigenspace, so C is not a projection" after having proved that the only common fixed kernel is zero; the added clause only joins those two referee statements. Left.

Dependencies (x-ch-dilation, s-energy) agree with citations and dagrows. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## x-pl-ko and x-pl-ko-open (REVIEW_D2, PARTIAL)

x-pl-ko compared part by part with the referee: (a) pinched-limit statement, entire extension, essential singularity, root loss 8 h^2 + O(h^4); (b) two-site formula check (1 - e^{-c_0/(1-mu)})/2, c_0 = 4 h^2, plateau 0.25012, non-commutation in the finite setting, observations on the dimer (first retained highest orders 10 and 19, partial sums 0.498 and 0.542, not a bound); (c) "1 - mu bounded away from zero", finite-volume population statement with V at variance sigma^2 and the Hilbert-Schmidt version with D_V, scale counting, conjecture dropped; (d) with p > 0, kappa >= 0, trace-one inputs; (e) 1 - 2q + 12 q^2 + O(q^3) with remainder <= 120 q^3, I(0) = 6 - 8/pi = 3.4535209105..., log coefficient 12/(8 pi), 1 - 2q + (12 - I(0)) q^2, the coefficient (6), the referee's replacement sentence, the disclaimers; (f) Schur complement sign, T = P a0^2 [a0^2 + (ad H)^2]^{-1} P, bounds (2DJ)^2, Jensen, "large-dephasing region", plateau repair (Abel compression always; invertible a.s. in finite volume; K_V = Pi_V^{-1} - I), shares clarified, model values; (g) cosine basis and Euclidean norms, (i) stochastic integral, (ii) Hermiticity statement, (iii), (iv') with the 4 m^2/(pi^2 N) bound and the o(1/N) agreement, (v). Every part kept is among those the referee judged proved ((a), (b), (d), the finite-volume population statement of (c), the perturbative coefficient of (e), the resolvent statements of (f), (g)(i)-(iii),(v)); the unqualified claims are absent from the statement. No discrepancy found.

x-pl-ko-open compared with the original node (git HEAD): (a) the inner limit (3) stated for a general graph including the infinite lattice; (b) the static diffusion constant has no logarithm in two dimensions (with the original qualifying remarks on the weak-localisation logarithm); (c) Pi_V = (1 + K_V)^{-1}, K_V = lim M_V(a_0)/a_0, in arbitrary volume; (d) J -> J e^{-b/(pi^2 N)}, N of order b modes. These are the original statements; the remark "Why not proved" quotes the referee. No proof environment, status draft. Dependencies (x-pl-ko, in-ko) agree with the citations in the statement and with the dagrow. Review records: faithful.

Unresolved: none. x-pl-ko states exactly what the referee accepted: yes. x-pl-ko-open states what the referee did not accept, and only that: yes.

## x-ic-xxz (REVIEW_D2)

Compared: setting repair, (5) restricted to subsets of B (counterexample B empty), the window, the explicit estimates of (a), Gram determinant of (b), lemma (4) with the adjoint Duhamel and fewer boundary terms at a clipped boundary, the box argument (diameter 2m, spectators, m_0), the seven pairs in [-4, 4], the envelope 2(1 + c^2)(1 - e^{-y^2})/y^2, the repaired first sentence of (g), the Taylor bound a v^2/2, positivity and infinite mean in (h), and the updated remark on dependence.

| location | discrepancy | correction |
|---|---|---|
| setting, parenthesis on spectators | The agent added "parts (a) and (d)--(h)" to say which parts the bulk requirement covers. The referee says "for the bulk coefficients and typical law", and "part (e) requires -4,...,4". | Enumeration removed (the referee's wording kept; C). |

Dependencies (in-ko, x-am-strong) agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes (after the correction).

## e-saddle (REVIEW_D3)

Compared: finite-projection reading of (1) and the increment functional; the replacement of the background assertion; counterexample to injectivity, [A, P_x]|x> != 0; the fixed-history factor exp[-h b/(pi^2 N) + O(b/N^2)] and the N^{-2} example; the precise replacement for the gap statement and its proof (Riesz circle b/2, real part, test functions); (d) phase and e^{8a}; the check values 31.991582, 32.014205, 31.999460.

| location | discrepancy | correction |
|---|---|---|
| head vs proof | The head lists `in-ko` but no `\nref{in-ko}` stood in the statement or proof after the agent removed x-pl-ko and x-am-strong (the proof mentions the Kurecic-Osborne expansion without citing it), so head and citations differed. | `\nref{in-ko}` added at "the diagonal term of the Kurecic-Osborne hopping expansion" in step <1>1 <2>1, which is where the proof uses the cited bridge convention. Head, dagrows and citations now agree: in-ko, e-cone. |

x-pl-ko and x-am-strong appear only in the Repair remark (attribution), as the referee instructs. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes (after the correction).

## e-split (REVIEW_D3)

Compared: (a) for all positive t, sigma including sigma = sqrt(b)/t, terms b log^2(2+t)/t and b^{3/2} log(2+t)/t, o((Jt)^{-2/3}); norm sentence; the definition of F(mu, t) with eta = (1 - mu) b; measurement and static vertices, W(k), degree-n bound (2|mu|b)^n/n!, odd degrees vanish; passage to Z^2 and identification (finite word factor, e^{8a}, entire continuation, bridge expansion at coupling sqrt(mu b)); Cauchy estimate with 4r and K >= (2/3 + eps) log t/log r; the remark marking H_0 = -JA as the transcriber's reading. No discrepancy. Dependencies (e-front) agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## e-square (REVIEW_D3)

Compared: c_{d,l} and word counts; deletion of dwells, M_n, ring coupling and the potential-maximum moments; the transfer, x_j, y_j, G_j and the error bounds, the exponential transfer, moment sums; bridge limit D => sqrt(2 delta) B and weights; reset limit; covariance 2 delta (diag l - l l^T) and the meaning of the formal D-dot*; corners, Stirling, the one-reset coefficient -(2/3) J^2 sigma^2 delta^2, the joint limit; replacement of "against the limits" by "against sampled estimates ... of the limits"; the formula value 0.94282 labelled an evaluation; the deterministic Psi values 0.9428242998, 0.7419445756, 0.3135755778, 0.03938733975. No discrepancy. Dependencies: head `dictionary`, no citations in statement or proof, agree with the dagrow (in-ko removed by the referee's instruction). Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## e-front (REVIEW_D3)

Compared: the explicit constants B_J = 2(1 + 8/J), |K(u)| <= (1 + 8/J)/(1 + u), C_B = 2 sqrt(B_J), C = sqrt 3/2, C_1 = 4 C_B^2, c_J = 2 C_1; the Bessel bound |J_0(x)| <= 4/sqrt(x); the Duhamel remainder and the Wick bound with factor 3; the lattice justification; doubling, dyadic iteration, equal blocks with n = max(1, ceil(sigma t)), validity for L < 1, "for t > 0, sigma >= 0" in place of the undefined regime, population 4 Theta; the Scope replacement; (c); the uniform Airy estimate with the shifted contour, Euler-Maclaurin, 4Q - 4Q^2, exponents 7/9 and 8/9; the recomputed check values. No discrepancy. Dependencies: none beyond dictionary (CH-2 and CH-3 cited in a remark only); agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## e-gap (REVIEW_D3)

Compared: min-max simplicity (spacing > 8J), resultant argument (spacing > |g| + 8J), the pushforward of w_ij rho_sigma dV with total variation <= 1, the replacement of "neither passage is uniform in N", Hellmann-Feynman, the sign matrix and A_c, the converse and the continuum remark, immersion and the exact Hessian kernel, (3) with the factor two, the replacement beginning of (4) (Euclidean surface measure, orthonormal normal frame, conjugate for (j, i), no global coefficient), the bracket form of the remainder, the Gaussian-null nodal set argument, the check values (7.2e-15, 1.45815e-4, 1.5766005390, 1.5766007437, 0.04166555425, 0.04166555398). No discrepancy. Dependencies: dictionary; agree. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## e-obstructions (REVIEW_D3)

Compared: replacements of (a) (with 1764, 576, -1.64, 15.78674076, -1.52, 9.57348152, -7.04, beta = 2.366694928...; arithmetic spot-checked: 16 - 441/25 = -1.64, 10 - 288/25 = -1.52, 16 - 576/25 = -7.04, 24(log 3 - 1) = 2.3667), (b) (signed coefficient -27.0811000103..., enclosure [2.98990131692931, 2.98990131692932]e-6, Sobol identification, 14 percent), (c), (d), (e) and the six table rows, the remark on (g), the proof steps (E S = 9 sqrt(8/9)/sqrt(2 pi), slope bounds 27.04675 and 27.04681). No discrepancy. Dependencies (e-cone, e-count, e-front, e-gap, e-saddle, e-split, e-square, e-tree) agree with the citations and the dagrow. Review record: faithful.

Unresolved: none. Node states exactly what the referee accepted: yes.

## Summary of corrections

Changed mathematics (severity A or statement range): x-ch-series (time range sentence). Restricting range, added: x-am-strong (a) (t >= 0). Dependency repairs: x-ch-series (proof no longer cites x-ch-dilation), e-saddle (in-ko cited where used). Wording only: x-ct-continuum (two), x-ic-xxz (one).

## Unresolved cases

None that blocked a decision. Left unchanged and noted: the added clause in x-pl-planb (b) step <1>3 (joins two referee statements); the node phrase on (17) constants in x-am-strong (consistent with the referee).

## Build

`nodes/test.sh x`: COMPILED (102 pages), no missing characters, no overfull box wider than 5 pt. `nodes/test.sh e`: COMPILED (51 pages), same. `tools/dag.py assemble`: dag.md written (174 rows). `tools/dag.py check`: FAILED with 40 errors, none concerning an x- or e- node (they concern prefixes p-, u-, i-, d- with missing node files or reviews, outside this audit); no error for the sixteen audited nodes.
