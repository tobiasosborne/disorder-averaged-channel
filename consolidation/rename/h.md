# Rename table for prefix h (REPORT4)

Convention of the report and of all h-nodes: energies in $\sigma$-units, times in $1/\sigma$, $h=J/\sigma$, except where a node says "$J$-units" (REPORT4 5.6 and 6.3, in `h-floor`, `h-return-upper`). Symbols not listed are kept as in the report. A symbol is scoped to the node that introduces it, but each replacement below is used in every h-node.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $M(r)=\mathbf 1_{r>0}\min(r^s,r^{s-1})$ | $\omega(r)$ | signed allocation function | $M$ reserved ($1/\sqrt{2\pi}$) |
| $d(b)$ | $\mathfrak d(b)$ | normalised shifted fractional moment $\E\abs{v-b}^{-s}/c$ | $d$ reserved (distance) |
| $\lambda$ (constant in (1), table of 2, obstruction) | $\Lambda$ | loss parameter of the criterion | $\lambda(\tau)$ reserved |
| $B$ (slope in $M(k+Bu)$) | $\varsigma$ | slope of the signed numerator | $B_{ki}$, $B_R$ conflicts; $B$ also antisymmetric operator and time constant |
| $S_x$, $S_j$, $S_y$ (Schur numerators) | $\mathcal N_x,\mathcal N_j,\mathcal N_y$ | numerator of $G_{xy}$ on the current graph | $S_i$ reserved (pivot heights) |
| $A_j$ (summands of $S$) | $\Upsilon_j$ | summands $hG^{(x)}_{jy}$ | $A$ reserved (adjacency) |
| $a_*$, $a(h)$ | $\alpha_*$, $\alpha(h)$ | edge weights $ch^s\Lambda$ and (4) | $a$ is also the shift in (1) and $A=\abs a$; $a$ also a constant in 5.4 |
| $A_h=ch^s/a(h)$ | $\Gamma_h$ | first-hop factor | $A$ reserved |
| $A=\abs a$ (2) | $\bar a=\abs a$ | modulus of the shift | $A$ reserved |
| $q=\mu a(h)$ | $\nu=\mu\alpha(h)$ | walk contraction | $q=S_n$ reserved |
| $t=-\log q$ (spatial rate, 3 to 8) | $\theta=-\log\nu$ | spatial rate | $t$ reserved for time |
| $t=k^2h_0^2/u$ (pole displacement, 2) | $\delta=k^2h_0^2/u$ | displacement of the shifted pole | $t$ reserved |
| $H(k)$ (2) | $\Theta(k)$ | cancellation floor $2[1-\max(1/2,\min(1,\abs k)^s)]$ | $H$ reserved (Hamiltonian) |
| $H$ (interval length in (7)) | $\abs I$ | length of the energy interval | $H$ reserved |
| $L$ (loss, 2) | $\mathcal L$ | required loss | $L$ is also a radius and $\E b_1$ in the report |
| $L$, $L_0$ (6.2) | $\mathsf L$, $\mathsf L_0$ | $\E b_1$ and $\E[b_1\mid v_0=0]$ | $L$ clash |
| $b_j$ (6.2) | $\beta_j$ | trial weights on the four neighbours | $b_j$ is the mark in the dictionary |
| $N$ (quadrature count, table of 2) | $N_{\mathrm q}$ | number of quadrature nodes | $N=(2R+1)^2$ in 5.5 |
| $D=U(1-s)/(2-s)$ (2) | $D_U$ | $U/8$ | $D_d$ (endpoint sum) and $D_v$ elsewhere |
| $w=b^2/2$ (2, step 4) | $\varpi=b^2/2$ | argument of the series for $\mathfrak d$ | $w=\sigma/J$ in 5.6 |
| $k_s(e)$, $k$ (multiplier floor in 4) | $\chi_s(e)$, $\chi$ | lower bound of the conditional multiplier | $k_d$ reserved, $k$ is the effective coupling in 1 and 2 |
| $Q=4h^s/k$ | $\mathcal Q=4h^s/\chi$ | band contraction | $Q_d$ reserved |
| $r=(1-Q/2+\sqrt{1-Q})/(Q/2)$ (7) | $\Omega$ | geometric ratio $>1$ | $r$ is the endpoint ratio of the dictionary and $h/h_0$ in 2 |
| $F(i,j)$ (5.2) | $\mathcal F(i,j)$ | $\sum_{E\in I}\abs{P_E(i,j)}^2$ | $F$ reserved (bridge-range law) |
| $F$ (8.4) | $\mathcal G_\epsilon$ | constant $\sqrt{2\rho(0)m^{3/4}/\epsilon}$ | $F$ reserved |
| $p(x)=\Pr(v>x)$ (5) | $\mathsf p(x)=\Prob(v>x)$ | upper Gaussian tail | $p_t$ reserved |
| $P_E$ (5.2) | $\Sp_{\{E\}}$ | eigenprojection | $P_R$ is the escape probability |
| $P$ (monic polynomial, 5.5) | $\mathcal P$ | test polynomial | $P_R$ reserved |
| $M=\E\norm{P(H)\delta_0}^2$ (5.5) | $\mathcal E_{\mathcal P}$ | second moment of the polynomial test | $M$ reserved |
| $z=Jt$, $w=\sigma/J$ (5.6) | $z$, $w$ kept | $J$-unit time and ratio | local to `h-floor` |
| $z$ (bound for $\E Z$, 5.4) | $Z_*$ | $(1+1/b_0)b_0^{R+1}(1+8b_0/(b_0-1)^2)$ | clash with $z=Jt$ in the same node |
| $z=2.26$ (tilt, 7) | $\vartheta=2.26$ | tilt of the transfer matrix | $z$ is the complex energy in the dictionary |
| $u=2+\sqrt{2/\pi}/h$ (7) | $\upsilon$ | parameter of the upper rate | $u$ is the pole variable and a vector elsewhere |
| $U_0$ (3) | $\mathcal U$ | $4\rho(0)\Gamma_hS(4h+1)+4$ | $U_d$ reserved |
| $S=4\cdot3^{51}/(1-q)$ (3) | $S=4\cdot3^{51}/(1-\nu)$ | susceptibility bound (letter kept) | the Schur numerator $S_x$ was renamed |
| $B=\max(1,C/\epsilon)$ (8.3) | $\mathcal B_\epsilon$ | time-bound parameter | $B$ clash |
| $m=(2R+1)^2$ (8) | $\mathfrak m$ | size of the observation square | $m$ is the spectral mass in 5 |
| $d=\sqrt{10}\,h$ (6.2) | $\delta_h=\sqrt{10}\,h$ | width parameter of the scalar trial | $d$ reserved |
| $R_0=\lvert0\rangle\langle0\rvert$, $\delta_0$, $\Pi_0$ | $\varrho_o=\lvert o\rangle\langle o\rvert$, $\delta_o$, $\Pi_{oo}$ | launch-site density operator, vector and return plateau | the dictionary writes the launch site $o$; $R$ reserved; $\Pi_0$ is the averaged plateau (it is bounded by an expectation in (8)); the sample plateau is written $\Pi^{\mathrm s}_{oo}$ |
| $B$ (antisymmetric operator, 6.1) | $\mathsf B$ | real antisymmetric finitely supported trial operator | $B$ clash |
| $t$ (Mehler generating variable, 5.5) | $y$ | formal variable of $[(1-y)(1+(1-2\mathsf v)y)]^{-1/2}$ | $t$ reserved for time |
| $z$ (formal heat-kernel parameter, 5.5) | $\zeta$ | parameter in $(h\zeta)^n/n!$ | $z$ is $Jt$ in 5.6 |
| $z$ (formal Laurent variable, 4.3) | $\mathsf z$ | variable in $[1-\mathcal Q(2+\mathsf z+1/\mathsf z)/4]^{-1}$ | $z$ complex energy |
| $v$ (sum of squared residence fractions, 5.5) | $\mathsf v$ | $0\le\mathsf v\le1$ | $v$ is the potential |
| $Z$ (standard normal in $\E[(P^2)^{(n)}(\sqrt v Z)]$, 5.5) | $\mathsf g$ | standard normal variable | $Z$ is the coefficient sum of 5.4 |
| $\Pr$ | $\Prob$ | probability | macro |
| $\mathbf 1$ | $\one$ | indicator | macro |

