# Rename table for prefix z (REPORT14)

Convention of the report: $w=\sigma/J$ (exactly $2309/1000$ at the benchmark), $h=J/\sigma$. Energies $E$ are in units of $\sigma$ in report sections 3, 5 and 6 (and in the mass obstruction of 6.4) and in units of $J$ in sections 4, 6.1 to 6.3 and 7. The units are stated in the `\units` line of each node; where a node uses both, it says where. Times: $z=J\lvert t\rvert$ in `z-finite-time` (kept, as in `h-floor`). Symbols not listed are kept as in the report. A symbol is scoped to the node that introduces it, but each replacement below is used in every z-node that has the symbol. The `h` nodes (REPORT4) are the model: where the same object has a name there, that name is used.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $c_s=\E\lvert v\rvert^{-s}$ | $c=\E\lvert v\rvert^{-s}$ | normalising constant | as in `h-criterion` (the exponent $s$ is fixed in each statement) |
| $D_s(b)=\E\lvert v-b\rvert^{-s}/c_s$ | $\mathfrak d(b)$ | normalised shifted fractional moment | as in `h-criterion`; $D$ reserved for other uses in section 5 |
| $\omega_s(r)$ | $\omega(r)=\one_{r>0}\min(r^s,r^{s-1})$ | signed allocation function | as in `h-criterion` |
| $a=c_sh^s[1-(1-\Lambda)\min(1,(h/h_0)^{2(1-s)})]$ (3, statement) | $\alpha(h)$ | edge weight | as in `h-certificate`, `h-spatial` ($a$ is also the shift and a length) |
| $\nu=\mu a$ | $\nu=\mu\alpha(h)$ | walk contraction | as in `h-spatial` |
| $\Gamma=c_sh^s/a$ | $\Gamma_h=ch^s/\alpha(h)$ | first-hop factor | as in `h-spatial` |
| $C=4\cdot3^{54}/(1-\nu)$ | $S=4\cdot3^{54}/(1-\nu)$ | susceptibility bound; the report and REVIEW14 write $C$ | the letter of the same object in `h-spatial` ($S=4\cdot3^{51}/(1-\nu)$); in `z-threshold` the prefactor is therefore $4M\Gamma_hS(4h+1)+4$, which is the report's $4M\Gamma C(4h+1)+4$ |
| $a_0$, $A_0=\lvert a_0\rvert$ (shift in (1)) | $a_0$, $\bar a_0=\lvert a_0\rvert$ | shift of the pivot argument | $A$ reserved (adjacency); as in `h-criterion` ($\bar a$) |
| $B$ (slope in $\omega_s(k+Bu)$) | $\varsigma$ | slope of the signed numerator | as in `h-criterion` |
| $H$ in (2) (total multiplier loss) | $\Xi$ | total loss of the two multipliers | $H$ reserved (Hamiltonian); $\Theta(k)$ of `h-certificate` is the first cancellation bound of step 3 |
| first bound of step 3: $2[1-\max(1/2,\min(1,\lvert k\rvert)^s)]$ | $\Theta(k)$ | cancellation floor | as in `h-certificate` |
| $L$ (required/verified loss) | $\mathcal L$ | loss | as in `h-certificate`; $L$ is a radius elsewhere |
| $P=Mm\,U^{1-s}/c_s$ | $\mathfrak p=MmU^{1-s}/c$ | constant of the slope integral | $P$ reserved ($P_R$) |
| $D=2PU/[(m+1)(1-\Lambda)]$ | $\mathfrak D=2\mathfrak pU/[(m+1)(1-\Lambda)]$ | first-moment constant of step 5 | $D$ is the walk-sum bound of section 5 and the density of section 4 in other z-nodes |
| $e_b=e^{-b^2/2-D\lvert b\rvert}$ | $\mathsf e_b=\ee^{-b^2/2-\mathfrak D\lvert b\rvert}$ | lowered Gaussian weight | $e$ is the Euler number and an energy elsewhere |
| $\delta_k=k^2h_0^2/u$ | $\delta_k$ | displacement of the shifted pole | as in `h-certificate` |
| $(x_0$ cell parameter$)$ | $x_0$ | kept | local |
| $K_0(x)=\int_0^\infty\ee^{-x\cosh v}\,\dd v$, $K_q(a)=\int_0^\infty\ee^{-a\cosh v}\cosh(qv)\,\dd v$ | same | Bessel-type integrals | kept ($K_q$ here is not a cutoff $K$) |
| $\alpha=c_sh^s\Lambda$ (3.9) | $\alpha_*=ch^s\Lambda$ | edge weight at the tested hopping $h$ | $\alpha(h)$ is the interpolated weight of `z-threshold`; as `h-criterion` writes $\alpha_*$ |
| $T$ (operator $(TF)(b)=h^s\int\rho(b+u)\lvert u\rvert^{-s}F(h^2/u)\,\dd u$) | $\mathcal K$ | positive integral operator | $T$ reserved |
| $A_\eta$ (matrix) | $\mathsf N_\eta$ | matrix of the compressed operator | $A$ reserved |
| $d=2MhK_0(h^2)$, $b_j=(A_0)_{0j}$ (3.9.2) | $q_0=2MhK_0(h^2)$, $q_j=(\mathsf N_0)_{0j}$ | diagonal entry and first-row entries | $d$ and $b$ reserved |
| $z=1/2.544$ (fugacity, 3.9.3) | $\mathsf z=1/2.544$ | step fugacity of the bridge count | $z$ is the complex energy; $\mathsf z$ as in `h-bands` |
| $t$ (formal variable of the generating functions $[(1-zt)(1-t/z)-Et]^{-1}$ and $1/[1-(2+w^2)t+t^2]$, 4.2, 4.5) | $\mathsf u$ | formal variable | $t$ is time and is reserved in the dictionary; used in `z-floor` only (added in the audit of `z`) |
| $t_i$ (poles of the Boole identity, 4.3 step 1) | $\vartheta_i$ | poles | $t_i$ is the pivot exponent and is reserved in the dictionary; used in `z-floor` only (added in the audit of `z`) |
| $C_{ij}=z^{\lvert i-j\rvert}$ | $\mathsf C_{ij}=\mathsf z^{\lvert i-j\rvert}$ | row kernel | kept letter, sans serif |
| $F_m$, $B_m$ (3.9.3) | $\mathsf f_m$, $\mathsf b_m$ | weights of bridge pieces | $F$ reserved; $b$ is the mark |
| $S_N$ | $S_N$ | rational sum of 3.9.2 | kept (local to `z-obstruction`, where there is no susceptibility) |
| $B_n$ (columns recursion, 4.2) | $\mathsf Y_n$ | $\mathsf Y_{-1}=0$, $\mathsf Y_0=1$, $\mathsf Y_n=(-E-A_y)\mathsf Y_{n-1}-\mathsf Y_{n-2}$ | $B$ reserved |
| $F_n(E)=\lVert B_n\delta_0\rVert^2$ | $\mathsf f_n(E)=\lVert\mathsf Y_n\delta_0\rVert^2$ | squared norm | $F$ reserved |
| $b_n$ (vectors, 4.1) | $\boldsymbol\beta_n$ | coefficient vectors, $\boldsymbol\beta_{-1}=0$, $\boldsymbol\beta_0=\delta_{i_\perp}$ | $b$ is the mark; $b$ is a bound on $\lvert E\rvert$ in 4.3 to 4.5 |
| $V_n$ (column potentials, 4.1) | $V_n$ | kept | local |
| $\phi$, $\phi_n$ | $\phi$, $\phi_n$ | kept | local |
| $\chi_{B_{10}}$, $\chi_{B_{10}^c}$ | $\one_{B_{10}}$, $\one_{B_{10}^c}$ | indicators | $\chi$ is the tilted-moment floor in `h-bands` |
| $S_o(E)=\langle n,(H^o-E)^{-1}n\rangle$ (4.3) and $S_o=\langle u,\boldsymbol w\rangle$ (5) | $\Sigma_o(E)$ | scalar self-energy of the root | $S_i$ reserved (pivot heights) |
| $\boldsymbol w=(\widetilde H^o-E)^{-1}u$, $\boldsymbol w_{\rm out}$ (5) | $\mathbf q$, $\mathbf q_{\mathrm{out}}$ | cavity response vector | $w=\sigma/J$ |
| $D_w(b)$ (4.4) | $D_w(b)$ | lower density bound | kept (local to `z-floor`) |
| $Z$ (common mean of the four neighbour potentials, 4.3) | $Z_0\sim N(0,w^2/4)$ | common mean | $Z(E)$ is the coefficient sum of 4.1 |
| display (4) of 4.4 | `z-floor` (2) | band bound | the nodes number their displays from (1) |
| $\rho_w(a)=Me^{-a^2/(2w^2)}/w$ | $\rho_w(a)$ | density of $wG$ | kept |
| $k$ (tilted-moment lower bound), $\mathcal Q=4h^s/k$ (5.5) | $\chi$, $\mathcal Q=4h^s/\chi$ | certified lower tilted moment, band contraction | as in `h-bands` ($k$ is kept for the matrix threshold in 5.8) |
| $\chi$ (near projection onto $B_r\setminus\{o\}$, 5.8) | $\mathsf Y$ | near projection | $\chi$ is the tilted floor above; $\mathsf Y_n$ of `z-floor` is a different node |
| $G$, $G'$ (good length, (6) and 5.8) | $\mathcal G$, $\mathcal G'$ | length of the good set | $G$ is the Green function |
| $p=2/s$, $c=(p-1)^{1/p}$, $l_p$ (5.6) | $\varpi=2/s$, $c_\varpi=(\varpi-1)^{1/\varpi}$, $\mathsf l_\varpi$ | exponent and convex minorant | $p$ is a polynomial and $p_E$ a weight; $\ell$ reserved |
| $b$ (auxiliary energy in 5.3, 5.8) | $b$ | kept | local |
| $V(b)$, $V_{\rm site}(b)$ | same | upper bounds for expected spectral mass above $b$ | kept ($V_d$ reserved only with a subscript) |
| $\mu_u$, $\mu_j$ (5.3, 5.4) | $\mu_u$, $\mu_j$ | spectral measure of $u$, moments | kept (local to `z-retention`) |
| $G_I$ (5.8) | $\mathsf G_I=\one_I(\widetilde H^o)(\widetilde H^o-E)^{-1}$ | restricted resolvent | $G$ clash |
| $B$ (rectangular matrix, 5.8.1) | $\mathsf B$ | rectangular matrix of the inertia identity | $B$ reserved |
| $B$ (antisymmetric trial matrix, 6.1) | $\mathsf B$ | real antisymmetric finitely supported trial matrix | as in `h-return-upper` |
| $\lvert o\rangle\langle o\rvert$ | $\varrho_o=\lvert o\rangle\langle o\rvert$ | launch-site operator | as in `h-return-upper` |
| $p(x)=[(x-1.35)/(b-1.35)]^3$ (6.4) | $p(x)$ | test polynomial | kept; $b=3.46^2$ |
| $\mathcal N$ (expected root spectral measure) | $\mathcal N$ | kept | as in the report |
| $L=[H/J,\cdot]$ (7.4) | $\mathsf G=[H/J,\cdot]$ | generator of conjugation | $L$ is the patch radius in 7.6 |
| $j=i[H/J,X_1]$ (7.4) | $\mathcal I=\ii[H/J,X_1]$ | horizontal current | $j$ is an index; as in `k-moment` ($\mathcal I_j$) |
| $\mu_j$ (spectral measure of $L$ at $j$) | $\nu_1$ | spectral measure of $\mathsf G$ at $\mathcal I$ | as in `k-moment` ($\nu_j$) |
| $b$ (trial in (9)) | $\mathsf b$ | trial element | $b$ is the mark |
| $J_n(2z)$ (Bessel function) | $\mathrm J_n(2z)$ | Bessel function of the first kind | $J$ is the hopping |
| $v=2z/(d+3)$ (7.1 step 1) | $q_d=2z/(d+3)$ | ratio of the error series | $v$ is the potential |
| $B_d$ (7.1 step 1) | $\mathfrak B_d$ | lower bound of the aligned straight coefficient | $B$ reserved |
| $b(z)$, $b'$ (7.6) | $\mathfrak b(z)$, $\mathfrak b'$ | certified lower bound on the clean exterior norm and its reduction | $b$ is the mark |
| $V(u)$, $V_0(u)$ (7.1 step 1) | same | averaged and clean one-column propagators | kept |
| $w=\sigma/J$, $z=J\lvert t\rvert$ | $w$, $z$ | kept | as in `h-floor` |
| $\Pr$ | $\Prob$ | probability | macro |
| $\mathbf 1$ | $\one$ | indicator | macro |

