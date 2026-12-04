# Rename table for prefix k (REPORT8)

REPORT8 works in dimensionless energies ($\widetilde H=H/\sigma$) in its sections 2, 3 and F3, F4, and in physical energies in its sections 1, 4, 5 and F1, F2. Each node states which. Euler's number is written `\ee` in every node; the central cutoff $e=5+12h$ of the report is renamed.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $P=1_{H<\gamma}$, $P(x,o)$, $P_{xo}$ | `\Sp_\gamma`, `\Sp_\gamma(x,o)` | Fermi projection at the fixed energy $\gamma$ | dictionary: $\Sp_\gamma$ (the letter $P$ is the escape probability $P_R$) |
| $P_I$, $P_{\{E\}}$, $P_E$ | `\Sp_I`, `\Sp_{\{E\}}` | spectral projections of $H$ | dictionary |
| $P(dE)$, $P_g$ | `\Sp(\dd E)`, `\Sp_g` | spectral measure of $H$; $\Sp_g=\one_{(-\infty,g)}(H)$ | dictionary |
| $P_\pm$ | `\Sp_-=\Sp_\gamma`, `\Sp_+=1-\Sp_\gamma` | band projections below and above the cut | dictionary |
| $\tau(C)$ | `\tps(C)` | trace per site $\E\,C(o,o)$ | dictionary: $\tau=\log(JT)/\ell$ is reserved |
| $W=M/\sigma$ | `M/\sigma` | density bound, written out | brief; $W$ is also the benchmark width |
| $\kappa$ (normalized effective hopping) | `\varkappa` | $\abs g/\sqrt{\det Y^\ast Y}$ | $\kappa(\tau)$ is reserved; same choice as node `c-resolution` |
| $\kappa_\ast$ | `\varkappa_\ast` | deterministic upper bound on $\varkappa$ | same |
| $k$ (optimized endpoint constant $h/\sqrt{ab}$) | `\hat\varkappa_d` (abbreviated `\hat\varkappa` inside a node) | bound for $\varkappa$ at distance $d$ | $k_d$ is reserved; the report uses $k$ four ways |
| $k$ (momentum vector, $\abs k_2$, $k_j$) | `\vartheta`, `\abs\vartheta_2`, `\vartheta_j` | twist vector of the Fermi sea | letter clash |
| $k=\Tr DB$ (section F2) | `\mu` | retention of a projection | letter clash |
| $k$ (summation index in (12)) | `i` | summation index | letter clash |
| $e=5+12h$ (central cutoff in (6)) | `\mathcal E` | half-length of the central energy interval | $e$ is Euler's number elsewhere |
| $e$ as Euler's number | `\ee` | | macro |
| $a=\lceil(d+1)/2\rceil$, $b=\lfloor(d+1)/2\rfloor$ | `n_{\mathrm{even}}`, `n_{\mathrm{odd}}` | numbers of even and odd vertices of the axial path on $d+1$ vertices | letters $a,b$ clash |
| $a=\sigma/\sqrt m$, $b=1/(\pi W)$ (section 4.5) | `\eta_1=\sigma/\sqrt m`, `\eta_2=1/(\pi W)` with $W=M/\sigma$ written out | end points of the three ranges of $\eta$ | letter clash |
| $a_i=\gamma-E_i$, $b_j=E_j-\gamma$ (4.1) | `\delta^-_i`, `\delta^+_j` | distances of two levels from the cut; $g=\delta^-_i+\delta^+_j$ | $b_j$ is the mark of level $j$ in the dictionary |
| $a=2Mh$ (F3) | `\alpha=2Mh` | scale of the weak tail | letter clash |
| $a$ (rate in (11)) | `\zeta` | decay rate of the reference law | letter clash |
| $a$ (anchor in O1) | `\alpha` | anchor point of the Taylor formula | letter clash |
| $b=(x,y)$, $j_b$ | `(x,y)`, `\mathcal I_{xy}` | oriented bond and its current | letter clash |
| $b_0=2h/l$ | `b_0=2h/n_0` | ramp constant | kept (subscripted, local) |
| $l$ (ramp length) | `n_0` | ramp length in lattice steps | $\ell$ is reserved |
| $Q=\ee^{\ii k\cdot X}P\ee^{-\ii k\cdot X}$ | `\Sp_\gamma^{\vartheta}` | twisted Fermi projection | $Q_d$ is reserved |
| $Q_0$ | `\mathcal Q_0` | contraction constant of the cavity tail | $Q_d$ is reserved |
| $D$ (real observation projection, rank-$m$ projection) | `\mathcal D` | | $D_x$, $D_j$ also used |
| $D_x=\lvert x\rangle\langle x\rvert$ | `\Lambda_x` | site projection | letter clash |
| $D_j$ (constant in $\nu_j([-s,s])\le D_js$) | `\Delta_j` | | letter clash |
| $G_D$ | `G_{\mathcal D}` | compressed resolvent | follows $D$ |
| $F$ (spatial multiplier, section 3) | `\Omega` | real multiplier of endpoint difference one | $F$ is the bridge law |
| $F_\gamma=\sum_i\min(E_i-\gamma,0)$ | `\mathcal F_\gamma` | | $F$ is the bridge law |
| $V_x$, $V$ (potential) | `\sigma v_x`, `\sigma\diag(v)` | potential energy | $V_d$ is reserved; $v_x$ is the dictionary's disorder variable |
| $V_y$ in (13), (14) | `\sigma v_y`; $\partial_{V_y}=\sigma^{-1}\partial_{v_y}$ | | same; so $\sigma^{-2}\E[V_yn_x]$ becomes `\sigma^{-1}\E[v_yn_x]` |
| $u,v$ (two site potentials, bond estimate) | `\phi,\phi'` | potentials at $x$ and $y$ | $v$ is the disorder |
| $\rho_V(t)$, $U_V$ | `\varrho_v(t)`, `U_v` | sample state $U_v\lvert o\rangle\langle o\rvert U_v^\ast$ and propagator | $\rho$ is the Gaussian density; $\varrho$ is the dictionary's density operator |
| $p_x^V=(\rho_V)_{xx}$ | `w_x^v` | sample occupation | $p_t$ is reserved |
| $p_x=B_{xx}$ | `p_t(x)` | averaged population | dictionary |
| $p_s=\Pr(V_x>s)$ | `\varpi_s` | tail probability | $p$ clash |
| $S(B)$ | `\operatorname{Ent}(B)` | von Neumann entropy | $S$ used for matrices and translations |
| $h_2$ | `\operatorname{Hb}` | binary entropy, natural logarithm | $h$ is reserved |
| $S_j$ (unit translation) | `\mathcal S_j` | | letter clash |
| $S$ (upper limit in (7)) | `s_1` | | letter clash |
| $S$, $S_{ij}$ (two-site matrix in the bond estimate) | `\Sigma`, `\Sigma_{ij}` | | letter clash |
| $B=\Im S$ (bond estimate) | `\mathcal B=\Im\Sigma` | | $B$ is the averaged state |
| $\xi$ (Schur pole) | `\zeta` | | $\xi$ is reserved |
| $A_{x,\pm,s}$, $A\le B$ (F1) | `\mathcal A_{x,\pm,s}`, `\mathcal A` | positive parts below $B$ | $A$ is the adjacency matrix |
| $C_x=\E[V_x\rho_V]$ | `\mathcal C_x=\E[\sigma v_x\varrho_v]` | | $C_d$ is reserved |
| $C_j(dE,dE')$ | `\mathcal J_j(\dd E,\dd E')` | joint spectral measure of the current | $C_d$ is reserved |
| $C_m$ | `\Gamma_m` | rank constant in (8) | $C_d$ is reserved |
| $K_T(\omega)$ | `\mathcal K_T(\omega)` | Ces\`aro kernel | $K$ is used for cutoffs and $K_m$ |
| $v_j=\ii[H,X_j]$ | `\mathcal I_j=\ii[H,X_j]` | current | $v$ is the disorder |
| $W_j$ (F3 envelope factors) | `\Xi_j` | | $W$ clash |
| $t$ (threshold in $\Pr\{h/\lvert v-z\rvert>t\}$) | `\theta` | | $t$ is time |
| $F(s)=\nu_j([-s,s])$ (REVIEW8) | `\nu_j([-s,s])` | | $F$ is the bridge law |
| $i$ imaginary unit, $d$ differential | `\ii`, `\dd` | | macros |
| $U_0$, $q$, $\beta=-\tfrac12\log q$ (REPORT4 (6), used in F1 step 4) | `\mathcal U`, `\nu`, `\theta/2` with `\theta=-\log\nu` | constants of `h-spatial` (2) | follows the rename table `h.md` (audit correction) |

Letters kept: $N$, $c_j$, $c$, $c_x$, $L$ (local to a node, defined there), $u$ (parameter of (1)), $E_0=\gamma/\sigma$, $K$, $K_m$, $m$, $n$, $X_j$, $\nu_j$, $\omega$, $\chi_{\mathcal D}$, $\chi_{xy}$, $\pi_{xy}$, $f_\epsilon$, $\Pi_{xo}$, $\Pi_I(x,o)$, $B$, $B_\ast$, $\bar B_T$, $L=\log B$ (entropy node).

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1), section 2 | `k-fermi-tail` | (1) |
| (3), section 3 step 1 | `k-fermi-element` | (1) |
| (4), section 3 step 4 | `k-fermi-element` | (2) |
| (5), section 3 step 5 | `k-plateau` | (1) |
| (6), section 3 step 6 | `k-plateau` | (2) |
| (2), one page and section 4 step 2 | `k-cut` | (1) |
| (8), section 4 step 3 | `k-cut` | (2) |
| (7), section 4 step 2 | `k-cut` | (3) |
| section 1 steps 2 to 5 (O1 to O4) | `k-sumrules` | (1) to (6) |
| (9), section 5 step 1 | `k-moment` | (1) |
| section 5 steps 5 and 6 (bond estimate) | `k-moment` | (2), (3) |
| (10), F1 step 2 | `k-entropy` | (2) |
| (11), F1 step 4 | `k-entropy` | (3) |
| (12), F3 step 2 | `k-weak-tail` | (1) |
| (13), F4 step 1 | `k-corner` | (1) |
| (14), F4 step 3 | `k-corner` | (2) |
| F2 steps 1 to 4 | `k-retention` | (1) to (3) |
| one-page "conjectural next theorem" | `k-two-pivot` | none |
