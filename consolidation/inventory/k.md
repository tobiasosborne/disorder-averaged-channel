# Inventory k: REPORT8 (Spectral cuts, disorder mixing and transport) with REVIEW8

Source files: theory/large_t/REPORT8.md (247 lines), theory/large_t/REVIEW8.md (200 lines). All line numbers refer to these files. Report section numbering: One page (lines 3-23), §1 layer cakes (25-39), §2 collective bound (41-45), §3 Fermi matrix elements (47-84), §4 interference (86-116), §5 time averaging (118-141), §6 F1-F4 (143-243). REVIEW8 sections: table (1-30), §1 (32-48) = report one page + §2, §2 (50-66) = §3, §3 (68-95) = §4, §4 (97-118) = §1, §5 (120-134) = §5, §6 (136-160) = F1-F2, §7 (162-170) = F3, §8 (172-183) = F4, §9 (185-198) novelty. "Proved input" = results of earlier reports (REPORT2/3/4/6) or literature; "Derived here" = new in REPORT8. Report states (line 245) that all new benchmark numbers are evaluations of displayed analytic upper bounds, no simulation.

## 1. Nodes

#### k-fermi-sea-twist
- Title: Collective spatial tail of a fixed Fermi sea
- Kind: bound
- Statement: Dimensionless energies, $\widetilde H=H/\sigma$, $h=J/\sigma$, $M=1/\sqrt{2\pi}$, $P=1_{H<\gamma}$ a deterministic cut, $o$ origin. For all $J,\sigma>0$ (Gaussian disorder, infinite lattice $\mathbb Z^2$) and all $u,r>0$:
  $\sum_{|x-o|_2\ge r}\mathbb E|P(x,o)|^2\le \dfrac{u}{1-e^{-u^2/2}}\dfrac{\sqrt{Mh/2}}{r}$. (eq. 1)
  Steps: $Q=e^{ik\cdot X}Pe^{-ik\cdot X}$, $N=\tau(P(1-Q))=\tau((1-P)Q)$; particle and hole measures each have mass $N$ and density $\le M$ (Wegner-type one-site averaging $\mathbb E\Im G_{ii}\le\pi M$), hence $N^2/M\le\tau((\widetilde H-\gamma/\sigma)(Q-P))$; potential drops out, hopping gives $2h\sum_j c_j(1-\cos k_j)$ with $c_j=\Re\tau(PS_j)\le1/\pi$; $N=\sum_x(1-\cos k\cdot x)\mathbb E|P(x,0)|^2$; so $N\le\sqrt{Mh/\pi}\,|k|_2$; average over $k\sim N(0,(u/r)^2 I_2)$ with $\mathbb E|k|_2=(u/r)\sqrt{\pi/2}$. Benchmark: $u=1.6$, $r=11$, expected squared Fermi column mass outside the radius-10 square is below 0.060 (referee value 0.05921620973...). The method works in other dimensions with the corresponding Gaussian radial mean.
- Source: REPORT8 One page lines 5-10; §2 steps 1-2, lines 41-45
- Label in the report: Derived here
- Depends on: one-site density bound (Wegner-type, own derivation, line 43); literature: none beyond lattice Fourier transform; REPORT8 does not depend on other nodes of this file.
- Referee: Correct as written (REVIEW8 table line 3; §1 lines 34-44). Separate repair for the one-page scope sentence (table line 9; lines 48): state "every disorder" as expectation over Gaussian disorder at every positive strength and that (4) is for $d\ge4$ (see k-fermi-element-bound). Referee adds a sharpness remark (lines 46): the clean half-filled lattice has a $1/r$ tail, but that is zero disorder and outside $J,\sigma>0$ (unbounded density of states), so no sharpness is established for positive $\sigma$; only the upper bound is proved.
- Checks: referee evaluated closed form at $u=1.6,r=11$: 0.05921620973... (analytic evaluation, REVIEW8 line 44). No simulation.
- Proof length: about 12 lines (§2) plus covariance trace set-up in the review.

#### k-fermi-element-bound
- Title: Individual Fermi-sea matrix elements, explicit constant
- Kind: bound
- Statement: Notation $G=(\widetilde H-z)^{-1}$, $z=E+i\eta$ dimensionless.
  (a) Proved input (3): $\mathbb E|G_{xo}|^2\le\dfrac{\pi^2M^2}{\eta}\dfrac{\kappa_*^2}{\sqrt{\kappa_*^2+\eta^2}}$ for any deterministic upper bound $\kappa_*$ on the normalized effective hopping $\kappa=|g|/\sqrt{\det Y^*Y}$ (two-endpoint formula, REPORT6 §3 (7)-(7a)).
  (b) Optimized axial multiplier: with $a=\lceil(d+1)/2\rceil$, $b=\lfloor(d+1)/2\rfloor$, $\kappa\le k=h/\sqrt{ab}$ ($<2h/d$ at every $d\ge1$); this is the minimal axial-multiplier norm.
  (c) Interior estimate: for $d\ge4$, $1\le l<d/2$: $\kappa\le L\min(1,(b_0/\eta)^2)$, $L=2h/(d-2l)$, $b_0=2h/l$.
  (d) For $d\ge4$ ($d=\|x-o\|_\infty$ the axial distance, $\Re$ of resolvent integral): $\mathbb E|P_{xo}|^2\le M^2k^2\,[5/2+\log(c/k)]^2$ with $c=b_0\sqrt{L/k}\ge k$. (eq. 4) Continuous optimum $l=d/3$; discrete optimum from the two adjacent integers keeps $c/k$ bounded, so $O(h^2/d^2)$. Benchmark: $d=11,l=4$: 0.01528; $d=100,l=33$: 0.000203. For any distance also $|P_{xo}|^2\le1/4$ ($\|P-I/2\|=1/2$). Expectation is over Gaussian disorder at every positive strength. Same estimates hold for higher-dimensional hypercubic lattices.
  Obstruction remark (§3.7, line 84): (4) integrates the amplitude over imaginary energy before squaring; no distance power improvement for the atomic sum, no summable central-band plateau bound; the middle-slab estimate tends to the trivial branch as $\eta\downarrow0$; summing $1/d$ over shells of size $8d$ gives no tail control; escape from a box includes continuous root mass, so a decaying bound on the exterior atomic sum alone would not suffice; weak-disorder metallic behaviour in 3D is a physical expectation only.