Kept without change although they appear elsewhere in the dictionary with a different meaning (local to one node): $d$ in `z-finite-time` is the distance of the landing column, any integer $\ge11$ (the dictionary's $d=R+1$ is the case $d=11$ at $R=10$), $F_{\rm lin}$ in `z-finite-time` is a field strength, $U$ (window, $U=.11$), $m=1/(1-s)$, $P$ is not used, $W$ (loss of (2)), $g_1,g_2,g$, $f$, $\Lambda$, $\mu$, $\eta=(1-s)/2$, $\varphi_j$, $N$, $n_r$, $L_n$, $Z(E)$, $Z_b$, $F$ not used, $K$, $\Delta=K-e$, $I$, $m_I$, $e$ (energy in section 5), $a$, $r$, $\beta$, $n=(2L+1)^2$ in `z-finite-time`, $a_j$, $v_j$, $c_j$, $g_j$, $T_*$, $N$ (cells), $\epsilon_k$, $X=w^2z^2/(d+2)$.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| 3, steps 1 to 7 (signed pivot, displays (1), (2), and the lookup bound) | z-threshold | (3) = report (1); (4) = report (2); (5) = the small-coupling bound; (6) = the inside bound of the lookup |
| 3, step 7 (the suffix-count sub-step 1, with the walk multiplier) | z-walk | (1) |
| 3, step 7 (hopping range, constants $\nu$, $S$, prefactor) and summary item 1 | z-threshold | (1), (2) of the statement |
| 3, steps 8 and 9, summary item 2 | z-obstruction | (1) = the centred-pivot bound of 3.9.2; (2) = the matrix of 3.9.1 |
| 4, steps 1 to 5, displays (3), (4) | z-floor | (1) = report (3); (2) = report (4) |
| 5, steps 1 to 8, displays (5), (6), (7) | z-retention | (1) = (5); (2) = (6); the single-slice bound (7) is unnumbered in (d); (3) is the matrix bound of step 8 |
| 6, steps 1 to 3 | z-return-upper | (1) |
| 6, step 4 | z-return-upper | (2) |
| 1, item 3 (the table) | z-table | the table in the statement (unnumbered) |
| 7, displays (8), (10), (9) and step-1 displays | z-finite-time | (1) = (8); (2) = the farther-column bound; (3) = (10); (4) = the error bound of 7.1; (5) = (9) |
| 9, 10, 1 item 5 (last sentence) | z-open | - |
