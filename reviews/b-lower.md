# b-lower

## Verdict

Table row A-lower (REVIEW10 line 5): "Correct as written. Local detuning controls the deletion shift at the chosen width, and the anchored form bounds the determinant uniformly in length." Table row A (line 3): the brackets (1) "Correct as written". Discussion: \S2 lines 75-79.

## Repairs

- None required.

## Gaps

- None recorded; the lower bound is one-sided and gives no limit in \(d\) at fixed \(h\).

## Checked

- Spectral expansion and Cauchy-Schwarz: \(|G_{0d}(i\eta)|^2\le(\sum_j|u_j(0)u_j(d)|^2)(\sum_j|E_j-i\eta|^{-2})\le(N/\eta^2)\sum_j|u_j(0)u_j(d)|^2\) (line 75).
- The six negative-log terms of (7) bounded by \(1616\ell^{1/8}e^{-\sqrt\ell}\), \(4e^{-9\ell}+64e^{-\ell}\), \(8\ell^{-1/2}\), \(5e^{-8\sqrt\ell}\), \(8e^{-\sqrt\ell/2}\), \(2\pi\sqrt{32}e^{-5\ell/2}\), each at most \(\ell^{-1/4}=p^{-2}\) for \(\log\ell\ge10000\); "even \(8p^{-2}\) suffices in the printed \(10p^{-2}\)" (line 77).
- Patch error: terms \(4h^L\) and a polynomial in \(L\) times \((8\sqrt h)^{L/2}\); smaller inverse rate \(50(\ell/2-\log8)>2\ell\) against \(-\log b+10/p^2<2\ell\) (line 79). The description of the old factor-of-four loss (REPORT9 \S6.3) is accurate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
