# oc-cells

## Verdict

REVIEW56 section 1, component table, row Lemma 4 (line 31): "**CORRECT**. Checked for both square and narrow tiles (down to short side $1$) and coincident artificial ports $\lambda\le a_0$; formula (7) and Step $\langle1\rangle5$ monomial extraction verified symbolically and to 48+ digits." Round 1 of at most 2. Status in NODEMAP: checked.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- Nothing is proved or claimed for the magnetic hopping $A_\phi$ with $\phi\notin\pi\mathbb Z$ (REVIEW56b, lines 14 to 28 and the table of section 3). The referee's table (section 3, rows 8 to 12) lists Lemma 4 as surviving for $H_\phi$ with modifications; row 10 notes that a literal claim of step 1.2 ($b\ge10^{-200}e_*$ on all first-layer sites) fails there while step 1.5 survives. None of this is in the node, which is for the real symmetric case.
- The miniature planar tiles of the referee's checks are checks of formulas and of code, not evidence about the lattice; the walk estimate of step 1.2, the integral bounds of step 1.3 and the counts of step 1.6 were checked by reading.

## Checked

REVIEW56 section 2 question 7 (lines 199 and 206 to 207); scripts `verify_identities.py` and `verify_extra.py` in `review56_gemini_scratch/`, `nice -n 10 python3 -B <path>`, no sampling. 60-digit `mpmath` on a miniature square tile $V=[-3,3]^2$ without its four corners, 24 boundary sites $B$ with four corner triples, 8 exterior sites, coincident artificial ports $\lambda>0$ on the root, $I$, $O$, $B$: $k_*=(\widehat D-iI)^{-1}\widehat k=P(D-iP)^{-1}k$ ($<10^{-50}$); $|S_{j'a}|=2|\widehat k^{\mathsf t}u_P|$ ($<10^{-50}$); $c'(r)=-\|(A_0^{-1}p_0)_{Z^+}\|^2$ and $g'(r)=-u_{Z^+}^{\mathsf t}u_{Z^+}-(c'/a_0)g^2$ ($<10^{-30}$); formula (7) ($<10^{-48}$); tridiagonal structure and $|\det|=1$ of the endpoint cofactor on the paths $P_y$, corner and side sites ($<10^{-55}$). Exact `sympy` on a $2\times3$ outer patch with symbolic shifts $r$, absorptions $\lambda$ and general Schur matrices: the coefficient of $\prod_{x\in O\setminus P_y}t_x$ in the expanded six-variable polynomial $(b_\lambda/e_*)^{\mathsf t}\operatorname{adj}(D_O)l_b$ equals $\pm(b_\lambda/e_*)_{\mathrm{start}}(l_b)_y$ identically, with no dependence on $r$ or on the diagonal on $P_y$. Gram matrix of $1,x$: smallest eigenvalue $0.065741\ldots>1/16$ (line 202). REVIEW56 question 3 item 1 (line 87): $c=p_0^{\mathsf t}A_0^{-1}p_0\in[0,2/3]$ is a deterministic function of $(q_I,q_O)$ alone, and the root variable has conditional density $\le2L_j^{32}$. REVIEW56b section 5 item 2 (line 194): in the multiaffine expansion of step 1.5, deleting $O\setminus P_y$ leaves a tridiagonal path whose endpoint cofactor is a strictly triangular matrix with $-1$ on the diagonal, independent of $q|_{P_y}$ and of the shift $r$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