- Source: REPORT8 §3 steps 1-4 and 7, lines 49-70, 84; one page lines 5, 19
- Label in the report: mixed (step 1 Proved input from REPORT6; steps 2-4 Derived here)
- Depends on: REPORT6 §3 (7)-(7a) and REVIEW6 §1 (two-endpoint conditional spectral bound (3)); literature: scalar identity $\int_0^\infty\Re(s-E-i\eta)^{-1}d\eta=(\pi/2)\mathrm{sgn}(s-E)$; Schur test.
- Referee: Correct as written for §3.1 (table line 10, lines 52), §3.2-4 (table line 8, lines 54-58), §3.7 (table line 11, line 66). Correct with a stated repair for the one-page scope (table line 9): specify expectation over Gaussian disorder at every positive strength, and that (4) is stated for $d\ge4$ with the separate bound 1/4 at shorter distances.
- Checks: referee closed-form evaluations (line 58): 0.01527356836... at $(d,l)=(11,4)$; 0.000202874796... at $(100,33)$. No simulation.
- Proof length: about 22 lines

#### k-atomic-interval-bound
- Title: Atomic spectral mass of a landing in an interval
- Kind: bound
- Statement: Dimensionless energy, $I$ a bounded interval, $\Pi_I(x,o)=\mathbb E\sum_{E_i\in I}|P_{\{E_i\}}(x,o)|^2$ (sum over distinct energies). Then $\Pi_I(x,o)\le|I|\,k/2$ (eq. 5), with $k$ the optimized endpoint constant of k-fermi-element-bound for this pair. Proof: integrate $\eta\,\mathbb E|G_{xo}|^2/\pi$ over $I$, use (3) and $\pi M^2=1/2$, Abel limit; against the two spectral measures the integral tends to the atomic diagonal in $I$ (disjoint-pole argument of REPORT2 §7); deterministic endpoints have zero mass. A fixed deterministic energy carries zero expected atomic mass; a random selected eigenvalue has expected squared element at most the whole atomic sum $\Pi_{xo}$.
- Source: REPORT8 §3 step 5, lines 72-76
- Label in the report: Derived here
- Depends on: k-fermi-element-bound (eq 3, k); REPORT2 §7 (Abel identity/disjoint-pole argument for the atomic limit); REPORT6 §3 (7).
- Referee: Correct as written (table line 7; REVIEW8 §2 step 5, line 60). Referee: integrated bound is $\pi M^2k|I|=k|I|/2$; no pure-point assumption is needed.
- Checks: none numerical.
- Proof length: about 5 lines

