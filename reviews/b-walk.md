# b-walk

## Verdict

Table row A-lower (REVIEW10 line 5): "Correct as written. Local detuning controls the deletion shift at the chosen width, and the anchored form bounds the determinant uniformly in length." Discussion: \S2 lines 59-73.

## Repairs

- None required. The report's display (3) contains a misprint (`qquad` without a backslash), recorded in the remark "Scope" of `nodes/b-walk.tex`.

## Gaps

- None recorded beyond the general limitation that the exact computations verify identities only.

## Checked

- Row and column sums \(3H_0/(hq)\) with \(4hq/a=4e^{-\sqrt\ell}\) and \(4h/(aq)\), and the error norm \((3e^{-4\sqrt\ell}+\eta+3H_0)/(hq)+q^{-2}\le\epsilon\) (lines 61-65); the Jacobian with the factor \(h|\mathrm{cof}_{0d}F(0)||u_n|\) (line 67); the confinement bound with \(1-\operatorname{sinc}x\le x^2/6\) and \(D/W\le1/p\) (line 69); the singular values of \(L^{-1}\), the product inequality \(s_{2j-1}(AB)\le s_j(A)s_j(B)\), \(j=\lfloor(k+1)/2\rfloor\ge k/2\), \(\int_0^\infty\log(1+g/x^2)\mathrm{d}x=\pi\sqrt g\) (line 73). (Here \(H,F,D,L,q,W\) are the report's symbols; the node file uses the renamed ones.)
- Exact rational arithmetic (line 169): the \(7\times5\) patch (referee) verified the Schur reconstruction, signed cofactors, both coordinate Jacobians and the anchored form; the supplied \(6\times3\) check (author) also passed. Identities only; the two runs used a few core-seconds. All non-algebraic estimates are analytic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
