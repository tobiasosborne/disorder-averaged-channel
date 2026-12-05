# Rename table for prefix fc (REPORT38, refereed by REVIEW38)

Convention of the report: $w=\sigma/J=2309/1000$ at the benchmark, $z=J\lvert t\rvert$, time unit $1/J$, $H$ stands for $H/J$ where a generator is written. These nodes extend the `ft` nodes, and every symbol that has a letter in `nodes/ft-certificate.tex` or `nodes/ft-enclosure.tex` (see `consolidation/rename/ft.md`) is written as there. A replacement is used in every `fc` node that has the symbol. Symbols not listed are kept as in the report. The letters of the first table are scoped to the node that introduces them; a letter reused in two nodes for two different local objects is noted in the last column.

**Decision on $z$.** The brief notes that $z$ may clash with the dictionary (complex energies, `G(z)`). It is kept: $z=J\lvert t\rvert$ and $w=\sigma/J$ are the letters of `z-finite-time`, `ft-certificate`, `ft-enclosure`, `ft-positivity`, `ft-open`, which every `fc` node cites and whose tables (Table 1 of REPORT38 included) are in $z$; a rename would make the `fc` statements differ in letter from the statements they compare with. The two meanings never occur in one formula in these nodes. Every `fc` node says in its `\units` line and its statement that $z$ is the dimensionless time and not an energy. (Flagged in the final message of the transcription.)

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| $z=J\lvert t\rvert$, $w=\sigma/J$ | same | dimensionless time and disorder ratio | as in `z-finite-time`; see the decision above |
| $h$ (length of a time cell, $h=1/8$ in §3.1 ⟨2⟩5) | $h_{\mathrm c}$ | length of a time cell in units $1/J$ | $h=J/\sigma$ of the dictionary; as in `ft` |
| $h_j=G_j-c$ (terminal test, §3.1 ⟨1⟩4) | $\gamma_j=\mathfrak G_j-c$ | payoff minus its constant | as `ft-certificate` (6), (7) |
| $D_j=\sum_kx_kW_{k,j}/E_k^2-h_j$ | $\eta_j$ | denominator of the completed square | as `ft-certificate` (7) |
| $G_j$, $K_0$ (continuation weights and offset) | $\mathfrak G_j$, $\mathsf k_0$ | | $G$ is the Green function, $K_0$ the Bessel function; as `ft` |
| $p$, $e$ (polynomial trial and its error) | $\mathsf p$, $\mathsf e$ | forward trial and error $\psi-\mathsf p$ | $p_t$ is the population; as `ft` |
| $q$ (positive diagonal payoff tested by the backward trial) | $q_j$ | terminal weights | kept, as in `ft-certificate` (4), (5) |
| $C_b$ | $\mathcal X$ | bound of the cross term $\lvert\langle q\mathsf p(s),\mathsf e(s)\rangle\rvert$ | $C$ is the integer scale; as `ft` |
| $E_k$, $R_k$, $A_k$ (norm bounds, residual allowance, normaliser of the mixture) | $\mathfrak E_k$, $\mathfrak R_k$, $\mathfrak n_k$ | | as `ft` ($E$ energy, $R$ radius, $A$ adjacency) |
| $b_j$ (exterior RMS bounds, §3.1 ⟨2⟩5) | $\nu_j$ | upper bounds on the root mean square of the exterior residual in shell $j$ | as `ft` ($\nu_{ij}$) |
| $Z_j$ (mixture of metrics) | $\mathsf W^{\mathrm{mix}}_j$ | convex mixture of the metrics | $Z_n$, $Z_h$ of the dictionary; as `ft` |
| $a_j=(W_j^+)^2/Z_j$ (§3.1 ⟨2⟩5) | $\mathfrak z_j$ | weight in the squared endpoint bound | $a_j$ is the upper shell norm of `ft-certificate` (4) and is kept for that |
| $u_j$ (upper shell norm of the trial, §3.1 ⟨1⟩2, ⟨1⟩4, §3.2) | $a_j$ | $l_j\le\lVert\mathsf p_j(s)\rVert\le a_j$ | as `ft-certificate` (4); $u_j$ is the integer-scaled norm there |
| $\tau=T-s$ (remaining time at the stop, §3.1 ⟨1⟩3) | written $T-s$ | remaining time | $\tau$ is reserved |
| $[u_i,v_i]$ (forward-time interval of remaining-time cell $i$, §3.1 ⟨1⟩3) | $[s_i,s_i']$ | | $u$ is the remaining time, $v$ the disorder |
| $c_j$ ($c_0=\sqrt2$, $c_j=1$; norm of the operator joining shells $j$, $j+1$) | $\varsigma_j$ | | as `ft` |
| $\mu\ge0$ (multiplier of the cross term, §3.1 ⟨1⟩4) and $r_i\ge0$ (rates of the barrier, §3.1 ⟨1⟩3) | $\chi$ and $\chi_i$ | multiplier; nonnegative rate on remaining-time cell $i$ | the report's $\lambda$ and $\lambda_k$ of REPORT30 are $\chi$, $\chi_k$ in `ft`; $\mu$, $r$ are used here for other objects (measure; elapsed time) |
| $F(\cdot)$ (current budget, minimum of 216 lines) | $\mathsf f_{216}(\cdot)$ | the budget of `fc-budget` | $F$ is the bridge-range law; $\mathsf f$ is already the budget of `ft-certificate` (e) (a minimum over nineteen expressions), a different function |
| $M_2(z)=\sum_xx_1^2p_t(x)$ | $\mathfrak M_2(z)$ | instantaneous coordinate second moment | $M=1/\sqrt{2\pi}$; as `ft` |
| $j_c=\mathrm i[H/J,X_1]$, $L=[H/J,\cdot]$, $b$ (corrector) | $\mathcal I$, $\mathsf G$, $\mathsf b$ | horizontal current, commutator generator, finite corrector | as `ft` ($\mathsf b_{\mathrm{cur}}$) |
| $a$, $b_0$ (slope and intercept of a corrector's line, §3.1 ⟨1⟩1) | $\mathsf a$, $\mathsf b_0$ | $\mathsf a\ge\lVert\mathcal I-\mathsf G\mathsf b\rVert^2$, $\mathsf b_0\ge12\lVert\mathsf b\rVert^2$ | $b$ is the dual trial and the mark; $\mathsf a$ is not the Gram number $\mathfrak a_1$ of `ft-certificate` |
| $(A,B)$ (trading pair of the sinc inequality) | $(\mathsf A,\mathsf B)$ | | $A$ is the adjacency matrix |
| $\rho_j$ (clipped shell masses, REVIEW38 §2) | $\mu_j$ | mass of shell $j$ | $\rho$ is the Gaussian density |
| $I_j$ (edge current between shells $j$ and $j+1$) | $I_j$ | | kept; $I_j$ of §3.6 (boundary isometry) is written $\mathsf I_j$ there |
| $K$ (skew tridiagonal matrix of the relaxation) | $\mathfrak K$ | skew chain, subdiagonal $1$, superdiagonal $-1$ | $K=4+5(\lfloor\sqrt{m_\ast}\rfloor+1)$ of `ft-certificate` (b) |
| $u(0)$, $u_j$ (amplitudes moved by $K$) | $\boldsymbol\omega(0)$, $\omega_j$ | moving amplitudes | $u_j$ are the upper shell norms |
| $m_\ast=0.038874$ and $m$ (moving masses of the first and the stronger vector) | $\mu^{(1)}_{\mathrm{mv}}$, $\mu^{(2)}_{\mathrm{mv}}$ | moving mass | $m_\ast$ is the largest multiplicity of `ft-certificate` (b) |
| $M(r)$ (clipped second moment of the comparison trajectory) | $\mathcal M(r)$ | | $M=1/\sqrt{2\pi}$ |
| $a_{\min}$ | $\mathsf a_{\min}$ | least slope of the 216 lines | as the slope $\mathsf a$ |
| $c_\ast$ (joint tag), $\gamma$ (tag in REVIEW38 §6) | $\mathfrak c$ | joint tag: capped occupation counts of the tagged shells | $c$ is a constant of (6), (7); $\gamma_j$ is the payoff minus its constant; weights $g_{c_\ast,j}$, $g_{\gamma,j}$ are $g_{\mathfrak c,j}$ |
| $A_\ast$, $v$ (dwell time away from the origin, §3.4) | $y$ | total residence time away from $o$ | $A$ adjacency, $v$ disorder |
| $\lambda$ (tilt, $b=wz+\lambda/w$) | $\varphi$ | tilt parameter, a positive number | $\lambda(\tau)$ is reserved; $\chi$ is the multiplier |
| $b$ (phase parameter $b=wz+\lambda/w$ of the test vector) | $\vartheta=wz+\varphi/w$ | real parameter of the test vector $\ee^{\ii\vartheta v_o}$ | $b$ is the mark and the dual trial; $t$ is time |
| $R=\sum(l_i/v)^2$ | $\mathfrak S=\sum_i(l_i/y)^2$ | sum of squares of the normalised dwell times | $R$ is the radius |
| $d_i$ (Dirichlet parameters) | $\alpha_i$ | numbers of segments at the non-origin sites | $d$ is the distance |
| $h_\pm$ | $\mathfrak h_\pm$ | the two bounds for $\E\mathfrak S$ | $h=J/\sigma$ |
| $c=w^2(1+h_\pm)/2$ | $\gamma_\pm=w^2(1+\mathfrak h_\pm)/2$ | quadratic coefficient of the bounding exponential | $c$ is a constant in (6), (7) |
| $G_0$, $G_d$ (walk generating series by length) | $\mathcal N_0(u)$, $\mathcal N_{d_\ast}(u)$ | | $G$ is the resolvent |
| $B=1-1/G_0$, $D=G_d/G_0$ | $\mathcal F(u)$, $\mathcal D(u)$ | first-return series; series of the walks that do not return to $o$ after the first step | $B$, $D$ reserved or used |
| $b(a,T,\lambda)$ (bracket of the closed form) | $\mathfrak b(a,T,\varphi)$ | | $b$ is the mark |
| $D_x$ (Manhattan distance of a landing, §3.5) | $D_{\mathrm M}$ | | $D$ is used for the series $\mathcal D$ in another node; the subscript says Manhattan |
| $d_i$ (coefficients of $f(s)=\sum d_is^i$, §3.5 ⟨1⟩6) | $\beta_i$ | Taylor coefficients of $f$, $\beta_i=c_{22+2i}/c_{22}$ | $d$ is the distance |
| $p(y)=y^2-19y/20+6/29$ (test polynomial) | $\mathsf r(y)$ | | $p$ is the population |
| $f_j(v)$ (amplitude on column $j$, §3.6) | $\phi_j(v)$ | column-$j$ amplitude | $f_d$ is the plateau fraction |
| $a_j(t)$ (norm of $f_j$ with the disorder expectation, §3.6) | $\mathsf n_j(t)$ | | $a_j$ is the upper shell norm |
| $k(v)$, $k_j(v)$ (kernel of the Volterra recursion) | $\mathsf k_j(v)$ | | $k_d$ of the dictionary always has the subscript $d$; $k$ is also a multiplicity in other nodes |
| $c$ ($c=1$ or $\sqrt2$, §3.6) | $c_{\mathrm b}$ | boundary coupling constant | $c$ is a constant in (6), (7) |
| $I_j$ (boundary isometry, §3.6) | $\mathsf I_j$ | | $I_j$ is the edge current of §3.2 |
| $\mathscr H$, $\Theta$, $\mathsf S$, $\mathsf C$, $K$ (Hermite space, projection onto the list, integer scales, bound), $W_k$, $W^\pm_k$, $l_j$, $u_j$, $x_k$, $t_k$, $\beta$, $q_j$, $\mathsf V$, $\mathsf O$, $\mathsf Q$ | as in `ft` | | `consolidation/rename/ft.md` |
| $m$ (mean squared dimensionless time, §3.1), $m'$ (second hop length, §3.5) | $m$, $m'$ | | kept, local; $m$ never occurs with the moving masses |
| $N_j$ (Hermite quanta in shell $j$, REVIEW38 §6) | $N_j$ | | kept |

## Displays

REPORT38 has few numbered displays; its steps are written $\langle1\rangle1,\dots$ inside sections 3.1 to 3.6, and the display numbers below are those of the node files.

| report display or section | node id | node display number |
|---|---|---|
| §1 Table 1 and REVIEW38 "Statements for the record" 1 (table of $T$ and $U(T)$) | fc-curve | (1) |
| §3.1 ⟨1⟩2, ⟨2⟩1 to ⟨2⟩5, ⟨1⟩3, ⟨1⟩4; REVIEW38 §1 ⟨1⟩3 to ⟨1⟩5, §7 | fc-curve | steps $\langle1\rangle1$ to $\langle1\rangle6$; (2), (3), (4), (5) |
| §3.1 ⟨1⟩1 and ⟨2⟩1; REVIEW38 §1 ⟨1⟩1, ⟨1⟩2 (display of $(\mathsf A,\mathsf B)$, table of the six lines) | fc-budget | (1), (2) |
| §3.2 ⟨1⟩1 to ⟨1⟩4; REVIEW38 §2 | fc-relaxation | (1), (2) |
| §3.4 ⟨1⟩1 to ⟨1⟩6 | fc-floor | (1) to (6) |
| §3.5 ⟨1⟩1 to ⟨1⟩5 and ⟨2⟩1, ⟨2⟩2; §4 first bullet; REVIEW38 §4 ⟨1⟩1, ⟨1⟩2 | fc-taylor | (1) to (3); table of the nine coefficients |
| §3.5 ⟨1⟩6; REVIEW38 §4 ⟨1⟩3 | fc-hankel | (1) to (4) |
| §3.6 ⟨1⟩1 to ⟨1⟩3; REVIEW38 §5 | fc-column | (1), (2) |
| §3.3 ⟨1⟩1, ⟨1⟩2; §5 last paragraph on tags; REVIEW38 §6 | fc-tags | (1), (2) |
| §5 (what failed), §6 (what to do next); REVIEW38 "Novelty and comparison" | fc-open | statement and remarks |

Additional decisions. The letter $\varphi$ is the tilt only in `fc-floor`; the angle of no other node of this prefix. The letter $\mu$ is a shell mass in `fc-relaxation` and a measure in `fc-hankel`; the two nodes say so. $\mathfrak z_j$, $\mathfrak S$ and $\mathfrak h_\pm$ are local to the node that introduces them.