#### k-plateau-one-over-d
- Title: Single-landing plateau without logarithm
- Kind: bound
- Statement: Let $e=5+12h$ (here $e$ is not Euler's number), $Q_0=4/(0.96\cdot12^{3/4})<1$. For $K\ge e$:
  $\Pi_{xo}\le e\,k+2(K-e)\,M\,Q_0^d/(1-Q_0)+2e^{-(K-4h)^2/2}$ (eq. 6),
  $d$ axial distance, $k$ as above (dimensionless energies; the Gaussian root-tail term needs $K>4h$). Choose $K=e+d$ to get $\Pi_{xo}=O_h(1/d)$. At the benchmark the certified choice $e=4$, $Q_0=0.854834$ also works (cavity walk sum starts at length $d$). With $K=12$, $d=100$: $\Pi_{xo}<0.03432$. Ingredients: (5) on the central interval of length $2e$; REPORT4 tail-band estimate (exterior mass at axial distance $\ge d$ at most $|I|MQ_0^d/(1-Q_0)$ for bounded intervals in either tail); Gaussian root spectral tail beyond $K$. No improvement of the distance power; no new benchmark plateau interval (benchmark escape interval stays $[1.10\cdot10^{-15},0.99999750]$ at $\sigma=2.309J$, restated from REPORT4).
- Source: REPORT8 §3 step 6, lines 78-82; one page lines 19
- Label in the report: Derived here, using proved inputs (the spatial high-energy input is from REPORT2/REPORT4)
- Depends on: k-atomic-interval-bound (eq 5); k-fermi-element-bound; REPORT2 §7 (cavity tail, $Q_0$, Gaussian root tail bound REPORT2 §3.6 per REVIEW8 line 64); REPORT4 §4 (tail-band estimate, $e=4$, $Q\le0.8548335$); REPORT6 (7b) (previous $O_h(\sqrt{\log d}/d)$ bound being improved).
- Referee: Correct as written (table line 7; REVIEW8 §2 step 6, lines 62-64). Referee: for the all-disorder choice REPORT2 §7 gives $Q_0=0.6462533743...$; $Q_0=0.854834$ safe at benchmark.
- Checks: referee evaluation at $d=100,e=4,K=12$: 0.03431245672... (<0.03432). Analytic only.
- Proof length: about 5 lines (plus cited cavity estimate)

#### k-cut-interference-bound
- Title: Interference across an energy cut, $\log T/T$
- Kind: bound
- Statement: Physical energies, $W=M/\sigma=1/(\sqrt{2\pi}\sigma)$. For every real observation projection $D$ (any rank, any volume, lattice included), a deterministic cut $\gamma$, and $T\ge W$, the expected absolute cross contribution (interference between the bands below and above the cut) in the Cesàro window average over $[0,T]$ satisfies
  $\mathbb E|\text{cross}|\le\dfrac{W}{2T}\,[2+\log(T/W)]$ (eq. 2).
  Ingredients: cross term $2\sum u_i(o)u_j(o)D_{ij}\sin(Tg)/(Tg)$, $g=a_i+b_j$; $D$ may be replaced by $D-I/2$ (norm 1/2); kernel $e^{-sg}e^{itg}$ factorises, modulus bounded by $\min(1/2,W/(2s))$ for every $s>0$ (AM-GM, one-site averaging); identity $\sin(Tg)/g=\int_0^Se^{-sg}\sin(Tg)ds+e^{-Sg}\int_0^T\cos(tg)dt$ (eq. 7), take $S=T$. Trivial bound 1/2 also at small $T$. Reflection argument (bipartite lattice, $S_xHS_x=-H(-V)$, $\gamma=0$): mean escape equals twice its lower-band part up to error (2). Benchmark: error below 0.000902 at $JT=1024$ (previously 0.01624, REPORT3 §8), below 0.000481 at $JT=2048$. Signed errors for complementary observation projections are opposite.
- Source: REPORT8 One page lines 12-17; §4 steps 1-2, lines 88-95
- Label in the report: Derived here
- Depends on: REPORT3 §8 (energy reflection argument; previous 0.01624 benchmark); one-site Wegner averaging (own).
- Referee: Correct as written (table lines 4, 5; REVIEW8 §3 steps 1-2, lines 70-80). Referee clarifies: for nonzero cuts reflection relates $\gamma$ to $-\gamma$; for arbitrary real projections the cut bound holds but reflection compares $D$ with $SDS$; absolute cross contribution at any time at most 1/2.
- Checks: referee closed forms: 0.0009016149993... ($JT=1024$), 0.0004800457679... ($JT=2048$) (line 78). Analytic only.
- Proof length: about 10 lines

#### k-cut-interference-rank
- Title: Pure $1/T$ cut-interference bound, rank dependence
- Kind: bound
- Statement: For a set projection $D$ of rank $m$ (finite site set), $\chi_D=2\,\mathbb E\sum_{i-,j+}|D_{ij}|^2/g$, $C_1=1$, and for $m\ge2$, $C_m=\min\{\sqrt m,\ 1+\sqrt e\log2+\log\sqrt{2m/\pi}\}$ ($\sqrt e=\exp(1/2)$ here Euler's number). Then $\chi_D\le mWC_m$ and $\mathbb E|\text{cross}|\le W\sqrt{mC_m}/T$ (eq. 8). Improves the REPORT3 dependence $m^{3/4}$ to $O(\sqrt{m\log(2m)})$. Proof: curvature of the smoothed occupation $f_\epsilon$ gives $\chi_D\le\pi^{-1}\int_0^\infty|\mathbb E\mathrm{Tr}G_D^2|d\eta$; Gaussian contour shift $v_i\mapsto v_i-i\alpha$ on all $m$ observed sites costs $e^{m\alpha^2/(2\sigma^2)}$; $|\mathbb E\mathrm{Tr}G_D^2|\le e^{m\alpha^2/(2\sigma^2)}m\pi W/(\eta+\alpha)$ and $\le m/\eta^2$; shift $\alpha=a=\sigma/\sqrt m$ on $[0,a]$, none on $[a,b]$, $b=1/(\pi W)$, last bound after; three integrals divided by $m\pi W$ give $\sqrt e\log2,\log(b/a),1$ ($b/a=\sqrt{2m/\pi}$). Benchmark $m=441$: $8.082/(JT)$; eq. (2) is stronger at both quoted windows.
- Source: REPORT8 §4 steps 3-5, lines 97-116; one page line 17
- Label in the report: Derived here (the $\sqrt m$ entry and $\chi_o\le W$ from REPORT3)
- Depends on: k-cut-interference-bound (setting); REPORT3 (24)-(25) ($\chi_o\le W$, $\chi_D\le m^{3/2}W$, first entry $\sqrt m$ in $C_m$); Cauchy-Schwarz across level pairs.
- Referee: Correct as written (table line 6; REVIEW8 §3 steps 3-5, lines 82-95). Referee: REPORT3 eq. (26) (finite-box plateau, $N-1$ cuts) is a different estimate and not inherited; applies to finite site-set projections or their complements.
- Checks: referee: $C_{441}=4.961537585...$, $JW\sqrt{mC_m}=8.081901823...$ (line 93). Analytic only.
- Proof length: about 15 lines

#### k-spectral-identities
- Title: Cesàro representation and commutator sum rules O1-O4
- Kind: formula
- Statement: Four single-operator results ($o=0$, $A$ adjacency, $V$ potential, $P_g$ the spectral cumulative).
  O1: $f(s)=f(a)+(s-a)f'(a)+\int_a^\infty f''(g)(s-g)_+dg+\int_{-\infty}^af''(g)(g-s)_+dg$, $(s-g)_+=\int_g^\infty1_{s>v}dv$; for $x\ne o$, $U_t(x,o)=it\int e^{-itg}P_g(x,o)dg$ (diagonal: subtract $1_{g>0}I$ inside, add $I$ outside); Cesàro average of the off-diagonal square has kernel $T^{-1}\int_0^Tt^2e^{-it(g-g')}dt$ (oscillation scale $1/T$, signed long tails; truncation to $|g-g'|<1/T$ needs an error bound, none given).
  O2: for a spectral projection $[V,P]=J[A,P]$, $\|[A,P]\|=\|(1-P)AP\|\le4$ so samplewise detuning-weighted squared column $\le16J^2$; $\|[A,f(H)]\|\le8\inf_c\|f-c\|_\infty$ for bounded $f$; in trace per site $\tau(|[A,P]|^2)=2\tau(PA(1-P)AP)\le2\min(\tau(PA^2),\tau((1-P)A^2))\le\tau(A^2)=4$, hence expected detuning-weighted squared column $\le4J^2$ (no distance factor for iid sites); and $\mathbb E\sum_{x,E}(V_x-V_o)^2|P_{\{E\}}(x,o)|^2\le8J^2$ (via $2J^2(\tau(A^2)-\Re\tau(AU_t^*AU_t))$, ergodic average, Fatou).
  O3: open box, coordinate $X_j$: $\|[X_j,f(H)]\|_{HS}\le\mathrm{Lip}(f)\|[X_j,H]\|_{HS}$; hence in infinite volume $\mathbb E\sum_xx_j^2|f(H)_{xo}|^2\le2J^2\mathrm{Lip}(f)^2$ (at most two axial bonds per site), including the negative-part hockey stick.
  O4: open finite box, $H(\theta)=e^{i\theta X_j}He^{-i\theta X_j}$ isospectral; with $v_j=i[H,X_j]$: $2\sum_{E_i<\gamma<E_k}|(v_j)_{ik}|^2/(E_k-E_i)=\mathrm{Tr}(P[X_j,[H,X_j]])$, the double commutator being $+J\times$ axial adjacency (positive axial f-sum). Torus flux is a different perturbation (can have curvature); the infinite-volume limit is not claimed (limiting weight at zero frequency).
- Source: REPORT8 §1 steps 2-5, lines 29-39
- Label in the report: Derived here (O1-O4)
- Depends on: spectral theorem; (literature layer-cake is separate, see §1.1 of report and caveats).
- Referee: Correct as written for each (table lines 15-18; REVIEW8 §4 lines 110-118). Note: referee says no small-gap truncation estimate follows from O1's $1/T$ scale (line 110); O4 correctly kept in finite volume.
- Checks: none numerical.
- Proof length: about 11 lines

#### k-current-moment-law
- Title: Second moment formula, ballistic bound, linear-moment criterion
- Kind: criterion
- Statement: Physical units. Define the positive joint spectral measure $C_j(dE,dE')=\tau(P(dE)v_jP(dE')v_j)$ of the current $v_j$ in the trace Hilbert space, and $\nu_j$ its pushforward under $\omega=E-E'$, total mass $2J^2$. Exact identity (9) for the Cesàro averaged population: $\sum_xx_j^2\bar p_T(x)=\int K_T(\omega)d\nu_j(\omega)$, $K_T(\omega)=2(1-\mathrm{sinc}(T\omega))/\omega^2$, $K_T(0)=T^2/3$ (any spectral type). Consequences: $K_T\le\min(T^2/3,4/\omega^2)$ gives mean-square Euclidean displacement $\le4J^2T^2/3$ and square/disc escape ($|x|_2\ge r$) $\le\min(1,4J^2T^2/(3r^2))$; half-plane $x_1\ge r>0$: $J^2T^2/(3r^2)$ (Cesàro, region fixed). Instantaneous moments $\le2J^2t^2$ per coordinate. Criterion: if $\nu_j([-s,s])\le D_js$ for all $s>0$ then $\sum_xx_j^2\bar p_T\le4D_jT/\sqrt3$ (a bound near zero suffices after adding bounded high-frequency part); conversely $K_T\ge19T^2/60$ on $|T\omega|\le1$, so an upper moment bound $A_jT$ implies $\nu_j([-1/T,1/T])\le60A_j/(19T)$. Limitation (§5.4): Wegner averaging controls each energy marginal only; bounded marginals permit joint mass on $E=E'$; finite-cut sum rule integrated over cut gives length $|E-E'|$ cancelling the inverse gap but does not bound a narrow gap strip; no finite $D_j$ at the benchmark; no claim of superdiffusion or of impossibility of another proof. In the certified range $\sigma/J\ge11.85$ the independent uniform spatial bound (REPORT4 §3) gives bounded moments.
- Source: REPORT8 §5 steps 1-4, lines 120-132
- Label in the report: Derived here (criterion and limitation); REPORT4 §3 proved input for the certified range
- Depends on: k-spectral-identities (O1 kernel and Duhamel); REPORT4 §3 (uniform tail for $\sigma/J\ge11.85$).
- Referee: Correct as written for (9) and the two-way criterion (table line 12; REVIEW8 §5 steps 1-3, lines 122-126). Correct with a stated repair for ballistic constants (table line 13; line 124): the constants containing 1/3 apply to Cesàro populations, and the bound at an individual time uses $2J^2t^2$ per coordinate; instantaneous moment divided by $t^2\to2J^2$ as $t\to0$, so the 1/3 cannot carry to all individual times in the window ("throughout the averaging window" at report line 128 must be read as Cesàro bounds for a region fixed during the window). Marginal limitation: Correct as written (table line 14; line 128).
- Checks: none numerical. Referee: $1-\mathrm{sinc}x\ge x^2/6-x^4/120$ for $|x|\le1$ gives 19/60.
- Proof length: about 13 lines

