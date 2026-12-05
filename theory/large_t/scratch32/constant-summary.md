### Plateau coefficient from the boundary pairings

All entries are deterministic floating point without certificate. These boundary grids have radius 12 and a common height cutoff within each disorder. The benchmark height cutoff is \(-185\), and the strong-disorder cutoff is \(-242\). The fits are linear in \(N^{-1/2}\) on \(256\le N\le2048\) at the benchmark and \(256\le N\le1024\) at strong disorder.

| \(h\) | Boundary grid spacing | \(N=512\) | \(N=1024\) | \(N=2048\) | \(N=4096\) | Primary extrapolation |
|--:|--:|--:|--:|--:|--:|--:|
| \(1000/2309\) | .25 | 12.59634 | 12.37259 | 12.21495 | 12.09100 | 11.83240 |
| \(1000/2309\) | .125 | 12.57967 | 12.35576 | 12.19801 | 12.07408 | 11.81517 |
| \(1/16\) | .25 | .313601 | .316413 | | | .323486 |
| \(1/16\) | .1875 | .313514 | .316325 | | | .323398 |

I quote **\(\mathfrak c_{1000/2309}=11.81\pm0.10\)** as a numerical estimate. On the two benchmark grids the principal extrapolations differ by .0172. Changing fit windows and allowing a term in \(N^{-1}\) gives extrapolations in \([11.7759,11.8354]\). I took a half-width of .10 to encompass that spread and allow for residual mesh and depth sensitivity. The \(O(N^{-1/2})\) upper bound for the boundary-series tail does not prove that the tail begins with a multiple of \(N^{-1/2}\). At \(h=1/16\) the corresponding estimate is \(.323\pm.003\); this value sets the normalization in the strong-disorder plateau table.

The benchmark static cylinder calculation at \(d=1000\), in mesh-rate-corrected units \(d^2Q_d(\infty)/\beta_{\rm grid}^{d-1}\), gives \(11.61242\) and \(11.59578\) on the .25 and .125 grids, giving ratios .9833 and .9819 to the central coefficient estimate. This can be compared with the direct Riccati value \(14.0579\) on the coarse grid and \(12.3244\) on the fine grid. The residual amplitude change is appreciable in the Riccati grids, even after the leading exponential rate is removed. The independent static values give the more stable estimate of the continuum prefactor at this distance. At \(d=48\) the REVIEW27 static discretization with spacing .25, radius 10, depth 50 and 80 lead updates gives \(8.44973\) on a ten-node Gauss–Legendre energy rule. I used this run as an early normalization check.

Logs and fit windows are available in [boundary-coarse.txt](scratch32/boundary-coarse.txt), [boundary-fine.txt](scratch32/boundary-fine.txt), [boundary-strong-coarse.txt](scratch32/boundary-strong-coarse.txt), [boundary-strong-fine.txt](scratch32/boundary-strong-fine.txt) and [constant-fits.txt](scratch32/constant-fits.txt).
