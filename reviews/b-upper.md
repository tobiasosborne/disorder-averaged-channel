# b-upper

## Verdict

Table row A (REVIEW10 line 3): "Correct as written." Table row A-upper (line 4): "Correct as written. All nonterminal extreme ratios occupy disjoint pairs of bounded weighted log area, leaving a width asymptotic to \(2\ell\) per log coordinate and a single polynomial terminal cost." Discussion: \S1 lines 14-49.

## Repairs

- None required. Referee remarks: the inequalities have slack at \(\log\ell\ge10000\) (line 16); the coefficient in the weight step is at most \(7200\,\ell^{6+1/4}\le\ell^{15}\) (line 47); the \(4M\) base uses information about two consecutive ratios, whereas the \(2eM\) envelope of REPORT8 F3 uses only one-pivot conditional tails (line 43). These are recorded in the remarks of `nodes/b-upper.tex`.

## Gaps

- The "weighted susceptibility" is used in the report without a displayed definition; the referee does not supply one.
- The referee does not give a separate verification of the statement (c) at \(K=4h+\sqrt{2\theta d}\) beyond lines 49-50 of the review (constant \(C_h'\), expected root spectral mass in the tail, \(1+K\) of zero asymptotic log cost per unit distance).

## Checked

- Hand verification of the inequalities listed above (lines 16-49), including \(\log(e_0[40(\ell+1)]^m)<-3\ell/2\) and \((4m(m+1)+2m)h^{3/2}+20(m+1)^2\ell(\ell+1)h^{3/2}<\log2\) (lines 21-31), the area bound \(\int_{2\beta}^\infty(\mathrm{d}t/t)\log[(t+\beta)/(t-\beta)]\le4\) (line 37), \(m(5\log\ell/\ell+4/\ell^2)<\log2\) (line 43), \(h^{2s}/b^2=e^{2/\ell}/(16M^2\ell^2)\le\ell^{-2}\) (line 47).
- Exact rational arithmetic on an open \(7\times5\) patch (line 169): two-cut identity with distinct and coincident middle sites; the path congruence with its triangular slopes and inverse endpoint factor. The author's check is on a \(6\times3\) patch. Identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