#### k-bond-small-gap
- Title: One-bond current small-gap estimate
- Kind: bound
- Statement: For one oriented bond $b=(x,y)$, $j_b=iJ(|x\rangle\langle y|-|y\rangle\langle x|)$, ordinary trace, $I$ of finite length, $P_I=1_I(H)$: $\mathbb E\,\mathrm{Tr}(P_Ij_bP_Ij_b)=2J^2\mathbb E\det(P_I|_{\{x,y\}})\le2\pi^2J^2W^2|I|^2$ (physical units, $W=M/\sigma$). Proof: midpoint, $\eta=|I|/2$, $P_I\le|I|\Im G$; two-site inverse $(\mathrm{diag}(u,v)-S)^{-1}$ with $B=\Im S>0$ independent of the two potentials; Schur pole $\xi$, $\Im\xi\ge\det B/B_{22}$; two flat integrations give $\pi^2$; two Gaussian densities cost $W^2$. Holds on the lattice at positive $\eta$. Strip corollary: restricting both energies to $[-K,K]$ and gap to $[-s,s]$, the one-bond strip mass is at most $18\pi^2J^2W^2s^2\lceil2K/s\rceil$ (linear in $s$ at fixed $K$). Caveat: the full current is a sum over all parallel bonds; its cross terms need Cauchy-Schwarz and cost an extra factor of the volume (number of bonds) after trace normalization; spatial correlation control and uniform energy-tail control are missing inputs for a transport estimate.
- Source: REPORT8 §5 steps 5-6, lines 134-141
- Label in the report: Derived here
- Depends on: k-current-moment-law (use of the current measure); REPORT-independent two-site Schur/Wegner-type averaging (own).
- Referee: Correct as written (table line 14; REVIEW8 §5 steps 4-6, lines 130-134).
- Checks: none numerical.
- Proof length: about 6 lines (bond) + 4 lines (strip)

#### k-entropy-bounds
- Title: Entropy of the averaged state: rate and envelope
- Kind: bound
- Statement: Physical units. $\rho_V(t)=U_V|o\rangle\langle o|U_V^*$, $B=\mathbb E\rho_V$, $D_x=|x\rangle\langle x|$, $C_x=\mathbb E[V_x\rho_V]$, finite box $\dot B=-i[-JA,B]-i\sum_x[D_x,C_x]$, hopping drops out of $\dot S=-\mathrm{Tr}\dot B\log B$. (i) Layer cake: $C_x=\int_0^\infty(A_{x,+,s}-A_{x,-,s})ds$, $A_{x,\pm,s}=\mathbb E[1_{\pm V_x>s}\rho_V]$, $0\le A\le B$, $\mathrm{Tr}A=p_s=\Pr(V_x>s)$; with Stottmeister $\|[A,\log B]\|_1\le h_2(p)$ ($h_2$ natural-log binary entropy), on $n$ sites $|\dot S|\le n\int_0^\infty h_2(p_s)ds$ (order $n\sigma$, finite, no infinite-volume limit). (ii) Local rate (10): for real constants $\alpha_x,c_x$: $|\dot S|\le2\sum_x\sqrt{\mathbb E[(V_x-\alpha_x)^2p_x^V]}\sqrt{\langle x|(L-c_x)B(L-c_x)|x\rangle}$, $p_x^V=(\rho_V)_{xx}$, $L=\log B$ on its support; optimal centers $\mathbb E[V_xp^V_x]/p_x$ and $(BL)_{xx}/p_x$; each $|\mathrm{Tr}D_x[A,L]|\le\min(h_2(p_s)/2,\,2\sqrt{A_{xx}\langle x|(L-c_x)B(L-c_x)|x\rangle})$. (iii) Global lattice rate: $\alpha_x=0,c_x=-S(B)$ gives $|\dot S|\le2(\sqrt{\sigma^2+4J^2}+4J)\sqrt{\mathrm{Tr}B(\log B+S(B))^2}$, using $(\mathbb E\|VU_V\delta_o\|^2)^{1/2}\le(\mathbb E\|H\delta_o\|^2)^{1/2}+4J$; on compact time intervals $|(U_V)_{xo}|\le\exp(4eJ|t|-|x-o|_1)$ ($e$ Euler), so $\mathrm{Tr}B^{1/2}<\infty$ locally uniformly; (10) holds a.e. in time on the lattice. (iv) Envelope (11): $S(B)\le2\log\coth(a/2)+2\sqrt2\,aJ|t|$, $a>0$; for $a=(1+J|t|)^{-1}$ at most $2\log(3+2J|t|)+2\sqrt2$ (all disorder). In the certified regime $\sigma/J\ge11.85$, with $U_0,\beta=-\frac12\log q>0$ from REPORT4 (6): $\mathbb E_{\rm landing}|x-o|_1\le2U_0/(e^\beta-1)$ uniformly in time, so (11) holds with last term replaced by $2aU_0/(e^\beta-1)$, hence a time-uniform entropy bound. No entropy growth law, saturation time, monotone growth or log-time asymptotics follow; REPORT5's law concerns populations in windows in a strong-disorder limit.
- Source: REPORT8 One page line 21; §6 F1 steps 1-4, lines 145-172
- Label in the report: Derived here (finite-dimensional layer cake and Stottmeister inequality are external inputs)
- Depends on: k-current-moment-law (instantaneous moment $\sum|x-o|_1p_x\le2\sqrt2J|t|$); REPORT4 (6), §§2-3 ($q<1$ for $\sigma/J\ge11.85$, tail $\sup_tP_{d-1}(t)\le U_0e^{-\beta d}$); literature: Stottmeister sharp commutator bound (via supplied note LIT_hockey_stick.md), finite-dimensional noncommutative layer cake (Cheng-Liu, reported through Cheng-Gour-Lami-Liu and Frenkel).
- Referee: F1.1: Correct with a stated repair (table line 19; lines 100-108, 138): state positive-definiteness hypothesis for the logarithm or restrict to the support (regularize $B+\epsilon I$, divide by $\mathrm{Tr}(B+\epsilon I)$, $\epsilon\downarrow0$), and identify the finite-dimensional layer cake as the external input. The cited literature scope: Unproved (table line 20; lines 99-101): the note leaves original kernel and unbounded-log domain hypotheses and general hockey-stick conventions unchecked. F1.1-3 entropy reduction, (10), global rate: Correct as written (table line 21; lines 138-150). F1.4 and (11): Correct as written (table line 22; line 152). Referee also gives an independent derivation of the Stottmeister inequality from the finite-dimensional layer cake (lines 101-106) and a sharpness example (lines 108).
- Checks: none numerical.
- Proof length: about 25 lines

