# Rename table for prefix mc (REPORT57 sections 6 to 11, referee REVIEW57)

All nodes of this prefix concern `H_\phi=-JA_\phi+\sigma\operatorname{diag}(v)` on `\mathbb Z^2` with the link phases `a_{ji}` of the Landau gauge, `v_x` independent standard Gaussians,
`h=J/\sigma`, `\ell=\log(1/h)`. Letters not listed are the report's and local to the node that uses them.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P_\lambda` (7A) | `\Sp_{\{\lambda\}}` | eigenprojection of `H` for the eigenvalue `\lambda` | `P` is the escape probability; `\Sp` is the dictionary's spectral projection |
| `P_k(v)` | `\Sp_k(v)` | eigenprojection of the sample `v` onto the `k`th atom (Choi entries of 7A) | same |
| `P_{\rm pp}` | `\Sp_{\rm pp}` | spectral projection on the pure point part | same |
| `A(E)` (7C) | `\mathcal A` | the function of the energy in the quadrature principal value of (1) of `mc-chiral` | `A` is the adjacency operator |
| `\mathbf 1` | `\mathbb{1}` | identity | bold sans is not defined in the paper class (font warning counted as undefined) |
| `\mathbf q_E`, `\mathbf x` | `\symbf{q}_E`, `\symbf{x}` | vectors | same |
| `**bold**` | `\emph{}` | emphasis | same |
| `\lambda=\sigma/J`, `P_\lambda`, `t=\Im z`, `T`, `R`, `F_{xy}` in section 9 | `\lambda=\sigma/J` local, `P_\lambda` the Fermi projection, `t` imaginary part of `z`, `T` an integration limit, `\mathsf R`, `\mathsf F_{xy}` | local letters of `mc-third` | `R` is a reserved radius in the dictionary; `\lambda` here is local to `mc-third` and is not the eigenvalue of `mc-channel` |
| `F(q,t)` | `F(q,t)` | local to `mc-fibres` | not used elsewhere |
| `\mathfrak M_2` (budget of `fc-budget`) | `\mathfrak M_2` | RMS moment budget, cited in `mc-times` | as in `fc-budget` |
| `d\in\{1,\dots,4\}` | `d` | local index of the diagonal distance in `mc-modes` (iv) | not the excursion volume `V_d` |
| `I`, `Q`, `P` (8C) | `I`, `Q`, `P` | the clock isometry, `Q=\lambda(\lambda+i\mathcal L)^{-1}` and the kernel of `mc-modes` (iii) | local to `mc-modes`; `P` is not the escape probability there |
| `D(h)`, `K_*`, `B_*`, `\beta_*`, `U_h`, `\nu` | same | constants of `d-four-site`, `d-plateau`, `mf-confinement` | kept; each node says where it is defined |

## Displays

| report | node |
|---|---|
| (7.1) | `mc-channel` (1) |
| (7.2) | `mc-diamond` (2); the constants of the statement are (1) |
| (7.3) | `mc-chiral` (1) |
| (8.1) | `mc-fibres` (1) |
| (8.2) | `mc-modes` (1) |
| (9.1) | `mc-third` (1) |
| (9.2) to (9.4) | `mc-third` (2) to (4); text references (9.x) read (x) |
| section 7A | `mc-channel` |
| section 7B, 7C step 1 | `mc-diamond` (the corollary of R1 is part (e)) |
| section 7C | `mc-chiral` |
| section 9 and supplement (without the energy-cover paragraph) | `mc-third`; the paragraph is in `mc-open` |
| section 8A steps 3 and 4 | `mc-times`; steps 1 and 2 in `mc-fibres` |
| section 8B | `mc-fibres` |
| section 8C, four parts of A14 | `mc-modes`; the rest in `mc-fibres` |
| section 2 transfers not in A3, sections 6A, 6B | `mc-transfers` |
| sections 10, 11 and the literature notes | `mc-open` |
