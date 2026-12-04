# EXP1 · Half-plane population on open Gaussian squares

At $\sigma/J=6$, the half-times over $d=4$–10 cannot distinguish the logarithm, cube root, square root or linear law at the stated level. At 4, only the logarithm with a fitted slope survives on $d=4$–16. At 3 and 2.309, all four fixed forms fail on the primary windows. The median-fitted Brownian-bridge curve fails the quartile-width tests at all four disorders. The benchmark reaches $d=26$ with a 6.6% sampling error on the side-81 plateau, with substantial sensitivity to the size of the patch.

## Model and sampling

I diagonalized $H=-A+\sigma\,\mathrm{diag}(g)$ in float64 on odd-sided open squares, centered the launch site, and drew each site's $g$ independently from a standard normal. For each field I averaged the populations in the four half-planes at distance $d$. A corner can contribute to two of these half-planes. The estimated $f_d(T)$ is the sample mean Cesàro population divided by the sample mean diagonal-ensemble population. The four directions share a field and stay together in the resampling.

The earlier finite-strip experiment used importance sampling at much stronger disorder and reached an effective sample size of 1.85 in its farthest cell. EXP1 uses ordinary samples on square patches and the Cesàro kernel. [Strip experiment §6](REPORT7.md#6-discovery-numerics-on-finite-strips) · [Review §5](REVIEW7.md#5-numerical-evidence-and-conjecture)

Let $G_d$ denote the Gram matrix of the site vectors $(u_i(o)u_i(x))_i$, with each site weighted by one quarter times the number of the four half-planes it belongs to. I used square-lattice shells and cumulative symmetric rank updates to evaluate $G_d$. For $i<j$ I deposited the signed weight $2(G_d)_{ij}$ linearly between neighboring grid nodes in $\log_{10}((E_j-E_i)/J)$, with spacing 0.005 dex. The archive retains each field's spectrum of signed weights for every measured $d$. It also keeps the diagonal plateau separately. I reconstructed $Q_d(T)$ by applying $\mathrm{sinc}((E_j-E_i)T)$ to the binned weights and then adding the plateau. All eigenpairs entered the calculation.

The $\ln(JT)$ grid runs from $-7$ to $23.02$ in steps of 0.02 and includes the exact late decades from $10^6$ to $10^{10}$. Crossings use the first upward bracket and interpolate in $\ln(JT)$. The grid extends below $JT=1$ because some of the first crossings occur there. I generated each field on a common $105\times105$ coordinate grid and cropped it for the requested side. Primary cells use distinct seeds. The patch comparisons reuse the central disorder exactly. The primary margins beyond the farthest stored plane are 4, 5, 7 and 14 sites in descending disorder order.

Errors in the tables are one standard error from 2,400 bootstrap resamples. I resampled blocks of four independent fields at $\sigma/J=6,4,3$ and individual fields at 2.309, where the sample count is smaller. Each draw uses the same block multiplicities at every $d$, for the three fractions, and for each member of a paired patch comparison. Sampling errors are conditional on the fields observed and the specified finite patch. In particular, a small error estimate can miss rare fields that would materially change a far-tail mean.

## Plateau and crossing times

The local plateau decay is $\ln[Q_{d-1}(\infty)/Q_d(\infty)]$, with a paired bootstrap error. The summary rate comes from an unweighted linear fit of $\ln Q_d(\infty)$ over the stated fit interval. The corresponding factor per step is $e^{-\mathrm{rate}}$. The precision range is the longest initial sequence of distances whose bootstrap relative plateau error is at most 10%. An asterisk marks a distance outside that range. The last stored distance also reflects the patch margin and the compute budget.

For comparison, $P_{10}$ is the population outside the centered square of sup-norm radius 10, computed directly for the open data. The reference averages over translated launches on a periodic $47\times47$ square and uses six independent fields per disorder. The sum $4Q_{11}(\infty)$ counts the four corner regions twice, so $P_{10}$ is the comparable observable. [Independent periodic check](owner_check2/plateau_check.py) · [Earlier periodic size series](REPORT2.md)

| $\sigma/J$ | Side | Fields | Stored $d$ | ≤10% SE | Fit $d$ | Log decay per step | Open return | 47 torus return | Open $P_{10}$ | 47 torus $P_{10}$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 33 | 1,024 | 1–12 | 1–10 | 4–10 | 0.538 ± 0.013 | 0.4189 ± 0.0077 | .4233 ± .0040 | 0.00229 ± 0.00025 | .00227 ± .00018 |
| 4 | 43 | 512 | 1–16 | 1–16 | 4–16 | 0.281 ± 0.005 | 0.2692 ± 0.0091 | .2521 ± .0031 | 0.03602 ± 0.00181 | .0389 ± .0022 |
| 3 | 53 | 240 | 1–19 | 1–19 | 4–19 | 0.174 ± 0.002 | 0.1519 ± 0.0114 | — | 0.15201 ± 0.00607 | — |
| 2.309 | 81 | 40 | 1–26 | 1–26 | 4–26 | 0.092 ± 0.002 | 0.0515 ± 0.0117 | .0778 ± .0022 | 0.41594 ± 0.02062 | .333 ± .010 |

On the fit intervals the mean step multipliers are 0.584, 0.755, 0.841 and 0.912 in descending disorder order. At 6, the plateau passes the 10% cutoff through $d=10$. The relative errors at $d=11,12$ are 11.1% and 13.1%. The other cells reach their stored distance caps with relative errors of 7.1%, 4.9% and 6.6%. At 6 and 4 the open-square $P_{10}$ differs from its side-47 reference by at most about one combined standard error. At 2.309, the open side-81 escape is $0.416(21)$, versus $0.333(10)$ on the periodic side-47 reference. The earlier periodic series reaches $0.393(5)$ by side 75. [Periodic size series](REPORT2.md)

### $\sigma/J=6$, side 33, 1,024 fields

| $d$ | $Q_d(\infty)$ | $\ln(Q_{d-1}/Q_d)$ | $\ln(JT_{1/4})$ | $\ln(JT_{1/2})$ | $\ln(JT_{3/4})$ |
|---|---|---|---|---|---|
| 1 | 0.2209 ± 0.0031 | — | -0.553 ± 0.008 | 0.197 ± 0.014 | 1.376 ± 0.040 |
| 2 | 0.09819 ± 0.002 | 0.811 ± 0.011 | 0.733 ± 0.016 | 1.706 ± 0.033 | 2.874 ± 0.050 |
| 3 | 0.04885 ± 0.0012 | 0.698 ± 0.013 | 1.603 ± 0.030 | 2.630 ± 0.041 | 3.818 ± 0.059 |
| 4 | 0.02487 ± 0.00081 | 0.675 ± 0.014 | 2.321 ± 0.039 | 3.362 ± 0.054 | 4.587 ± 0.083 |
| 5 | 0.01373 ± 0.00054 | 0.594 ± 0.017 | 2.872 ± 0.041 | 3.901 ± 0.067 | 5.200 ± 0.130 |
| 6 | 0.007804 ± 0.00038 | 0.565 ± 0.022 | 3.343 ± 0.050 | 4.365 ± 0.099 | 5.781 ± 0.197 |
| 7 | 0.004681 ± 0.00028 | 0.511 ± 0.022 | 3.691 ± 0.066 | 4.825 ± 0.127 | 6.367 ± 0.273 |
| 8 | 0.002746 ± 0.00018 | 0.533 ± 0.027 | 4.068 ± 0.086 | 5.215 ± 0.128 | 6.670 ± 0.264 |
| 9 | 0.001704 ± 0.00013 | 0.477 ± 0.023 | 4.428 ± 0.087 | 5.544 ± 0.163 | 7.247 ± 0.263 |
| 10 | 0.000932 ± 8.1e-05 | 0.604 ± 0.055 | 4.711 ± 0.102 | 6.065 ± 0.238 | 7.659 ± 0.204 |
| 11* | 0.000601 ± 6.7e-05 | 0.438 ± 0.037 | 5.110 ± 0.163 | 6.506 ± 0.321 | 7.950 ± 0.214 |
| 12* | 0.000343 ± 4.5e-05 | 0.561 ± 0.058 | 5.228 ± 0.201 | 6.623 ± 0.387 | 7.991 ± 0.223 |

### $\sigma/J=4$, side 43, 512 fields

| $d$ | $Q_d(\infty)$ | $\ln(Q_{d-1}/Q_d)$ | $\ln(JT_{1/4})$ | $\ln(JT_{1/2})$ | $\ln(JT_{3/4})$ |
|---|---|---|---|---|---|
| 1 | 0.3011 ± 0.0042 | — | -0.466 ± 0.008 | 0.288 ± 0.016 | 1.505 ± 0.036 |
| 2 | 0.1798 ± 0.0033 | 0.516 ± 0.008 | 0.787 ± 0.015 | 1.787 ± 0.028 | 3.144 ± 0.053 |
| 3 | 0.1166 ± 0.0026 | 0.434 ± 0.008 | 1.648 ± 0.022 | 2.724 ± 0.035 | 4.088 ± 0.056 |
| 4 | 0.07968 ± 0.0021 | 0.381 ± 0.007 | 2.301 ± 0.026 | 3.411 ± 0.040 | 4.773 ± 0.056 |
| 5 | 0.05585 ± 0.0016 | 0.355 ± 0.008 | 2.835 ± 0.028 | 3.953 ± 0.044 | 5.304 ± 0.059 |
| 6 | 0.04016 ± 0.0013 | 0.330 ± 0.007 | 3.300 ± 0.034 | 4.431 ± 0.049 | 5.743 ± 0.059 |
| 7 | 0.02991 ± 0.001 | 0.295 ± 0.007 | 3.688 ± 0.038 | 4.809 ± 0.047 | 6.057 ± 0.065 |
| 8 | 0.02239 ± 0.00087 | 0.290 ± 0.008 | 4.026 ± 0.039 | 5.139 ± 0.051 | 6.338 ± 0.077 |
| 9 | 0.01682 ± 0.0007 | 0.286 ± 0.009 | 4.333 ± 0.046 | 5.431 ± 0.058 | 6.609 ± 0.094 |
| 10 | 0.01281 ± 0.00059 | 0.272 ± 0.009 | 4.602 ± 0.052 | 5.703 ± 0.067 | 6.874 ± 0.104 |
| 11 | 0.009956 ± 0.0005 | 0.252 ± 0.009 | 4.823 ± 0.058 | 5.917 ± 0.074 | 7.084 ± 0.128 |
| 12 | 0.007601 ± 0.00041 | 0.270 ± 0.010 | 5.037 ± 0.061 | 6.106 ± 0.079 | 7.235 ± 0.148 |
| 13 | 0.005743 ± 0.00033 | 0.280 ± 0.016 | 5.254 ± 0.061 | 6.325 ± 0.088 | 7.464 ± 0.206 |
| 14 | 0.004432 ± 0.00028 | 0.259 ± 0.011 | 5.436 ± 0.065 | 6.500 ± 0.096 | 7.763 ± 0.252 |
| 15 | 0.003385 ± 0.00022 | 0.269 ± 0.014 | 5.584 ± 0.067 | 6.612 ± 0.099 | 7.957 ± 0.265 |
| 16 | 0.002542 ± 0.00018 | 0.287 ± 0.014 | 5.681 ± 0.075 | 6.701 ± 0.112 | 8.163 ± 0.259 |

### $\sigma/J=3$, side 53, 240 fields

| $d$ | $Q_d(\infty)$ | $\ln(Q_{d-1}/Q_d)$ | $\ln(JT_{1/4})$ | $\ln(JT_{1/2})$ | $\ln(JT_{3/4})$ |
|---|---|---|---|---|---|
| 1 | 0.3739 ± 0.0056 | — | -0.397 ± 0.009 | 0.367 ± 0.018 | 1.635 ± 0.039 |
| 2 | 0.2732 ± 0.0054 | 0.314 ± 0.007 | 0.821 ± 0.013 | 1.858 ± 0.029 | 3.323 ± 0.037 |
| 3 | 0.2091 ± 0.005 | 0.267 ± 0.006 | 1.671 ± 0.020 | 2.810 ± 0.027 | 4.293 ± 0.037 |
| 4 | 0.1664 ± 0.0045 | 0.229 ± 0.005 | 2.317 ± 0.020 | 3.472 ± 0.028 | 4.888 ± 0.036 |
| 5 | 0.135 ± 0.0041 | 0.209 ± 0.005 | 2.806 ± 0.021 | 3.988 ± 0.028 | 5.328 ± 0.037 |
| 6 | 0.1108 ± 0.0036 | 0.197 ± 0.004 | 3.218 ± 0.023 | 4.379 ± 0.028 | 5.656 ± 0.038 |
| 7 | 0.09176 ± 0.0032 | 0.189 ± 0.004 | 3.584 ± 0.025 | 4.688 ± 0.031 | 5.916 ± 0.043 |
| 8 | 0.07661 ± 0.0028 | 0.180 ± 0.003 | 3.883 ± 0.026 | 4.959 ± 0.032 | 6.157 ± 0.046 |
| 9 | 0.06434 ± 0.0025 | 0.175 ± 0.003 | 4.147 ± 0.025 | 5.200 ± 0.032 | 6.368 ± 0.044 |
| 10 | 0.05411 ± 0.0021 | 0.173 ± 0.003 | 4.377 ± 0.023 | 5.425 ± 0.030 | 6.549 ± 0.040 |
| 11 | 0.04574 ± 0.0019 | 0.168 ± 0.003 | 4.578 ± 0.023 | 5.610 ± 0.029 | 6.709 ± 0.042 |
| 12 | 0.03877 ± 0.0016 | 0.166 ± 0.004 | 4.760 ± 0.023 | 5.770 ± 0.030 | 6.855 ± 0.039 |
| 13 | 0.03285 ± 0.0014 | 0.166 ± 0.004 | 4.928 ± 0.022 | 5.913 ± 0.030 | 6.972 ± 0.040 |
| 14 | 0.02788 ± 0.0012 | 0.164 ± 0.003 | 5.080 ± 0.023 | 6.048 ± 0.031 | 7.092 ± 0.044 |
| 15 | 0.02362 ± 0.0011 | 0.166 ± 0.004 | 5.213 ± 0.023 | 6.161 ± 0.034 | 7.204 ± 0.049 |
| 16 | 0.01995 ± 0.00092 | 0.169 ± 0.005 | 5.335 ± 0.024 | 6.275 ± 0.035 | 7.319 ± 0.054 |
| 17 | 0.01676 ± 0.00079 | 0.174 ± 0.004 | 5.445 ± 0.025 | 6.382 ± 0.036 | 7.426 ± 0.054 |
| 18 | 0.014 ± 0.00067 | 0.180 ± 0.005 | 5.534 ± 0.027 | 6.467 ± 0.037 | 7.494 ± 0.056 |
| 19 | 0.01159 ± 0.00056 | 0.189 ± 0.004 | 5.623 ± 0.030 | 6.555 ± 0.040 | 7.560 ± 0.058 |

### $\sigma/J=2.309$, side 81, 40 fields

| $d$ | $Q_d(\infty)$ | $\ln(Q_{d-1}/Q_d)$ | $\ln(JT_{1/4})$ | $\ln(JT_{1/2})$ | $\ln(JT_{3/4})$ |
|---|---|---|---|---|---|
| 1 | 0.4424 ± 0.007 | — | -0.356 ± 0.011 | 0.365 ± 0.034 | 1.707 ± 0.086 |
| 2 | 0.375 ± 0.009 | 0.165 ± 0.009 | 0.824 ± 0.030 | 1.946 ± 0.057 | 3.529 ± 0.060 |
| 3 | 0.3259 ± 0.0099 | 0.140 ± 0.009 | 1.692 ± 0.038 | 2.908 ± 0.043 | 4.383 ± 0.066 |
| 4 | 0.2876 ± 0.011 | 0.125 ± 0.007 | 2.329 ± 0.034 | 3.522 ± 0.040 | 4.980 ± 0.057 |
| 5 | 0.256 ± 0.01 | 0.117 ± 0.006 | 2.813 ± 0.033 | 3.992 ± 0.038 | 5.426 ± 0.056 |
| 6 | 0.2298 ± 0.01 | 0.108 ± 0.004 | 3.181 ± 0.031 | 4.346 ± 0.039 | 5.742 ± 0.063 |
| 7 | 0.208 ± 0.0094 | 0.100 ± 0.003 | 3.515 ± 0.028 | 4.653 ± 0.042 | 6.015 ± 0.065 |
| 8 | 0.1879 ± 0.0089 | 0.102 ± 0.004 | 3.785 ± 0.027 | 4.914 ± 0.042 | 6.238 ± 0.056 |
| 9 | 0.1699 ± 0.0084 | 0.100 ± 0.004 | 4.021 ± 0.029 | 5.141 ± 0.040 | 6.415 ± 0.049 |
| 10 | 0.1544 ± 0.0079 | 0.096 ± 0.003 | 4.234 ± 0.032 | 5.333 ± 0.039 | 6.575 ± 0.047 |
| 11 | 0.1408 ± 0.0074 | 0.092 ± 0.003 | 4.427 ± 0.035 | 5.501 ± 0.039 | 6.724 ± 0.042 |
| 12 | 0.1282 ± 0.0069 | 0.093 ± 0.003 | 4.611 ± 0.036 | 5.657 ± 0.041 | 6.843 ± 0.039 |
| 13 | 0.1172 ± 0.0065 | 0.090 ± 0.003 | 4.771 ± 0.036 | 5.800 ± 0.042 | 6.949 ± 0.038 |
| 14 | 0.1076 ± 0.0061 | 0.086 ± 0.002 | 4.909 ± 0.036 | 5.925 ± 0.043 | 7.046 ± 0.038 |
| 15 | 0.09872 ± 0.0057 | 0.086 ± 0.002 | 5.044 ± 0.035 | 6.049 ± 0.041 | 7.142 ± 0.035 |
| 16 | 0.0905 ± 0.0053 | 0.087 ± 0.002 | 5.167 ± 0.033 | 6.156 ± 0.038 | 7.230 ± 0.034 |
| 17 | 0.08293 ± 0.0049 | 0.087 ± 0.002 | 5.272 ± 0.030 | 6.247 ± 0.037 | 7.310 ± 0.033 |
| 18 | 0.07595 ± 0.0046 | 0.088 ± 0.002 | 5.370 ± 0.029 | 6.337 ± 0.037 | 7.386 ± 0.032 |
| 19 | 0.06947 ± 0.0042 | 0.089 ± 0.002 | 5.460 ± 0.030 | 6.423 ± 0.035 | 7.458 ± 0.033 |
| 20 | 0.06357 ± 0.0039 | 0.089 ± 0.002 | 5.548 ± 0.030 | 6.501 ± 0.035 | 7.523 ± 0.033 |
| 21 | 0.05804 ± 0.0036 | 0.091 ± 0.002 | 5.626 ± 0.030 | 6.576 ± 0.036 | 7.588 ± 0.036 |
| 22 | 0.05301 ± 0.0033 | 0.091 ± 0.002 | 5.705 ± 0.029 | 6.650 ± 0.036 | 7.653 ± 0.039 |
| 23 | 0.0484 ± 0.0031 | 0.091 ± 0.002 | 5.774 ± 0.029 | 6.714 ± 0.037 | 7.714 ± 0.041 |
| 24 | 0.04413 ± 0.0029 | 0.092 ± 0.002 | 5.837 ± 0.031 | 6.770 ± 0.038 | 7.768 ± 0.042 |
| 25 | 0.04008 ± 0.0026 | 0.096 ± 0.002 | 5.900 ± 0.033 | 6.828 ± 0.038 | 7.826 ± 0.043 |
| 26 | 0.03639 ± 0.0024 | 0.097 ± 0.002 | 5.963 ± 0.035 | 6.879 ± 0.039 | 7.873 ± 0.044 |

## Distance fits

I fit $y_d=\ln(JT_{1/2}(d))$ starting at $d=4$, through the precision cutoff. The smallest distances are included as a sensitivity check, together with a fit starting at $d=7$ where enough distances are available. The fitting covariance comes from the joint bootstrap and retains 95% of the off-diagonal covariance, with the original variances on the diagonal. For the free power I searched $-2\le\chi\le3$ in increments of 0.005 and used the continuous log basis at $\chi=0$.

RSS is the sum of squared residuals in $\ln(JT)$, at the generalized least-squares coefficients. GLS RSS uses the regularized covariance. Each $p$ is a centered-bootstrap goodness-of-fit probability computed by refitting that model to a draw under its fitted null. The four flexible fixed-shape candidates use a within-cell Bonferroni threshold of $0.05/4=0.0125$ for exclusions. The fixed slope of 2 and the free power are supplementary. The tests refer to the measured patch and distances. Correlation between distances, finite-volume changes and the choice of lower fit cutoff matter for interpreting the result.

| $\sigma/J$ | Distance term | $a$ | $b$ | $\hat\chi$ | RSS | GLS RSS | $p$ |
|---|---|---|---|---|---|---|---|
| 6 | $d^{1/3}$ | -3.769 | 4.491 | — | 0.02684 | 1.896 | 0.763 |
| 6 | $\sqrt d$ | -1.152 | 2.256 | — | 0.01251 | 1.732 | 0.800 |
| 6 | $d$ | 1.481 | 0.470 | — | 0.05392 | 6.062 | 0.161 |
| 6 | $\ln d$ | -0.250 | 2.605 | — | 0.1129 | 4.384 | 0.329 |
| 6 | $2\ln d$ (fixed slope) | 0.617 | 2.000 | — | 1.32 | 19.25 | 0.0033 |
| 6 | Free power | -1.735 | 2.730 | 0.450 | 0.01502 | 1.7 | 0.661 |
| 4 | $d^{1/3}$ | -2.710 | 3.860 | — | 0.2287 | 36.85 | ~0.00042 |
| 4 | $\sqrt d$ | -0.244 | 1.838 | — | 0.413 | 65.24 | ~0.00042 |
| 4 | $d$ | 2.244 | 0.314 | — | 1.149 | 207.2 | ~0.00042 |
| 4 | $\ln d$ | 0.006 | 2.448 | — | 0.02478 | 9.31 | 0.111 |
| 4 | $2\ln d$ (fixed slope) | 0.745 | 2.000 | — | 1.411 | 60.31 | ~0.00042 |
| 4 | Free power | 31.778 | -32.152 | -0.090 | 0.02276 | 8.125 | 0.100 |
| 3 | $d^{1/3}$ | -0.934 | 2.883 | — | 0.2149 | 206 | ~0.00042 |
| 3 | $\sqrt d$ | 1.077 | 1.311 | — | 0.3584 | 334.4 | ~0.00042 |
| 3 | $d$ | 3.090 | 0.197 | — | 1.034 | 866 | ~0.00042 |
| 3 | $\ln d$ | 0.759 | 2.005 | — | 0.03796 | 42.26 | ~0.00042 |
| 3 | $2\ln d$ (fixed slope) | 0.767 | 2.000 | — | 0.03634 | 42.3 | ~0.00042 |
| 3 | Free power | 13.223 | -13.691 | -0.245 | 0.004526 | 6.146 | 0.274 |
| 2.309 | $d^{1/3}$ | -0.163 | 2.412 | — | 0.9175 | 163.9 | ~0.00042 |
| 2.309 | $\sqrt d$ | 1.639 | 1.048 | — | 1.56 | 272.5 | ~0.00042 |
| 2.309 | $d$ | 3.462 | 0.132 | — | 4.33 | 717.4 | ~0.00042 |
| 2.309 | $\ln d$ | 1.065 | 1.802 | — | 0.1404 | 28.86 | ~0.00042 |
| 2.309 | $2\ln d$ (fixed slope) | 0.583 | 2.000 | — | 0.4107 | 75.57 | ~0.00042 |
| 2.309 | Free power | 13.836 | -13.792 | -0.210 | 0.004973 | 5.131 | 0.500 |

- **6, $d=4$–10.** All four flexible fixed forms survive, with $p=0.161$–0.800. The free-power estimate is $\hat\chi=0.450$ with a 95% bootstrap interval of $[-0.075,0.960]$. The fixed diffusive slope gives $p=0.0033$. Including $d=1$–3 changes the fixed-form tests, and restricting to $d=7$–10 again leaves all four flexible forms compatible.
- **4, $d=4$–16.** The log law has $b=2.448\pm0.062$ and $p=0.111$. The cube root, square root and linear laws each reach the bootstrap probability floor of $1/2401$. At $d=7$–16 the log law still survives ($p=0.052$) and the other three still fail at 0.0125. Starting at $d=1$ excludes the log law too ($p=0.00125$). The free-power estimate is $-0.090$ with interval $[-0.240,0.065]$. These comparisons select a finite-distance shape from the four fixed candidates on the primary window.
- **3, $d=4$–19.** All fixed laws reach the bootstrap floor. The fitted log slope is $2.005\pm0.025$, but the residuals fail the goodness-of-fit test. The negative free exponent, $-0.245$ with interval $[-0.325,-0.170]$, captures stronger downward curvature on this window. Its $p$ is 0.274. The fixed-law exclusions persist starting at $d=7$.
- **2.309, $d=4$–26.** All fixed laws reach the bootstrap floor, including the log law with $b=1.802\pm0.028$. Starting at $d=7$ still excludes them. The free estimate is $-0.210$ with interval $[-0.290,-0.135]$. Its $p$ is 0.500 with the 5% covariance shrinkage, 0.578 with 10% and 0.0025 without shrinkage. That sensitivity and the measured patch-size dependence limit interpretation of the free fit.

The four-way fixed-shape classifications on the primary windows are unchanged when using either 0% or 10% shrinkage. The intervals for $\chi$ are percentile intervals conditional on the specified patch, distances and covariance estimate. A negative fitted $\chi$ here describes curvature over the finite window.

## Curve shape and gap statistics

The collapse figure uses $x=(\ln(JT)-a)/\sqrt d$ and the fitted half-time intercept $a$. The bridge overlay is $F(z_{1/2} x/b)$, with the fitted half-time slope $b$. I tested collapse through the two log-time quartile widths $w_-=y_{1/2}-y_{1/4}$ and $w_+=y_{3/4}-y_{1/2}$. For a collapsed family, $w_\pm/d^\chi$ are independent of $d$ and the corresponding half-time location law holds. Each width is tested across distances using the bootstrap covariance. This gives a necessary shape check over the central half of the population rise.

The supplied bridge CDF is

$$
F(z)=\sum_{j\in\mathbb{Z}}(1-4j^2z^2)e^{-2j^2z^2}.
$$

Its three quartile locations are 1.054930, 1.223488 and 1.420467. They give a width ratio $r_F=1.168611$ under any common affine log-time rescaling. I tested the contrast $w_+-r_Fw_-$ and tested each width against the median-fitted bridge overlay. The strict joint-limit normalization uses zero intercept and $b=1.412762\ln(\sigma/J)$. It is included as a quantitative comparison at the simulated disorders.

The paired entries below are the $p$-values for the lower and upper quartile widths. At the 0.01 threshold, at least one width fails the square-root collapse test in every cell. Each median-fitted bridge width is rejected at the bootstrap floor in all four cells. The width ratio by itself has less discriminatory power. The 4 cell has approximately constant log-time widths ($p=0.852$ and 0.069), consistent with translating the central portion of the rise along the log-time axis.

| $\sigma/J$ | Constant widths | $d^{1/3}$ | $d^{1/2}$ | $d$ | Bridge width ratio | Median-fitted bridge | Strict bridge median |
|---|---|---|---|---|---|---|---|
| 6 | 0.091 / 0.020 | 0.032 / 0.384 | 0.0029 / 0.081 | ~0.00042 / ~0.00042 | 0.032 | ~0.00042 / ~0.00042 | ~0.00042 |
| 4 | 0.852 / 0.069 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | 0.303 | ~0.00042 / ~0.00042 | ~0.00042 |
| 3 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 |
| 2.309 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | ~0.00042 / ~0.00042 | 0.056 | ~0.00042 / ~0.00042 | ~0.00042 |

![Square-root rescaling of the four normalized population curves, with the bridge CDF plotted using the fitted half-time scale.](exp1/results/collapse.png)

Shading is a pointwise one-standard-error band. In each cell figure below, the left panel is the time response, the center panel shows the plateau, and the right panel shows the plateau-weighted dominant gap CDF. Dashed distance curves and open plateau markers denote the two strong-disorder distances outside the 10% sampling cutoff.

![Time response, plateau and dominant gap CDF at sigma over J equal to 6.](exp1/results/s6.png)

![Time response, plateau and dominant gap CDF at sigma over J equal to 4.](exp1/results/s4.png)

![Time response, plateau and dominant gap CDF at sigma over J equal to 3.](exp1/results/s3.png)

![Time response, plateau and dominant gap CDF at sigma over J equal to 2.309.](exp1/results/s2309.png)

For the dominant gap in a field, I used the exact gap of the off-diagonal pair that maximizes $|2(G_d)_{ij}|$, before gap binning. I weighted each field's selected gap by its own $Q_d(\infty)$. The cell figures show weighted empirical CDFs for selected distances, and the CSVs give quantiles for all measured distances. The largest-field share is $\max_s Q_{d,s}/\sum_s Q_{d,s}$. The effective sample size is $(\sum_s Q_{d,s})^2/\sum_s Q_{d,s}^2$. Both use the field as the independent unit. The reported mean dominant $|w|/Q$ uses plateau weights and the same factor-of-two weight as the spectrum.

| $\sigma/J$ | $d$ | Plateau SE | Largest share | ESS | Gap log$_{10}$ (10%, 50%, 90%) | Dominant pair negative | Mean dominant $|w|/Q$ |
|---|---|---|---|---|---|---|---|
| 6 | 1 | 1.4% | 0.2% | 847.0 | -1.27, -0.11, 0.40 | 100% | 0.27 |
| 6 | 5 | 3.9% | 1.5% | 377.8 | -2.93, -1.68, -0.98 | 100% | 0.46 |
| 6 | 10 | 8.7% | 3.8% | 109.3 | -3.58, -2.55, -1.69 | 100% | 0.67 |
| 6 | 12 | 13.1% | 5.4% | 55.3 | -3.72, -2.83, -1.80 | 100% | 0.75 |
| 4 | 1 | 1.4% | 0.3% | 457.6 | -1.62, -0.24, 0.38 | 100% | 0.14 |
| 4 | 5 | 2.9% | 0.7% | 337.2 | -2.90, -1.83, -1.06 | 100% | 0.23 |
| 4 | 10 | 4.6% | 1.6% | 226.3 | -3.56, -2.47, -1.66 | 100% | 0.35 |
| 4 | 16 | 7.1% | 2.8% | 134.1 | -3.89, -2.78, -2.15 | 100% | 0.51 |
| 3 | 1 | 1.5% | 0.5% | 226.4 | -1.95, -0.29, 0.31 | 100% | 0.08 |
| 3 | 5 | 3.0% | 0.7% | 198.7 | -2.93, -2.03, -1.31 | 100% | 0.11 |
| 3 | 10 | 3.9% | 0.9% | 182.5 | -3.41, -2.48, -1.82 | 100% | 0.15 |
| 3 | 19 | 4.9% | 1.5% | 160.5 | -3.73, -2.87, -2.30 | 100% | 0.24 |
| 2.309 | 1 | 1.6% | 2.7% | 39.6 | -2.46, -0.59, 0.25 | 100% | 0.03 |
| 2.309 | 5 | 4.1% | 3.2% | 37.5 | -3.20, -2.12, -1.20 | 100% | 0.05 |
| 2.309 | 10 | 5.1% | 3.6% | 36.2 | -3.46, -2.62, -1.82 | 100% | 0.05 |
| 2.309 | 26 | 6.6% | 4.4% | 34.0 | -4.21, -3.27, -2.24 | 100% | 0.08 |

For example, at 6 the median dominant gap shifts from $10^{-1.47}J$ at $d=4$ to $10^{-2.55}J$ at $d=10$. At the respective last precise distances, the mean magnitude of the dominant pair divided by the ensemble plateau is 0.67, 0.51, 0.24 and 0.075 in descending disorder order. The broad range of pair weights at the benchmark makes the full signed sum particularly important.

## Patch-size and numerical checks

At 6, the side-45 repeat has margin 10 for 192 matched fields. For $d=1$–5 the absolute paired plateau shifts plus one paired standard error are smaller than the primary cell's one-standard-error bars. At $d=8,9$ the point shifts are smaller than the primary errors, with paired uncertainty comparable to or larger than those errors. At $d=10$ the shift is $-1.11(1.78)\times10^{-4}$, against the primary SE of $8.1\times10^{-5}$. The strong-disorder size check leaves the outermost fitted distances unresolved for volume effects, even though their sample precision meets the cutoff.

At 2.309, the 40 matched side-65 and side-81 fields show that the plateau rises by $24.0\%$ at $d=20$ and $61.3\%$ at $d=26$, with paired errors of 2.3 and 5.0 percentage points when scaled by the side-65 means. The corresponding median log-time shifts are $+0.273\pm0.029$ and $+0.349\pm0.057$. On $d=4$–20, using unweighted fits on just these matched fields, the log slope rises from 1.693 to 1.839, a paired change of $0.146\pm0.014$. The fitted time law itself is sensitive to the artificial boundary.

The side-91 repeat isolates plateau effects on the first 12 matched benchmark fields, with margin 19 at $d=26$. Relative to their side-81 means, $Q_{20}(\infty)$ rises by $8.9\%$ with a paired error of 2.5 percentage points, and $Q_{26}(\infty)$ rises by $16.2\%$ with an error of 4.3 points. The absolute shifts, $0.00559\pm0.00155$ and $0.00581\pm0.00156$, exceed the primary sampling errors at both distances. The benchmark plateau still changes materially beyond side 81. The side-91 comparison used the diagonal ensemble alone. [Strong-disorder pairs](exp1/results/paired_s6_s6_L45.csv) · [Benchmark 65/81 pairs](exp1/results/paired_s2309_L65_s2309.csv) · [Benchmark 81/91 pairs](exp1/results/paired_s2309_s2309_L91.csv)

### Sides 33 and 45, 192 paired fields

| Observable/$d$ | Small patch | Large patch | Large minus small | $\Delta\ln(JT_{1/2})$ |
|---|---|---|---|---|
| return | 0.40777 | 0.40826 | 0.000484 ± 0.00047 | — |
| escape10 | 0.0019664 | 0.001448 | -0.000518 ± 0.00068 | — |
| 1 | 0.22373 | 0.22349 | -0.000235 ± 0.00026 | -0.002 ± 0.002 |
| 5 | 0.013049 | 0.01282 | -0.00023 ± 0.00031 | -0.035 ± 0.051 |
| 10 | 0.0007558 | 0.00064528 | -0.000111 ± 0.00018 | -0.567 ± 0.541 |
| 11 | 0.00050599 | 0.00039779 | -0.000108 ± 0.00017 | -0.741 ± 0.576 |
| 12 | 0.00024331 | 0.00022914 | -1.42e-05 ± 6.6e-05 | -0.703 ± 0.610 |

### Sides 65 and 81, 40 paired fields

| Observable/$d$ | Small patch | Large patch | Large minus small | $\Delta\ln(JT_{1/2})$ |
|---|---|---|---|---|
| return | 0.052041 | 0.051454 | -0.000586 ± 0.00027 | — |
| escape10 | 0.39696 | 0.41594 | 0.01898 ± 0.0028 | — |
| 1 | 0.44124 | 0.44237 | 0.001136 ± 0.00028 | 0.004 ± 0.001 |
| 5 | 0.24987 | 0.25597 | 0.006099 ± 0.0011 | 0.056 ± 0.010 |
| 10 | 0.14504 | 0.15439 | 0.009348 ± 0.0013 | 0.128 ± 0.018 |
| 11 | 0.13101 | 0.14075 | 0.009742 ± 0.0013 | 0.138 ± 0.018 |
| 12 | 0.11811 | 0.12825 | 0.01013 ± 0.0013 | 0.153 ± 0.019 |
| 16 | 0.079099 | 0.0905 | 0.0114 ± 0.0013 | 0.215 ± 0.022 |
| 20 | 0.05127 | 0.063571 | 0.0123 ± 0.0012 | 0.273 ± 0.029 |
| 26 | 0.022568 | 0.036392 | 0.01382 ± 0.0011 | 0.349 ± 0.057 |

### Sides 81 and 91, 12 paired fields

| Observable/$d$ | Small patch | Large patch | Large minus small | $\Delta\ln(JT_{1/2})$ |
|---|---|---|---|---|
| return | 0.065681 | 0.065399 | -0.000282 ± 0.00025 | — |
| escape10 | 0.41508 | 0.42486 | 0.009773 ± 0.0035 | — |
| 1 | 0.43455 | 0.43499 | 0.000442 ± 0.00031 | — |
| 5 | 0.25312 | 0.25563 | 0.002505 ± 0.0013 | — |
| 10 | 0.15373 | 0.15746 | 0.003732 ± 0.0016 | — |
| 11 | 0.13996 | 0.14398 | 0.004014 ± 0.0017 | — |
| 12 | 0.12762 | 0.1319 | 0.004272 ± 0.0017 | — |
| 16 | 0.089464 | 0.094646 | 0.005182 ± 0.0016 | — |
| 20 | 0.062521 | 0.06811 | 0.005589 ± 0.0016 | — |
| 26 | 0.03575 | 0.041557 | 0.005807 ± 0.0016 | — |

### Numerical resolution and saturation

The unbinned audit uses four independent $15\times15$ fields, six distances and ten times. The maximum difference between the binned and unbinned mean fractions in that audit is $4.97\times10^{-4}$. In the primary cells, doubling the gap-bin spacing moves any reported log crossing by at most $3.91\times10^{-4}$. Doubling the log-time step moves a crossing by at most $1.36\times10^{-3}$. All mean curves have one upward crossing of each target on the grid, and all bootstrap draws have an observed first crossing. The independent Gram diagonal and site-diagonal calculation agree to within $1.1\times10^{-14}$ in relative error. The largest relative $T=0$ sum-rule residual is $6.43\times10^{-13}$. A separate side-65 diagonal comparison of the dense and band LAPACK drivers agrees to $1.49\times10^{-13}$ in absolute population. The production calculations use dense LAPACK DSYEVD. [Unbinned audit](exp1/raw/audit_00000.bin) · [Dense driver timing](exp1/raw/eigensolver_dense_probe.log) · [Band driver timing](exp1/raw/eigensolver_band_probe.log)

For $T\ge 10^8/J$, I bounded each field's exact finite-spectrum remainder by summing $2|(G_d)_{ij}|\min(1,1/(10^8|E_j-E_i|/J))$ over all $i<j$. Averaging that bound and dividing by the ensemble plateau gives a maximum of $4.39\times10^{-5}$ over all primary distances. The largest observed $|f_d(T)-1|$ on the primary curves is $7.03\times10^{-6}$ at $JT=10^8$ and $1.35\times10^{-7}$ at $JT=10^{10}$. The exact-weight bound covers the late oscillations between sampled times as well.

## What the experiment shows

The sampled two-dimensional squares separate several finite-distance forms that the earlier strips could not separate. The amount of curvature varies across disorders, and matching the median law does not ensure the bridge curve's shape. The measured weak-disorder tail depends on the boundary and patch margin. The data establish finite-square crossing behavior and plateaux on the measured ranges. Extrapolating to fixed-disorder asymptotics would require extending both the distance range and the paired size checks.

## Reproduction and data

- [Sampler](exp1/spectrum.cpp), [build script](exp1/build.sh), [block runner](exp1/run.py), [analysis](exp1/analyze.py) and [table renderer](exp1/tables.py).
- Per-distance data and diagnostics for [6](exp1/results/s6.csv), [4](exp1/results/s4.csv), [3](exp1/results/s3.csv) and [2.309](exp1/results/s2309.csv), with [fit and test details](exp1/results/summary.json).
- Time grids, fractions, and resampled crossing times and plateaux for [6](exp1/results/s6_curves.npz), [4](exp1/results/s4_curves.npz), [3](exp1/results/s3_curves.npz) and [2.309](exp1/results/s2309_curves.npz).
- Per-field spectra, paired comparison archives and timing logs reside under [exp1/raw](exp1/raw). The little-endian binary format starts with nine int32 values (magic, side, $d_\mathrm{max}$, seed, first sample, count, mode, bins per decade and number of nodes), followed by $\sigma/J$ and the first log-gap grid node as float64. Each field begins with return, square escape, total diagonal mass and the half-plane diagonals in ascending $d$. In the full mode, each per-distance record in descending $d$ has five float64 values (Gram plateau, dominant log gap, signed dominant weight, late-time envelope and sum-rule residual), two int32 node indices giving the stored half-open interval, and its signed bin weights as float64. Audit-mode records append ten exact unbinned time values. The analysis loader implements this format.

Build with a system LAPACK and BLAS, or pass the absolute path to the SciPy wheel's libscipy_openblas to the build script. The run used that OpenBLAS library and GCC. The analysis uses NumPy, SciPy and Matplotlib. The runner sets the BLAS and OpenMP thread counts to one per worker and skips completed blocks. The two sampling rounds and final analysis took about 54 minutes of wall time, with up to six niced eigensolver workers. [Primary sampling log](exp1/raw/round1.log) · [Additional paired sampling log](exp1/raw/round2.log) · [Final analysis log](exp1/raw/analysis_final.log)

Run from the repository root with Python 3 and the analysis dependencies installed. The first command accepts an optional path to the faster SciPy OpenBLAS library.

~~~bash
bash theory/large_t/exp1/build.sh
python3 theory/large_t/exp1/run.py audit:4 s2309:40 s2309_L65:40 s6:1024 s4:512 s3:240 s6_L45:96
python3 theory/large_t/exp1/run.py s2309_L91:12 s6_L45:192
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 10 python3 theory/large_t/exp1/analyze.py
python3 theory/large_t/exp1/tables.py
~~~