#### k-shapefree-retention
- Title: Optimized (shape-free) retention and its return cap
- Kind: bound
- Statement: For a trace-class state $B$ with eigenvalues $\lambda_i$ descending and integer $m\ge1$: $K_m(B)=\sup_{\mathrm{rank}D=m}\mathrm{Tr}DB=\sum_{i\le m}\lambda_i=\inf_{\gamma\ge0}\{\mathrm{Tr}(B-\gamma I)_++m\gamma\}$; every $m$-site box has escape at least $1-K_m$ (includes coherent superpositions across the lattice). (ii) For the Cesàro state $\bar B_T$, mean-state Hilbert-Schmidt convergence to $B_*=\mathbb E\sum_EP_E|o\rangle\langle o|P_E$ (continuous root mass can be lost in this norm); $K_m(\bar B_T)\to K_m(B_*)$ by the $\sqrt m$-Lipschitz bound; also hockey sticks at $\gamma>0$ (optimizer rank $\le1/\gamma$). Eigenvalues of $B_*$ need off-diagonal ensemble data beyond $\Pi_{xo}$. (iii) For an optimizing projection $D$ commuting with $B$: $|\mathrm{Tr}D\dot B|\le2(\sqrt{\sigma^2+4J^2}+4J)\sqrt{k(1-k)}$, $k=\mathrm{Tr}DB$ (here $k$ is not the endpoint constant); a.e. slope bound for $K_m$ (ties: each active slope), also for the positive-threshold hockey stick. Short-time only; no plateau spectrum or log-time law. (iv) Return bound: $\mathrm{Tr}\bar B_T^2\le\frac2{T^2}\int_0^T(T-t)p_t(o)dt$, $\mathrm{Tr}B_*^2\le\Pi_{oo}$, so $K_m(B_*)\le\min(1,\sqrt{m\Pi_{oo}})$, $\mathrm{Tr}(B_*-\gamma I)_+\le\Pi_{oo}/(4\gamma)$. Benchmark (using the reviewed return cap 0.490328 of REPORT4): limiting Cesàro retention below 0.70024 for an optimal one-dimensional subspace and below 0.99029 for a two-dimensional one; no improvement at $m=441$. A shape-free upper bound on retention does not give an upper bound on escape from a prescribed box (direction of inequality).
- Source: REPORT8 §6 F2 steps 1-4, lines 174-201
- Label in the report: Derived here (return cap 0.490328 reused from REPORT4)
- Depends on: k-entropy-bounds (global energy bound used in the slope, F1.3); REPORT4 §6 (return cap 0.490328); Ky Fan maximum principle (literature, variational); Hilbert-Schmidt mean ergodic theorem.
- Referee: Correct as written (table lines 23, 24; REVIEW8 §6 F2 lines 154-160).
- Checks: referee square roots: 0.7002342465... and 0.9902807683... (below 0.70024, 0.99029); rank 441 caps at one (line 160). Analytic only.
- Proof length: about 20 lines

#### k-weak-tail-obstruction
- Title: Scalar weak-tail recursion cannot beat $e\sqrt{2/\pi}$
- Kind: obstruction
- Statement: Dimensionless units. A pivot conditional on its depleted shift satisfies $\Pr\{h/|v-z|>t\mid z\}\le\min(1,a/t)$, $a=2Mh$. Fractional moment: $\int st^{s-1}\ldots=a^s/(1-s)$ for $0<s<1$; if $a<e^{-1}$ optimum $s=1-1/\log(1/a)$ gives $e\,a\log(1/a)$; the true centered Gaussian pivot has the same leading coefficient since density at the pole is $M$. The envelope is the exact law of $ae^Y$, $Y$ exponential with mean one; by successive quantile couplings the product of $d$ pivots with this conditional tail is dominated by a product of independent such factors $W_j$. For $a<1$: $\Pr\{\prod_{j=1}^dW_j>1\}=a^d\sum_{k=0}^{d-1}\frac{(d\log(1/a))^k}{k!}$ (eq. 12). At fixed $d$, dividing by $h^d\log^{d-1}(1/h)$ and letting $h\to0$ gives coefficient $(2M)^dd^{d-1}/(d-1)!$, whose $d$-th root tends to $2Me=e\sqrt{2/\pi}$, i.e. excess factor $e/2$ over $4M=\sqrt{8/\pi}$. Scope: the obstruction concerns scalar product comparison under just the weak-tail hypotheses (a putative scalar recursion with that filtration, not independence of actual Schur pivots); the $4M$ is the ordered-limit ($h\downarrow0$ at fixed $d$, then $d\to\infty$) axial/square-escape coefficient of REPORT2 (13)-(14) ($C_d^{1/d}\to4M$). Missing information: joint constraint on successive pivots and normalized eigenfunction weights (return/endpoint normalization constraints of the bridge volume; interference of alternative lattice paths). No improvement of the threshold 11.85; an ordered-limit coefficient would need fixed-disorder remainder and path-count control.
- Source: REPORT8 One page lines 21, 23; §6 F3, lines 203-218
- Label in the report: Derived here (obstruction); sharp coefficient and 11.85 are Proved input
- Depends on: REPORT2 (13)-(14) (ordered-limit coefficient $4C_d$, $C_d^{1/d}\to4M$); REPORT4 §§1-3 (threshold 11.85 by contraction argument); REPORT7 §4 and REVIEW7 §3 (multiple monotone paths for non-axial landings, per the referee only).
- Referee: Correct as written for F3.1-2 (table line 25; lines 164-166). Correct with a stated repair for scope (table line 26; lines 168-170): the obstruction applies to the indicated scalar product comparison under just the weak-tail hypotheses, and the $4M$ comparison is to the ordered axial or square-escape limit; the same coefficient must not be attributed to arbitrary geometries or sums over many shortest paths; the summary's "missing information" should have this scope; it does not bound the actual Gaussian plateau below, nor every proof that uses a weak-tail inequality. Referee also notes the Gaussian does not attain the Pareto envelope at all heights (line 164).
- Checks: none numerical (exact formula).
- Proof length: about 14 lines

