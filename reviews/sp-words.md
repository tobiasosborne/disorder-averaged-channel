# sp-words

## Verdict

CORRECT. REVIEW45 verdict table, row 2 (line 10): "CORRECT | The fixed-word formula and remainder hold. Independent one-hop multiplication is FALSE even in the identical self-avoiding sector." Section 2 (lines 32 to 46), steps 1 to 5, in particular step 3 (lines 38 to 42: exact pair weight $C_n\,\mathbb E[(1-s(Z)/(\sigma t))_+^n]$, relative deficit between zero and $\min\{1,n\sqrt{n(n+1)/(2\pi)}/(\sigma t)\}$) and step 4 (line 44: "Two hops have $C_2=\pi(J^2t/\sigma)^2/\sqrt3$. [...] Their ratio is $2/\sqrt3$. [...] This is a counterexample on a straight two-hop word of the plane."). Accepted statement 2 (section 9, line 223) is the wording of the node; earlier nodes used: e-cone (a-c) for the word representation and the cone disintegration, e-saddle (a) only for the bridge determinant if included.

## Repairs

None required. The node follows the referee's accepted statement: the independent multiplication of the one-hop rate $\sqrt\pi J^2/\sigma$ is labelled FALSE as part (e) of the statement, with the exact $n$-hop leading weight and its relative deficit in part (c).

## Gaps

The leading fixed-pair power $k-1+\sum_{\rm exclusive}(a_x^{\rm active}-1)$ is recorded only as a remark in the node (it is the result of e-cone (b, c); the referee notes that it refers to the simplex integral in fractions, before the hopping and time prefactors). The report's step 5 (comparisons with s-cone, f-expansion, f-obstructions, e-obstructions, s-coefficient, w-window, m-joint) is a set of comparisons: "These comparisons supply no estimate when $t\to\infty$ at the benchmark simply by dropping high hopping orders." The general-$n$ factor $2^{n/2}/\sqrt{n+1}$ and the eleven-hop specialization of the report's section 4.2 were not separately refereed (the referee checks $n=2$).

## Checked

Closed-form identities written out by the referee in section 2 steps 3 and 4: the simplex volume $(1-s(u))_+^n/n!$, the determinant $n+1$ of $I+\mathbf 1\mathbf 1^{\top}$, the Dirichlet tridiagonal Hessian with eigenvalues $4\sin^2(\pi j/(2n+2))$ and determinant $n+1$ by recursion, the one-hop integral $2J^2\int_0^t(t-u)e^{-\sigma^2u^2}du$, $C_2$, the ratio $2/\sqrt3$ and the two-hop eigenvalues $1$ and $3$. No script was run for this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (parts (b), (d), step 3.2, comparison remark): CORRECT AFTER REPAIR, with a change of the statement. The exponent in (1) is nonpositive (two identical one-hop words, all ket time at the launch and all bra time at the landing, give exponent −σ²t² < 0); the minima and the positive Hessian concern the nonnegative Gaussian cost σ²‖l − l'‖²/2. Parts (b) and (d) now name the cost, with the referee's wording. Step 3.2: the justification is the referee's (dropped coordinates, quadratic metric I + 𝟏𝟏ᵀ, eigenvalues 1 and n + 1, determinant n + 1). The comparison remark specifies the sector (identical self-avoiding n-hop pair; ratio of C_n to the time-ordered independent one-hop product π^{n/2}(J²t/σ)^n/n! is 2^{n/2}/√(n+1)); it stays a remark. Step 3.3 (rescaling u = Z/(σt) giving (2)) is correct as written.
