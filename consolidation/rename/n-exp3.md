# Notation of n-exp3 (source EXP3.md)

EXP3.md follows the dictionary except for the points below (its own notation table). No symbol is renamed in the node file.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $\lambda$ | $\lambda$ | Abel clock rate in $A_{10}(\lambda)=\lambda\int_0^\infty e^{-\lambda t}P_{10}(t)dt$; the report's physical resolvent height is $\eta=\lambda/2$ | kept; the report's convention (resolvent tests labelled by $\eta/J$, the Abel contraction by $\lambda/J$) is kept and stated once in the node |
| $W$ | $W$ | number of hopping links cut, $2L+1$ for the straight seam of $B_L$; $L$ the radius | kept; not the half-width of the Hermite or any other quantity of the dictionary |
| $n$ | $n$ | fields per half in a complete product grid | local |
| $s_k, p_k, S$ | same | Schmidt singular values, probabilities, entropy in bits | local |
| $r_\epsilon, r_\epsilon^{\rm rel}$ | same | smallest absolute / relative ranks | local; $a/b$ in a table is $r_{.01}/r_{.001}$ |
| $m$ | not used | number of independent environments, site basis | the node uses words ("backgrounds", "environments") |
| $d_{\rm site}$ | $d_{\rm site}$ | retained local basis vectors | local |
| $D$ | $D$ | bond dimension of a PEPS (also used in the report for the rectangle depth, as "Depth", and for $[-D,0]$) | the report's double use is kept; the node writes "Depth" in tables and $D$ for the PEPS and the rectangle bound where the report does |
| $\chi$ | $\chi$ | MPS bond dimension of the tagged surface response | kept |
| $G(z)=(H-z)^{-1}$ | same | resolvent | as the dictionary |

The letter $J$ in $J_k$ (Bessel function) and $J_0$ in derivation $\langle1\rangle3$ is the Bessel function, not the hopping; the node writes $J_k(at)$ as the report does and the hopping is $J$ (set to $1$ in all calculations).

## Displays

| report display or section | node id | node display number |
|---|---|---|
| Summary, items 1 to 5 | n-exp3 | statement (b), items (1)--(5) |
| Derivations ⟨1⟩1 (displays of $G_{xo}$ and $u_L$) | n-exp3 | remark "Not refereed.", (1) |
| Derivations ⟨1⟩3 (Chebyshev--Bessel expansion) | n-exp3 | remark "Not refereed.", (2) |
| Derivations ⟨1⟩5 ($\rho_1$) | n-exp3 | remark "Not refereed.", (3) |
| Derivations ⟨1⟩7 ($\psi(v)=A+B/(v-\zeta)$) | n-exp3 | remark "Not refereed.", (4) |
| Derivations ⟨1⟩8 (Abel average by Parseval) | n-exp3 | remark "Not refereed.", (5) |
| Sampled results: straight seams and convergence with sample count (three tables) | n-exp3 | statement (c) |
| Exterior, energy, and time (exterior, contrast, landing, energy, time tables) | n-exp3 | statement (d) |
| Along the seam and beyond a fixed seam (locality table; geometry table) | n-exp3 | statement (e) |
| Bond dimensions from the measured cuts | n-exp3 | statement (f) |
| One-site basis dimensions (time, fixed energy, nested checks, $B_{20}$ scalar check) | n-exp3 | statement (g) |
| Deterministic two-half contraction versus sampled Abel average (two tables) | n-exp3 | statement (h) |
| Checks and reproducibility | n-exp3 | remarks "Check." and "Reproducibility" |
| What failed and what is there instead; What to do next | n-exp3 | remarks "What failed and what is there instead", "The author's subjective odds" |

## Readings of the transcriber

See the remark "Reading." of the node: (1) patch sides read from $W=2L+1$; (2) $E=0$, landings and patch of the locality table and of the $B_{20}$ scalar check read from `local.py` and the report's "At $W=41$"; (3) sample sizes of the site-basis main tables read as the larger ones of the nested table (16 environments in time, 128 at fixed energy); (4) rank-pair labelling; (5) column labels supplied; (6) slope ordering; (7) $\lambda$ and $\eta$; (8) relative error versus discarded trace; (9) the summary's "511--512" read against the table (the table gives $511,512,512,512,512$; corrected by the audit); (10) the conditions of the tagged-probe table (E = 0, depth 20, n = 256 at c = 0 and 128 elsewhere) and the capacity-root formula, read from `boundary.py` and `schmidt.csv`.
