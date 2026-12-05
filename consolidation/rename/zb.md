# Rename table for prefix zb (REPORT42)

Convention of the report: $w=\sigma/J$, $h=J/\sigma$, $M=1/\sqrt{2\pi}$, $B_R=\{\lvert x\rvert_\infty\le R\}$, $d=R+1$, $P_R(t)=\E\lVert\one_{B_R^c}e^{-itH}\delta_o\rVert^2$; energies and resolvents in $\sigma$-units, the time $t$ of $P_R(t)$ in physical units (report section 2); the `\units` line of each node says so. $c_s=\E\lvert v\rvert^{-s}$ is the dictionary's own symbol (dictionary, Fractional moments) and is kept with its subscript, because $C_s=2^{1-s/2}c_s$ and the exponent $s$ varies inside the statements; the nodes of prefix z, which fix $s$, write $c$. Symbols not listed are kept as in the report. Each replacement is used in every zb node that has the symbol.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $\mathfrak d_s(b)=\E\lvert v-b\rvert^{-s}/c_s$ | $\mathfrak d_s(b)$ | normalised shifted fractional moment | kept; the nodes `h-criterion`, `z-threshold` write $\mathfrak d$ with $s$ fixed |
| $b_s(S,E)$ (buffered score, (1) of 3.2) | $\mathfrak b_s(S,E)$ | buffered two-cut score | $b$ is the shift in $\mathfrak d_s(b)$ and in the operator of 3.3, and $\mathsf b$ is the chain base of the dictionary; the fraktur letter is used only for the score |
| $\mathcal T_s$ (centred pivot operator, 3.3 step 3) | $\mathcal K_s$ | $(\mathcal K_sg)(b)=h^s\int\rho(b+u)\lvert u\rvert^{-s}g(h^2/u)\,\dd u$ | $\mathcal T$ is the macro `\treepoly` (spanning-tree polynomial); as in `z-obstruction`, where the same operator (with $s$ fixed) is $\mathcal K$ |
| $A_\eta$, $A_0$, $A_{\rm retained}$ (compression matrices) | $\mathsf N_\eta$, $\mathsf N_0$, $\mathsf N_{\rm ret}$ | matrix of the compression of $\mathcal K_s$ to $0\le i,j\le N$ | $A$ reserved (adjacency); as in `z-obstruction` |
| $\varphi_i(b)=b^{2i}e^{-b^2/2}/\sqrt{(2i)!}$ | $\varphi_i$ | nonnegative basis | kept (as in `z-obstruction`) |
| $K_\gamma(z)$ | $K_\gamma(z)=\int_0^\infty e^{-z\cosh v}\cosh(\gamma v)\,\dd v$ | Bessel-type integral | kept (as in `z-obstruction`); $K$ is not a cutoff here |
| $D_{\rm c}$, $B_{\rm c}$, $\lambda_{\rm c}$ | $D_{\rm c}$, $B_{\rm c}$, $\lambda_{\rm c}$ | central diagonal, off-diagonal norm, per-step multiplier | kept; the subscript c is not a reserved letter ($\lambda(\tau)$ of the dictionary has an argument) |
| $\xi_x$ (Schur shift of $x$) | $\zeta_x$ | shift of the root of the pivot | $\xi$ reserved (scaling variable) |
| $\xi_s$ (fitted decay length, section 4) | $\mathsf L_s$ | decay length of the fit | $\xi$ reserved |
| $w_x=(G^{(o)}h\one_{\{\cdot\sim o\}})_x$ (root cavity vector) | $\mathbf g_x$ | cavity response vector | $w=\sigma/J$; the z nodes write $\mathbf q$, but $q$ is the score bound here |
| $\mathfrak D_0$, written $D_0=2MmU^{2-s}/[(m+1)c_s(1-\Lambda)]$ | $\mathfrak D=2MmU^{2-s}/[(m+1)c_s(1-\Lambda)]$ | first-moment constant | the same object as $\mathfrak D$ of `z-threshold` step 5 ($\mathfrak D=2\mathfrak pU/[(m+1)(1-\Lambda)]$, $\mathfrak p=MmU^{1-s}/c_s$); $D$ is a set in 3.2 |
| $e^{-b^2/2-D_0\lvert b\rvert}$ | $\mathsf e_b=\ee^{-b^2/2-\mathfrak D\lvert b\rvert}$ | lowered Gaussian weight | as `z-threshold` |
| $\mathcal L$ (total loss) | $\mathcal L$ | loss | as `z-threshold`, `h-certificate` |
| $a,b,c$ (Schur shifts of $x,j,l$ in the three-site matrix, 3.4) | $a_x,a_j,a_l$ | shifts of the three sites | $b$ is the shift variable of $\mathfrak d_s$ and $\mathfrak b_s$ is the score; $c_s$ is the moment constant |
| $K,L_0,N_0$ (links $xj$, $xl$, $jl$ in 3.4) | $\beta_{xj},\beta_{xl},\beta_{jl}$ | link parameters of the three-site matrix | $K_\gamma$ is the Bessel integral and $\mathsf N_\eta$ the compression matrix; $L$ is a cutoff in 3.3, 3.5 |
| $(r_x,r_j,r_l)$ | $(r_x,r_j,r_l)$ | source vector | kept |
| $R_1,R_2$ (allocation ratios, 3.4) | $\mathsf R_1,\mathsf R_2$ | ratios $n_x/(hg_j)$, $n_j/(hg_l)$ | $R$ reserved |
| $\mathscr D$ (sea, 3.4) | $\mathscr D$ | set of the other sites | kept; $D$, $D'$ are the sets of 3.2 |
| $u,p,g_l,n_j,g_j,n_x$ (3.4) | same | conditioned variables | kept (local to `zb-grouped`) |
| $r_h=h/h_0$ | $r_h$ | ratio of hoppings | kept; $r_\pm$ reserved only with a sign, $r$ is the block radius elsewhere |
| $L_h=1-(1-\Lambda)r_h^{2(1-s)}$ | $L_h$ | weight factor | kept |
| $S_{\rm walk}$, $C_{\rm walk}$ | $S_{\rm walk}$, $C_{\rm walk}$ | susceptibility and finite prefactor of the walk bound | kept |
| $B_n^{\rm br}$ | $B_n^{\rm br}$ | number of eastward bridges | kept (local) |
| $N_n$ | $N_n$ | number of length-$n$ self-avoiding walks from $o$ | kept (the dictionary's $N$ is not used here); in `zb-grouped` the compression size is $N$ and $\mathsf N_\eta$ the matrix |
| $\mu_{\rm SAW}$, $\mu_0$, $\mu_\delta$ | same | connective constant, input bound, enlarged bound | kept |
| $\nu_0$, $\nu_{\rm B}$ | $\nu_0$, $\nu_{\rm B}$ | walk contraction, block base | kept |
| $n_+=(2r+3)^2$ | $n_+$ | number of sites of the enlarged square | kept |
| $\varepsilon$, $a$, $L$, $\epsilon_{\rm arithmetic}$ (3.3 steps 1, 2) | same | grid parameters | kept (local to `zb-radii`); $a$ is a mesh, not a shift (the shifts of 3.4 are $a_x,a_j,a_l$) |
| $p$, $\chi=1-s/p$ | $p$, $\chi$ | second exponent and Hölder exponent | kept (local to `zb-radii`, `zb-energy`); $\chi$ is also the tilted floor of `h-bands`, a different node |
| $\epsilon_{\rm arithmetic}$ | $\epsilon_{\rm arith}$ | scalar rounding error | shortened |
| $F=h^{2s}C_s\lvert\partial_{\rm e}S^+\rvert\lvert\partial_{\rm e}S\rvert$ (referee, section 5) | $\mathsf F$ | prefactor of the modulus | $F$ reserved |
| $a(E)$, $g(E)$, $a_*$ (3.5 step 3) | same | rate, weight, essential infimum | kept (local to `zb-energy`) |
| $\mathbb P$, $\mathbb E$ | $\Prob$, $\E$ | probability, expectation | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| 3.1 steps 1 to 5; the display of $f(b)$; $L_h$, $\alpha(h)$; $C_{\rm walk}$; the display of the exterior sum; the bound with $[4M(4h+1)L_h^{-1}S_{\rm walk}+4]\nu_0^{d/2}$; table of 4 | `zb-threshold` | (1) $f$; (2) $L_h$, $\alpha$; (3) $C_{\rm walk}$; (4) cavity sum; (5) bound |
| 3.2 statement (1), (2) | `zb-buffered` | (1), (2) |
| 3.2 step 3 (display of the tail sum) | `zb-buffered` | (3) |
| 3.2 steps 4, 5, display (3), table | `zb-radii` | (1) = report (3); table in the statement |
| 3.3 steps 1, 2, display of the enclosure error | `zb-radii` | (2) |
| 3.3 steps 3 to 7, displays (4) and the plaquette bound; section 4 table (columns 1 to 4) | `zb-obstruction` | (1) = report (4); (2) $\mathcal K_s$; (3) $\mathsf N_\eta$; (4) $B_{\rm c}^2$; (5) plaquette bound |
| 3.4 steps 1 to 3, display (5); $\lambda_{\rm c}$ | `zb-grouped` | (1) = report (5); (2) $\lambda_{\rm c}$ |
| 3.5 steps 1 to 3, display (6) | `zb-energy` | (1) modulus (referee); (2) = report (6) |
| section 4 sampling paragraph; summary item 7 | `zb-fits` | none |
| sections 5 and 6 | `zb-open` | none |
