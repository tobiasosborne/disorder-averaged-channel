# Rename table for prefix mt (REPORT58 sections 6C, 7, 8; referee REVIEW58)

Notation of the report as in its section 1: flux $\phi=2\pi\alpha$, $K=H/J=K_0+\lambda V$ with $K_0=-A_\phi$, $\lambda=\sigma/J$, $u=Jt$, $L=JT$, $\mathcal T(B)=\E B_{oo}$; the dictionary section "The lattice in a magnetic field" agrees with it. In section 8 the report works in units of $\sigma$ ($\widetilde H=K/\lambda$, $s_t=\sigma t=\lambda u$, $h=1/\lambda$, gap $g=E'-E$): the node `mt-gaplaw` says so in `\units` and in the statement, `mt-times` says "both". The nodes of this prefix use no earlier node of the record as a premise (REVIEW58 section 6); `p-gap-measure`, `p-pointwise`, `cu-pointwise` are cited in remarks only. Letters not listed below are the report's.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $K$ (and $K_\phi$) | $K$ | $-A_\phi+\lambda V$ | index $\phi$ dropped after saying so in the statement (dictionary rule); $A_\phi$ kept |
| $P$ without subscript (projection), $P_j$, $P_I$, $\mathsf P_{\{E\}}$, $\mathsf P_{\mathrm{pp}}$ | $\Sp$, $\Sp_j=\Sp_{I_j}$, $\Sp_I$, $\Sp_{\{E\}}$, $\Sp_{\mathrm{pp}}$ | spectral projections | the dictionary's symbol $\Sp$; $P_R$ stays the escape probability |
| $a(f)$ | $\mathsf a(f)$ | centre of an eigenvector $f$ (6C) | $a(P)$ is the product of the hopping phases along a path $P$ in the dictionary |
| $A_{\mathrm w}$ | $\mathcal A_{\mathrm w}$ | $141\,b_\lambda\mathcal B+2b_{\mathrm n}M/\lambda$ | $A$ is reserved (adjacency); $A_\phi$ is the hopping with field |
| $k_\eta$ | $\mathsf k_\eta$ | $\frac{\eta}{2\pi}\sinc^2(\eta v/2)$ | $k_d$ is reserved |
| $m_R=(2R+1)^2$ | $q_R$ | number of sites of $B_R$ | $m_2$ is the second moment; $m_R$ would clash at $R=2$; $m_j(a)=\abs{u_j(a)}^2$ and the size $m$ of 8A are kept (no clash in that node) |
| $n=\lceil32ea\rceil$ (8B step 2) | $\nu=\lceil32\ee a\rceil$ | length cutoff of the walk sums | $n_R$ and $n_0$ are in the same node |
| $d_y,d'_y$ (dwells, 8B) | $\mathsf d_y,\mathsf d'_y$ | total dwell times at site $y$ | $d=R+1$ is reserved |
| $d'$ (8A, step 2.3, iterate constant) | $\mathsf d'$ | constant determined by the past | same; $c'$ kept |
| $B_{\mathrm p},C_{\mathrm p},C_{\mathrm e},a_{\mathrm p},b_{\mathrm p},D(n)$ | same | constants of 8A, 8B | roman subscripts; not reserved ($C_d$ has index $d$) |
| $\mathcal R_a$, $\psi_{xo}$, $\mathcal L_R$, $\mathcal B$, $b_{\mathrm n}$, $b_\lambda$, $c$, $c_0$, $c_{\mathrm at}$, $\eta_R$, $L_{\mathrm w}$, $R_*$, $E_R'$, $S_R(u)$, $\Psi$ | same | as in the report | no clash |
| $X,Y$ (6C) | $X=X_1$, $Y=X_2$ | multiplication by the two coordinates | as in the dictionary ($X_j$) |
| $\Var_fX$ | $\Var_fX$ | variance of the coordinate in the probability $\abs{f}^2$ | macro |
| $\mathcal T$ | $\mathcal T$ | trace per site | as in the dictionary section on the field (not the spanning-tree polynomial `\treepoly`) |
| $h$ | $h$ | $=J/\sigma=1/\lambda$ | the dictionary's $h$; reserved and consistent |
| $M$ | $M$ | $=(2\pi)^{-1/2}$ | the dictionary's $M$ (not a matrix) |
| $R$, $d=R+1$ | $R$ | escape radius | reserved and consistent; $d$ is not used |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| 6C steps 1 to 3, displayed identity ($2\E\sum(\operatorname{Var}_fX+\operatorname{Var}_fY)=\dots$) | mt-moment | (1) |
| 6C step 2, display of $\mathcal T((B_1')^*B_2')$ | mt-moment | (2) |
| (7.1), (7.2) | mt-windows | (1) (two lines) |
| (7.3) | mt-windows | (2) |
| (8.1) | mt-gaplaw | (1) |
| (8.3) | mt-gaplaw | (2) |
| (8.2) | mt-gaplaw | (3) |
| (8.4) | mt-times | (1) |
| (8.5) | mt-times | (2) |
| 8C (display of $\Psi$) | mt-channel | defined in the setting (no number) |
| 6A displays (6.1), (6.2), (6.3), 6B display (6.4), (6.5), 5A display (5.1), $R_0(C,w)$ | cited from `mk-escape`, `mk-third`, `mk-test` | not numbered here; (6.1) and (6.3) are cited as parts (ii) and (i) of `mk-escape`, (6.2) as its part (iii), (6.4) as the three intervals of `mk-third`; $R_0$ and $c_0$ are written out in `mt-windows` |
