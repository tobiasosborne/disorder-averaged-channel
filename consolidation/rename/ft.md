# Rename table for prefix ft (REPORT30, refereed by REVIEW30)

Convention of the report: $w=\sigma/J$ (exactly $2309/1000$ at the benchmark), $z=J\lvert t\rvert$, the time unit of every derivative is $1/J$, and $H$ stands for $H/J$ where a generator is written. This is the convention of `z-finite-time`, which these nodes extend; `z` and `w` are kept as there (the dictionary lets a node say which letters it uses: the nodes say so in their `\units` line and statement). Wherever the same object has a letter in `nodes/z-finite-time.tex` (the horizontal current $\mathcal I$, the commutator generator $\mathsf G$, the current trial $\mathsf b$), that letter is used. A symbol is scoped to the node that introduces it, but each replacement below is used in every ft-node that has the symbol. Symbols not listed are kept as in the report. The tables list every letter the report uses for a local object; the whole is local to the `ft` nodes, except for `z`, `w`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $h_c$ (time-cell length) | $h_{\mathrm c}$ | length, in units $1/J$, of one time cell of the numerical mesh | the subscript is always written, as the dictionary does for $v_h$; the report itself says that $h_c$ differs from the dictionary's $h=J/\sigma$; it is never $J/\sigma$ in an ft-node, and each statement says so |
| $z=J\lvert t\rvert$, $w=\sigma/J$ | same | dimensionless time and disorder ratio | as in `z-finite-time` |
| $\mathscr H=L^2(\Omega;\ell^2(\mathbb Z^2))$ | $\mathcal H=L^2(\Omega\times\Z^2,\Prob\times\#)$ | product-Gaussian Hilbert space | $H$ reserved; the form is the referee's (REVIEW30 (a)) |
| $A_{\rm G}$ | $\mathcal A$ | the real skew generator of the wave in the Hermite representation | $A$ is the adjacency matrix; the report says so |
| $A_P=P\widehat AP$, $\widehat A$, $B=(1-P)\widehat AP$ | $\mathcal A_{\mathrm{fin}}=\Theta\widehat{\mathcal A}\Theta$, $\widehat{\mathcal A}$, $\mathcal B=(1-\Theta)\widehat{\mathcal A}\Theta$ | rounded generator, its restriction to the selected list, and the exterior map | $A$ and $B$ reserved |
| $P$ (projection onto the selected list of orbits) | $\Theta$ | orthogonal projection onto the finite list | $P$ is the escape $P_R$, $\Sp$ the spectral projection |
| $\Omega$, $V$, $D=wV-A$, $S$, $Q$ (referee's (a)) | $\Omega$, $\mathsf V$, $H/J=w\mathsf V-A$, $\mathsf O$, $\mathsf Q$ | sample space; multiplication by $v_x$; the Hamiltonian in $J$-units; the reflection $v\mapsto-v$ with sign; the parity phase | $V$, $D$, $S$, $Q$ are reserved or used as the integer scale below |
| $p$, $e$, $b$ | $\mathsf p$, $\mathsf e$, $\mathsf d$ | forward trial, its error $\psi-\mathsf p$, backward ("dual") trial | $p_t$ is the site population, $p$ also a pivot and a polynomial elsewhere; $\mathsf b$ is the current trial of `z-finite-time` |
| $v_k$ (integer coefficient vectors of the trial), $D_p$ | $\boldsymbol\zeta_k$, $D_p$ | integer coefficient vectors; degree of the trial polynomial | $v$ is the disorder; $D_p$ kept |
| $S=2^{48}$, $C=2^{30}$ | $\mathsf S=2^{48}$, $\mathsf C=2^{30}$ | integer amplitude scale and integer coupling scale | $S_i$ is a pivot height, $C_d$ the plateau coefficient |
| $c_j$ ($c_0=\sqrt2$, $c_j=1$) | $\varsigma_j$ | norm of the operator joining the shells $j$ and $j+1$ | $c$ is also the shift in the endpoint formulas and $c(d,T)$ the bracket |
| $c(d,T)$ | $\mathsf c(d,T)$ | the bracket in the lower function | as above |
| $g_j(u)$, $W_j$ | $g_j(u)$, $W_j$ | pure shell barrier; metric (shell weight for the error) | kept; local; the endpoint coupling of the dictionary has no index in this position |
| $G_j$, $K_0$ (continuation payoff and offset) | $\mathfrak G_j$, $\mathsf k_0$ | the weights and the constant of a valid continuation | $G$ is the Green function, $K_0(x)$ the Bessel function |
| $K$ (norm bound of the rounded generator) | $K$ | $K=4+5(\lfloor\sqrt{m_\ast}\rfloor+1)$ | kept; $K_m$ of the dictionary always has a subscript |
| $b_{ij}$ (shell norm outputs), $b_{ij,\rm backward}$ | $\nu_{ij}$, $\nu_{ij,\mathrm b}$ | upper bounds on the root mean square over cell $i$ of the exterior residual in shell $j$ | $b$ is the dual trial and the mark |
| $R_{p,i}$, $R_{b,i}$, $R_k$ (raw endpoint error norms) | $\mathfrak R_{\mathrm p,i}$, $\mathfrak R_{\mathrm b,i}$, $\mathfrak R^{\mathrm{raw}}_k$ | residual allowances of a cell | $R$ is the radius |
| $E_i$, $E_I(s)$, $E_A(s)$, $E_B(s)$, $E_{k,i}$ | $\mathfrak E_i$, $\mathfrak E_I(s)$, $\mathfrak E_A(s)$, $\mathfrak E_B(s)$, $\mathfrak E_{k,i}$ | accumulated norm bounds of the error | $E$ is the energy |
| $C_b$ | $\mathcal X$ | bound of the cross term $\lvert\langle qp(s),e(s)\rangle\rvert$ | $C$ is the integer scale |
| $Q_j=\lceil Sq_j\rceil$ | $\widehat q_j=\lceil\mathsf Sq_j\rceil$ | integer terminal weights | $Q_d$ is the half-plane population |
| $\lambda$, $\lambda_k$ | $\chi$, $\chi_k$ | the nonnegative multiplier of the cross term; the nonnegative rate on remaining-time cell $k$ | $\lambda(\tau)$ is reserved |
| $d_j=\sum_kx_kW_{k,j}/E_k^2-\gamma_j$ | $\eta_j$ | denominator in (2) | $d$ is the distance |
| $f,d_1,e_2$ (rounded first three exterior coefficient entries) | $f_0,f_1,f_2$ | integer coefficients of the quadratic | $d$ and $e$ are used elsewhere |
| $Z_j$ (mixture metric of step 5 of §3.2) | $\mathsf W^{\mathrm{mix}}_j$ | convex mixture of the metrics | $Z_n$, $Z_h$ of the dictionary |
| $A_k=E_{k,i}+.708h_cR_{p,k,i}$ | $\mathfrak n_k$ | normaliser of the mixture | $A$ reserved |
| duration $a/b$ in lowest terms, $a_i$, $e_{i-1}$, $D_i$ (leading-minor recursion) | $\mathfrak p/\mathfrak q$, $\mathfrak d_i$, $\mathfrak e_{i-1}$, $\mathfrak m_i$ | duration of a cell, shifted diagonal, off-diagonal, leading minor | $a$, $b$, $D_p$, $d$ are used in the same section |
| $j_{\rm cur}=\ii[H/J,X_1]$, $\mathcal L=[H/J,\cdot]$, $b_{\rm cur}$ | $\mathcal I$, $\mathsf G$, $\mathsf b_{\mathrm{cur}}$ | horizontal current, commutator generator, frozen current trial | as in `z-finite-time` (the report suppresses the phase as there) |
| $b_k$, $a_k$, $M_{kl}$, $D_{kl}$ (four-vector refinement) | $\mathsf b_k$, $\mathsf a_k$, $\mathsf N_{kl}$, $\mathsf D_{kl}$ | list of the current trial and three adjoined columns, and its Gram data | $M$, $D$, $b$ reserved or used |
| $v$ (solution of $(m_0M+12D)v=m_0a$) | $\boldsymbol\alpha$ | coefficient vector | $v$ is the disorder |
| $A_1,A_2,A_3$ | $\mathfrak a_1,\mathfrak a_2,\mathfrak a_3$ | $\langle\mathcal I,\mathsf G\mathsf b_{\mathrm{cur}}\rangle$, $\lVert\mathsf G\mathsf b_{\mathrm{cur}}\rVert^2$, $\lVert\mathsf b_{\mathrm{cur}}\rVert^2$ | $A$ reserved |
| $M_2(t)=\sum_xx_1^2p_t(x)$ | $\mathfrak M_2(t)$ | instantaneous coordinate second moment | $M=1/\sqrt{2\pi}$ |
| $F(m)$ (current budget) | $\mathsf f(m)$ | mean current budget | $F$ is the bridge-range law |
| $m$ (mean squared dimensionless time), $m_0$, $m_\ast$ (maximal multiplicity) | same | | local; the two $m$'s are never in the same formula |
| $L_{d,T}$ (lower function) | $L_{d,T}$ | | kept: the $L$ of the $\mathtt m$ nodes (a logarithm) does not occur here; $L$ is also the cut radius in `ft-costs`, where it is restated |
| $d$ in $L_{d,T}$ and $c(d,T)$ | $d$ | column index, any integer $\ge11$ | as in `z-finite-time` (a): $d=R+1=11$ is the first case, not the dictionary's meaning in general |
| $\delta$ (terminal discrepancy), $\epsilon_i$, $n$, $n_{\rm out}$, $o_i$, $\lceil\cdot\rceil_+$, $N_b$, $\beta$, $\gamma_j$, $x_k$, $t_k$, $y_\ell$, $q_j$, $u_j$, $l_j$, $a_j$ | same | | kept; local (the letters $t_k$ and $a_j$ are weights and shell norms, never a time or a pivot exponent) |
| $\psi$ | $\psi$ | the exact wave at $J$-time $u$, as an element of $\mathcal H$ | kept |
| $\Pi_{\rm tail}$, $\Pi_{\ge j}$, $\Pi_{<j}$ (REPORT30 \S3.1 step 7; REVIEW30 (g)) | $\one_{\mathrm{tail}}$, $\one_{\ge j}$, $\one_{<j}$ | orthogonal projections, multiplication by the indicator of the tail $\abs{x_1}\ge11$ and of the half-planes $x_1\ge j$, $x_1<j$ | $\Pi$ is the plateau $\Pi_{xo}$ of the dictionary (added by the audit) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| §3.1 step 5: the trial polynomial, $\epsilon_i$ | ft-certificate | (1), (2) |
| §3.1 step 6: $180\times$ the integrated square | ft-certificate | (9) |
| §3.1 step 9: $R_{p,i}$, $E_{i+1}$ | ft-certificate | (3) |
| §3.2 step 1: $l_j$, $a_j$ | ft-certificate | (4) |
| §3.2 step 2: $C_b$ | ft-certificate | (5) ($\mathcal X$) |
| §3.2 step 3, display (1); step 4, display (2) | ft-certificate | (6); (7) |
| §3.3 step 1: the current inequality | ft-certificate | (10) |
| §3.3 step 3: $K_0$ | ft-certificate | (8) ($\mathsf k_0$) |
| §1 items 1 and 2, the table | ft-enclosure | (1) |
| §3.3 step 4: $c(d,T)$, $L_{d,T}$ | ft-enclosure | (2) |
| §3.4 step 4 (the two representations) | ft-positivity | (1), (2) |
| §3.4 steps 1, 2, 3, 3 $\langle2\rangle1$, 5, §5 | ft-costs | parts (a) to (f); displays (1), (2), (3) |
| §5 last two paragraphs, §6, REVIEW30 (h) | ft-open | statement and remarks |

Additional letters, decided here: the horizon $H$ in $W(s)=g(H-s)$ of §3.1 step 7 is written $T$ (the horizon of an enclosure, not the window of the dictionary), as the table of the report does; $h_{\mathrm c}$ is kept with its subscript; $N_b$ (number of Bernstein cells), $D$ (degree of the Bernstein polynomial), $r_l$ (its controls), $\epsilon$ (the integer shift of a cell) are kept and local to step $\langle1\rangle8$ of `ft-certificate`; $L$ and $N=(2L+1)^2$ in `ft-costs` (the cut radius and the number of potentials, and $N$ also the number of bridge modes in part (a)) are local to the part where they are stated; $k$ in `ft-costs` (e) is the order of the Taylor remainder, and $k$ in `ft-certificate` is a multiplicity, a power or a cell index as the step says.
