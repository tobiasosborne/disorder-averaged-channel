# b-soft

## Verdict

Table row B (REVIEW10 line 6), full soft-width lower bound (8) and explicit (10): "Correct as written. A subinterval constraint bounds the signed Schur form while losing negligible reference mass, and the cyclic lower bound and local limit yield the stated constant." Table row D (line 9): "Correct with a stated repair. ... specify that the full soft-step normalizer is retained under the subinterval restriction." Discussion: \S3 lines 81-107; \S5 lines 135-139.

## Repairs

- REVIEW10 \S5 (line 139): "the proof uses the full normalizer \(Z=K_0(h^2)\), then pays for the exceptional increments under the product law. In fact (167) with \(j=i+1\) restricts retained log steps to \(|Y|\le9\ell/8-\log512\). The former cutoff \(|Y|\le\ell+\log4\) would bound \(he^{|Y|}\) by a fixed constant and discard a nonzero constant from the step-width expansion. The new estimate incurs no such step-width loss." Applied in `nodes/b-soft.tex`: the statement and the proof use the full \(Z_h=K_0(h^2)\) in (1) and (2); the remark "Repair" records the restriction \(|Y|\le9\ell/8-\log512\).
- The result is one-sided (REVIEW10 \S5 line 139: "Line 11 already describes the result as one-sided"): remark "Repair" and "Scope".

## Gaps

- No matching upper bound; the two-sided equivalent on the wide window and the lattice value of \(c_0\) are open (line 139). "Equality of the lattice coefficient with the isolated-chain value would require an upper estimate" (line 107).
- The form of the candidate law in part (c) is not displayed in the report; the referee writes "a candidate base \(4Mh\ell(1+c_0/\ell+o(1/\ell))\)" (line 107).

## Checked

- Sea probability: union bound for exclusion within \(2h^{1/4}\) costs at most \(4M(2L+1)^2h^{1/4}\); half-moment at most \((8\sqrt h)^{k+2}/[2(1-8\sqrt h)]\); failure probability at most \(128h^{1/4}2^{-k}\); sum over ordered pairs at most \(384(d+1)h^{1/4}\) (line 83).
- \(h^2\sinh(2\ell)\le1/2\) so \(Z\ge\ell\); \(h\E e^{\pm Y}\le\sqrt{\pi/2}/Z\); \(\Pr(\mathcal G^c)\le2dh^{1/8}\) (line 85). On \(\mathcal G\) the potential correction is at most \(h^{3/2}+2h^{11/8}\le4h^{11/8}\) (line 87).
- Form error \(512h^{5/4}\sum_{k\ge1}k^22^{-k}=3072h^{5/4}\le h\); signed cofactors of a row-sum-zero symmetric matrix; \(h^d(1-h)^d\) and \(h^d(1+h)^d\) (lines 89-93).
- Mark density, energy cut \(h^{-1/6}\), density comparison \(16(d+1)h^{11/8-1/6}\), Gaussian square completion, sign sum, losses at most \(10^8(d+1)^2h^{1/4}\), volume error below \(h^{2d}\) (lines 95-101).
- Cyclic inequality, \(L^1\) convergence of \(Y/\ell\), variance \(1/3\), bounded fourth moment, Fourier bound \(2/|t|\), \(\varphi_h(t)\le e^{-t^2/12}\), far integral \(8\cdot2^{-d}/(d-1)\), \(\int(2\cosh v)^{-1}\mathrm{d}v=\pi/2\), constant \(\sqrt{3\pi/8}\); bad-event loss at most \(2\ell h^{1/8-5/2000}\); (11): \(e^{c_0}\ge e^{(\log2-\gamma)/2}\) at \(d=\lfloor\ell\rfloor\) (lines 103-107).
- Exact algebra checks on \(7\times5\) (referee) and \(6\times3\) (author) patches, identities only (line 169).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
