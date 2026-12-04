# b-bracket

## Verdict

Table row A (REVIEW10 line 3), fixed-disorder brackets (1): "Correct as written. The box contraction and buffered-strip lower bound give the two spatial rate bounds at each stated fixed disorder." Table row D (line 9), one-page scope and wording: "Correct with a stated repair. State the rate constant in the \(h\downarrow0\) limit and specify that the full soft-step normalizer is retained under the subinterval restriction." Table row E (line 10), explicit error terms in (1): "Correct as written." Detailed discussion: \S1 lines 14-49, \S2 lines 51-79, \S5 lines 133-141, \S6 lines 143-165.

## Repairs

- Rate constant (REVIEW10 \S5 lines 135-139): the statement "both inverse rates have the constant \(-\log(4M)\) after subtracting \(\ell-\log\ell\)" must be given as \(\lim_{h\downarrow0}[r_\pm(h)-(\ell-\log\ell)]=-\log(4M)\). Applied in `nodes/b-bracket.tex` as part (c), display (2), step \(\langle1\rangle5\), and in the remark "Repair".
- The enclosure width \(20\log\ell/(m+2)+10/p^2\) is strictly positive at every fixed \(h\) and vanishes only as \(h\downarrow0\): part (b) and the remark "Repair".
- "The ratio of the two exponential bases ... refers to rate envelopes, with subexponential distance factors permitted": part (b).
- Existence of \(\lim_{d}-d^{-1}\log Q_d(\infty)\) at a given \(h\) remains unproved: remark "Scope".

## Gaps

- Existence of the limit in \(d\) at fixed \(h\) (REVIEW10 line 135: "remains unproved").
- The theorem is proved only for \(\ell\ge e^{10000}\); the thresholds \(1122^8\) and \(15429^8\) evaluate the error formula only (line 165).
- The wide-window two-sided equivalent, the exact lattice correction, the wide-window time profile and fixed-disorder rate existence remain open (line 139).

## Checked

- Error terms at the proved onset \(\ell=e^{10000}\), \(p=e^{1250}\) (lines 145-156): \(20\log\ell/(m+2)=2.709739964765739\ldots\times10^{-538}\) and \(10/p^2=1.835672669162157\ldots\times10^{-1085}\).
- Gap function \(F(p)=160\log p/(\lfloor p\rfloor+2)+10/p^2\) (lines 158-165): first below 1 at \(\ell=1122^8\approx2.51156\times10^{24}\) (interval minima 1.000467644001, 0.999704468253, left limit 0.999831268156) and below 0.1 at \(\ell=15429^8\approx3.21146\times10^{33}\) (0.1000020051425, 0.09999619659938, 0.09999686860134).
- Exact algebra checks on \(7\times5\) and \(6\times3\) patches (line 169), identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