#### k-corner-response
- Title: Plateau as corner of the Fermi energy; Gaussian response decay
- Kind: formula
- Statement: (a) Finite open box, real normalized eigenvectors $u_i$, $F_\gamma=\sum_i\min(E_i-\gamma,0)$, $n_x=(P_\gamma)_{xx}$, $a^x_{ij}=u_i(x)u_j(x)$: $-\partial_{V_y}n_x=\chi_{xy}(\gamma)+\pi_{xy}(\gamma)$, $\chi_{xy}=2\sum_{E_i<\gamma<E_j}\frac{a^x_{ij}a^y_{ij}}{E_j-E_i}$, $\pi_{xy}=\sum_i\delta(\gamma-E_i)|u_i(x)u_i(y)|^2$ (eq. 13; as distributions in $\gamma$; simplicity a.s.). Both matrices positive semidefinite as quadratic forms in the measure sense; $\chi_{xy}$ need not have a sign pointwise. Gaussian integration by parts: $\mathbb E(\chi_{xy}+\pi_{xy})=-\sigma^{-2}\mathbb E[V_yn_x]$.
  (b) Checks/limitation: $\int\pi_{xy}d\gamma=\sum_E|P_E(x,y)|^2$ and $\int\chi_{xy}d\gamma=\delta_{xy}-\int\pi_{xy}d\gamma$ sample by sample; integrated Gaussian right side is exactly $\delta_{xy}$; $\sum_y|\sigma^{-2}\mathbb E[V_yn_x]|^2\le\mathrm{Var}(n_x)/\sigma^2\le1/(4\sigma^2)$ at each cut (holds directly on the infinite lattice). The finite-box corner decomposition need not commute with the thermodynamic limit (levels may feed continuous spectrum).
  (c) For $x\ne y$: $|\sigma^{-2}\mathbb E[V_yn_x(\gamma)]|\le2M\sqrt e\,k/\sigma$ (eq. 14; $e$ Euler, $k$ the optimized endpoint constant of k-fermi-element-bound for this pair); gives algebraic decay and square-summability; absolute summability or exponential decay at all disorders not established; cancellation between atomic intensity and smooth response means no bound on the atomic corner term alone; no new benchmark escape interval.
- Source: REPORT8 §6 F4 steps 1-3, lines 220-243
- Label in the report: Derived here
- Depends on: k-fermi-element-bound (eq 3, k); REPORT6 §3 (unshifted two-endpoint estimate); REPORT3 (source curvature and nonnegative corner contributions per REVIEW8 line 195); Gaussian integration by parts.
- Referee: Correct as written for (13), Gaussian response, checks and square summability (table line 27; lines 174-181); (14) Correct as written (table line 28; line 183).
- Checks: none numerical (integrated identities checked algebraically by the referee).
- Proof length: about 12 lines (F4.1-2) + 5 lines (F4.3)

#### k-two-pivot-conjecture
- Title: Two-pivot tail inequality proposal and odds
- Kind: conjecture
- Statement: Proposal (not a theorem): attempt a two-successive-pivot tail inequality retaining the ratio of the two induced column norms, tested first analytically on the embedded axial path with its full depleted resolvent. A targeted result would be a strict improvement over the independent weak-tail upper envelope on a set of logarithmic pivot heights of positive area. Stated odds: about one in three for a volume-uniform strict gain; below one in ten for obtaining the sharp iterated-limit coefficient and an improved finite-disorder threshold together (the latter requires control of all lattice paths at fixed disorder). Report closes with a question to the owner (lines 247).
- Source: REPORT8 One page line 23; line 247
- Label in the report: Conjecture
- Depends on: k-weak-tail-obstruction.
- Referee: Unproved (table line 30; lines 170): the gain requires a new joint pivot estimate, probabilities are judgments; referee adds that a strict gain for an isolated pair on a set of positive logarithmic area would not by itself be a localization theorem (needs quantitative gain surviving iteration with actual conditioning, normalized eigenfunction weights and the path sum).
- Checks: none.
- Proof length: 0 (no proof)

## 2. Notation

Energy units: §1-3 and F3-F4 use dimensionless energies (divided by $\sigma$; $\widetilde H=H/\sigma$, $h=J/\sigma$); §4 and §5 and F1-F2 use physical energies (with $W=M/\sigma$). Mixing is signalled in the text ("dimensionless" or "physical") but not always explicitly.