Kept without change although they appear elsewhere in the dictionary with a different meaning (local to one node): $c$, $c_s$, $c_0$, $e$, $e(b)$, $f$, $g$, $g_s$, $U$, $W$, $K$, $C$, $C_h$, $D_d$, $D_v$, $a$, $b$, $b_0$, $b_l$, $m$, $m_0$, $m_E$, $N$, $Z_i$, $Z$, $Y$, $X_j$, $l_j$, $x=\sigma T$ (in `h-time`), $\mu$, $\epsilon$, $T_\epsilon$, $X$, $\mathrm{He}_n$, $\rho_{\sqrt2}$, $\rho_2$ (densities with those standard deviations, as in the dictionary).

## Displays

The report numbers displays (1) to (9) across sections; each node restarts at (1).

| report display or section | node id | node display number |
|---|---|---|
| 1, (1) | `h-criterion` | (1) |
| 1, (2) | `h-criterion` | (2) |
| 2, (3) | `h-certificate` | (3) |
| 2, step 3, (4) | `h-certificate` | (4) |
| 2, table of $1/h_0$ | `h-certificate` | table in the statement, part (b) |
| 3, (5) | `h-spatial` | (1) |
| 3, (6) | `h-spatial` | (2) |
| 4, (7) | `h-bands` | (2) |
| 4, table of edges | `h-bands` | table in the statement, part (c) |
| 5, steps 1 to 3 (unnumbered) | `h-return-lower` | (1) for $m$; (2) is written out from the text of step 3 |
| 5, step 4 (unnumbered) | `h-floor` | (1) (assembled from the text) |
| 5, step 5, the bound for $P_R(\infty)$ | `h-floor` | (2) |
| 5, step 5, the sum bounding $M$ | `h-floor` | (3) |
| 5, step 6, the sum of longer itineraries | `h-floor` | (4) |
| 5, step 7, the formula for $\E Y^n/n!$ | `h-floor` | (5) |
| 6, (8) | `h-return-upper` | (1) |
| 6, step 2, the scalar bound | `h-return-upper` | (2) |
| 6, step 4 and 7 (unnumbered) | `h-direct` | (a) to (c); the limsup bound is (2) |
| 8, (9) | `h-time` | (3) |
| 8, step 4, $X$ | `h-time` | (4) |
| 9, last paragraph | `h-obstruction` | none (statement parts (a) to (c)) |