| Symbol | Meaning in this report | Where defined | Units | Clash/note |
|---|---|---|---|---|
| $\widetilde H=H/\sigma$ | rescaled Hamiltonian | line 5 | dimensionless | not in global list; $H_1$ in REVIEW8 |
| $h=J/\sigma$ | hopping/disorder ratio | line 5 | dimensionless | matches global |
| $M=1/\sqrt{2\pi}$ | Gaussian density at 0 | line 5 | dimensionless | matches; in §6 F3 $M$ is the same; $M_I$ (REVIEW8 line 130) is a 2x2 compression |
| $W=M/\sigma=1/(\sqrt{2\pi}\sigma)$ | density bound | §4 step 1, line 87 (also line 12) | physical | matches global |
| $P=1_{H<\gamma}$ | Fermi-sea (cut) projection at deterministic energy $\gamma$ | line 5 | -- | global uses $P_E$ for eigenprojections; here $P_g$, $P_I=1_I(H)$, $P_{\{E\}}$ also appear; $P_R(t)$ (escape) not used |
| $d=\|x-o\|_\infty$ | sup-norm distance (axial distance in §3) | line 5 | lattice | matches; $R=d-1$ not used; in the benchmark $d=11$ <-> radius 10 |
| $\gamma$ | cut (Fermi) energy | line 5 | physical in §4, $E_0=\gamma/\sigma$ dimensionless in §3 | not in global list |
| $\tau(C)=\mathbb E C(o,o)$ | trace per site | line 31 | -- | clash: global $\tau=\log(JT)/\ell$ |
| $k$ | (i) momentum vector in §2 (also $|k|_2$); (ii) optimized endpoint constant $h/\sqrt{ab}$ in §3; (iii) $\mathrm{Tr}DB$ in F2; (iv) summation index | lines 43-45, 56, 188, 98 | dimensionless | three-fold clash inside the report; global notation has $k_d$ as strong-disorder prefactor (different) |
| $e$ | (i) $5+12h$ central cutoff in (6); (ii) Euler's number elsewhere ($\sqrt e$, $e\sqrt{2/\pi}$, $e^{\beta}$, $4eJ|t|$) | lines 78, 105, 172, 166, 214 | dimensionless | internal clash |
| $a$ | (i) $\lceil(d+1)/2\rceil$ (§3); (ii) $\sigma/\sqrt m$ (§4.5); (iii) $2Mh$ (F3); (iv) decay rate in (11); (v) $a_i=\gamma-E_i$ (§4.1); (vi) anchor in O1 | lines 29, 56, 114, 209, 170, 88 | various | global $a=Jt$ is not used; strong internal clash |
| $b$ | $\lfloor(d+1)/2\rfloor$ (§3); $1/(\pi W)$ (§4.5); $b_j$ (§4.1); $b_0=2h/l$; $b=(x,y)$ bond | lines 56, 114, 88, 63, 134 | -- | internal clash |
| $Q$ | twisted projection $e^{ik\cdot X}Pe^{-ik\cdot X}$ (§2); $Q_0$ contraction constant (§3.6) | lines 43, 78 | -- | global $Q_d$ is half-plane population (different) |
| $N$ | $\tau(P(1-Q))$ (§2) | line 43 | -- | in REVIEW8 line 82 "$N-1$ cuts" refers to REPORT3 matrix size |
| $\Pi_{xo}$, $\Pi_I(x,o)$ | atomic plateau (full / interval) | lines 72-76 | -- | matches global ($\Pi_{xo}$) |
| $D$ | real observation projection (§4); $D_x=|x\rangle\langle x|$ (F1) | lines 12, 88, 147 | -- | no global symbol |
| $m$ | rank of observation projection, number of observation sites | line 17, 98 | -- | |
| $C_m$ | rank constant in (8) | line 100 | -- | clash: global $C_d$ strong-disorder coefficient; also $C_j(dE,dE')$ current measure, $C_x=\mathbb E[V_x\rho_V]$ |
| $G=(\widetilde H-z)^{-1}$ | resolvent | line 49 | dimensionless; $G_D=D(H-\gamma-i\eta)^{-1}D$ physical in §4 | global $G(z)=(H-z)^{-1}$ physical; deviation |
| $\eta$ | imaginary energy | line 49 | dimensionless (§3), physical in §4.4-5 | matches global |
| $\chi_D$, $\chi_{xy}$ | cut susceptibility (§4); corner response matrix (F4) | lines 98, 225 | physical / dimensionless | same letter, two objects |
| $\nu_j$, $K_T$ | current-measure pushforward, kernel | lines 120-124 | physical | |
| $T$ | length of averaging window | line 12 | physical time | matches global; $\bar p_T$ = Cesàro average of populations (matches global $\bar p_T$) |
| $U_t=e^{-itH}$, $\rho_V(t)$, $B=\mathbb E\rho_V(t)$, $B_*$, $\bar B_T$ | propagator, quenched state, averaged state, plateau state, Cesàro state | lines 35, 147, 185 | -- | global has $p_t(x)$ for populations; $B_{xx}=p_t(x)$; $\rho$ here is a density matrix, global $\rho$ is Gaussian density |
| $S$, $S(B)$, $S_j$ | entropy; also shift $S_j$ (unit translation); $S$ upper limit in (7); $S_z$ residual matrix; $S_x=(-1)^{x_1+x_2}$ (REVIEW8) | lines 31, 93, 150 | -- | heavy clash |
| $K$ | energy cutoff in (6) and strip; $K_m$ Ky Fan; $K_T$ kernel | lines 79, 141, 177, 123 | -- | |
| $h_2$ | binary entropy in natural logs | line 27 | -- | |
| $\sigma_0$ | state in referee's derivation | REVIEW8 line 101 | -- | clash with $\sigma$ |
| $X_j$, $v_j$, $A$ | coordinate operator, current $i[H,X_j]$, adjacency | lines 31-39 | -- | $A$ also denotes $A_{x,\pm,s}\le B$ in F1 (clash) |
| $F$ | spatial multiplier (§3.1); $F_\gamma$ sum of unoccupied energies (F4); $F(s)=\nu_j([-s,s])$ (REVIEW8) | lines 54, 222 | -- | global $F(z)$ is Brownian bridge range distribution |
| $\ell$, $\rho$, $V_d$, $k_d$ | not used by REPORT8 | -- | -- | $C_d$, $k_d$, $V_d(\tau)$, $F(z)$ of the global notation are only cited indirectly via $4M$ and $4C_d$ |
| Benchmark | $\sigma=2.309J$ in the one-page text; "radius-10 square" = $d\ge11$ | lines 10, 19 | -- | $R=10$ = global benchmark |

## 3. Definitions

- Fixed deterministic Fermi cut: $P=1_{H<\gamma}$ for fixed $\gamma$; almost surely carries no local atom (Wegner/one-site averaging), so assigning the cut to either side is immaterial (REVIEW8 line 36, 72).
- Trace per site: $\tau(C)=\mathbb E\,C(o,o)$ on bounded covariant random operators; a normalized trace (REVIEW8 line 34); extended to spectral first moments.
- Trace Hilbert space ("trace $L^2$"): Hilbert-Schmidt per site with left and right spectral actions; conjugation by $U_t$ is a strongly continuous unitary group (lines 120, 35).
- Joint spectral measure of the current: $C_j(dE,dE')=\tau(P(dE)v_jP(dE')v_j)$; $\nu_j$ its pushforward under $E-E'$; mass $2J^2$ (line 120).
- Interference/cross contribution across the cut: the window-averaged cross term between the bands below and above $\gamma$ of the population of observation projection $D$ (line 88).
- Cut susceptibility: $\chi_D=2\mathbb E\sum_{i-,j+}|D_{ij}|^2/g$ with $g=E_j-E_i$ across the cut (line 98).
- Atomic plateau of an interval: $\Pi_I(x,o)=\mathbb E\sum_{E_i\in I}|P_{\{E_i\}}(x,o)|^2$, sum over distinct energies (line 74).
- Normalized effective hopping $\kappa=|g|/\sqrt{\det Y^*Y}$ and its deterministic bound $k$ (lines 54-56).
- Ky Fan retention $K_m(B)=\sup_{\mathrm{rank}\,D=m}\mathrm{Tr}DB$; plateau state $B_*=\mathbb E\sum_EP_E|o\rangle\langle o|P_E$; Cesàro state $\bar B_T$ (lines 176-186).
- Weak-tail envelope: law with $\Pr\{>t\}=\min(1,a/t)$, equal to $ae^Y$, $Y$ Exp(1) (line 211).
- Corner measure $\pi_{xy}$ and susceptibility matrix $\chi_{xy}$ of the Fermi energy (line 226).
- $d$-distance conventions: $d=\|x-o\|_\infty$; $d$ in (4) is an axial distance; "radius-10 square" exterior means $|x|_\infty\ge11$.

## 4. Literature cited

| Reference as cited | What is used | Read or from memory/notes |
|---|---|---|
| Stottmeister, sharp $\|[A,\log B]\|_1\le h_2(p)$ for $0\le A\le B$, $\mathrm{Tr}A=p$, $\mathrm{Tr}B=1$ | entropy commutator (F1.1) | From the supplied note LIT_hockey_stick.md §4; referee says original hypotheses (kernel convention of $\log B$, unbounded domain) cannot be certified from the note; referee gave an independent finite-dimensional derivation (REVIEW8 lines 101-106) |
| Cheng-Liu / Cheng-Gour-Lami-Liu / Frenkel (noncommutative layer cake, $D\log[S](T)=\int_0^\infty1_{T-uS>0}du$) | finite-dimensional layer cake | From the note (LIT_hockey_stick.md §§1-2), not independently checked (REVIEW8 line 99) |
| Hirche-Tomamichel (hockey-stick divergences integrated against curvature) | contextual attribution only; REPORT8 uses no HT or Frenkel identity beyond attribution (REVIEW8 line 99) | From the note |
| Local reports REPORT2 §7, §3.6; REPORT3 §8, (24)-(26); REPORT4 §§1-6; REPORT5; REPORT6 §3 (7)-(7b); REPORT7 §4 | see node dependencies | Internal project results (reviewed, with REVIEW2-REVIEW7) |
| Wegner/Minami-type one-site averaging | density bound $\mathbb E\Im G_{ii}\le\pi M$ and determinant bound | Own derivation in the report; "established mechanisms" per REVIEW8 line 192 |
| Ky Fan maximum principle, Schur test, Hilbert-Schmidt mean ergodic theorem | standard tools | Standard, not cited with references |

## 5. Corrections and caveats

Referee corrections and repairs (REVIEW8):
1. One-page scope of the projection estimate (table line 9; line 48): "every disorder" must mean expectation over Gaussian disorder at every positive strength; explicit (4) is for $d\ge4$, with the separate bound 1/4 for shorter distances. (Original: "At every deterministic cut and every disorder, $\mathbb E|P(x,o)|^2=O(h^2/d^2)$".)
2. §5.2 ballistic constants (table line 13; line 124): constants with 1/3 are for Cesàro populations; individual times use $2J^2t^2$ per coordinate; "throughout the averaging window" (report line 128) is misleading. Original: "These statements hold throughout the averaging window with its region held fixed."
3. §1.1 / F1.1 (table line 19): state the positive-definite hypothesis for $\log B$ (or restrict to support) and name the finite-dimensional layer cake as the external input.
4. F3 scope (table line 26; line 168): obstruction applies to the scalar product comparison under the weak-tail hypotheses; the $4M$ comparison is to the ordered axial/square-escape limit; the "missing information" summary should be read with this scope; not a lower bound on the true plateau; the coefficient is not to be transferred to arbitrary geometries or multi-path sums.
5. Literature scope (table line 20): Unproved: original kernel and unbounded-log domain hypotheses for Stottmeister not checked; hockey-stick conventions unchecked. Referee notes that raw trace-positive-part reciprocity needs a trace correction (line 99).
6. Two-pivot proposal and odds: Unproved (table line 30).
7. Typographic: REVIEW8 line 88 contains "qquad" typo (cosmetic).

Caveats stated by the report itself:
- Fermi estimates are for a fixed deterministic cut and the single-cut projection; they give no new plateau interval; the benchmark escape interval is still $[1.10\cdot10^{-15},0.99999750]$ at $\sigma=2.309J$ (from REPORT4).
- Squaring a single-cut amplitude keeps same-side interference; removing it changes the observable (line 10).
- (2) and (8) are bounds on the error of an energy-band decomposition at the actual disorder (no spatial truncation); (8) applies to finite site-set projections or complements.
- No improvement of the plateau distance power; no summable central-band plateau bound; no all-disorder diffusive moment estimate; the missing input is a low-frequency condition on the current measure (§5.3-4); no finite $D_j$ at the benchmark; no superdiffusion claim.
- Escape from a box includes continuous root mass; bounds on the exterior atomic sum alone do not suffice (lines 84, 66).
- The commutator steps do not distinguish 2D from 3D; metallic behaviour in 3D is a physical expectation, not a theorem here.
- O4 is a finite-volume identity; torus flux is a different perturbation; infinite-volume zero-frequency version not established.
- Entropy: only upper bounds; no growth law or saturation time; the local-rate inequality is not a growth law; the all-disorder envelope is logarithmic; bounded entropy only for $\sigma/J\ge11.85$ (and the finite-box rate bound $n\int h_2$ has no infinite-volume limit).
- F2: shape-free retention bounds are upper bounds on retention (lower bounds on escape); continuous root mass can be lost in the HS limit; derivative bounds control short-time change only.
- F3: sharp coefficient is for ordered limits ($h\downarrow0$, then $d\to\infty$); no improvement of 11.85.
- F4: finite-box corner decomposition need not commute with the thermodynamic limit; decay (14) is algebraic only; no absolute summability established.
- All new benchmark numbers are evaluations of displayed analytic upper bounds; no disorder simulation (line 245; REVIEW8 line 200).
- Odds stated at lines 23 are the author's judgment, not results.

Report/review consistency notes: no direct contradiction found. Points to watch for later consolidation: (a) report one-page line 5 is stronger than the body (needs $d\ge4$); (b) §5.2 phrase "throughout the averaging window"; (c) the use of "k" and "e" with different meanings; (d) the report's item "(6) improves REPORT6 (7b)" is confirmed by the referee (line 64); (e) REVIEW8 labels the obstruction scope narrower than the report one-page sentence at line 21.

## 6. One paragraph

REPORT8 looks at the disorder-averaged particle on the Gaussian square lattice through the Fermi sea (a spectral cut) rather than through eigenfunctions. It proves explicit decay bounds for a fixed Fermi sea, a $\log T/T$ and a pure $1/T$ bound on the interference between the two sides of an energy cut (making "lower band only" escape accurate to below 0.001 at the benchmark), and a plateau bound for a single landing without a logarithm. It gives exact formulas for the second moment of the averaged population, a one-bond small-gap estimate, entropy and optimized-retention bounds, and an exact obstruction showing scalar weak-tail estimates cannot reach the sharp strong-disorder coefficient. It finishes with a Gaussian-response identity for the Fermi energy. No new plateau interval or transport theorem results; one proposal remains a conjecture.
