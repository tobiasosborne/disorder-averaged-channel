# An inverse-square local plateau test by descent in height

29 December 2026. Working proof, unrefereed. This strengthens the local power in [Campaign 6 HALL Theorem 7D](../../campaign6/synthesis/HALL.md). The argument uses a weighted version of the filter in [CHANNEL Lemma 3](../proofs/CHANNEL.md#lemma-3-uniform-filter-and-separated-energy-costs) and pairs two solutions as in [Two homogeneous solutions](two-solutions.md). Both arguments are given below. The recorded inputs are [REVIEW58 A1, me-spectral, and A13, mt-gaplaw](../../REVIEW58.md) with the [pending audit](../../../../consolidation/audit/PENDING5.md). A13 identifies the individual-time plateau. The finite-square implication of Theorem 1 needs only A1. Interpretation in terms of local exponential decay also uses [HALL Theorems 6–7](../proofs/HALL.md), which are drafts.

**Update.** The [one-interval argument](second-moment.md) removes the logarithmic loss and gives the second-moment equivalence. It uses the two deterministic estimates proved below in steps 1 and 4.

## Result

Take $K=-A_\phi+\operatorname{diag}q$ on the infinite plane with $\phi=2\pi/3$ and independent real $q_x\sim N(0,1/25)$. Write $B_r=\{x:|x|_\infty\le r\}$, $P_J=\mathbf1_J(K)$ and
$$
 D_d(J)=\mathbb E\langle \delta_o,P_J\delta_o\rangle
           -\mathbb E\sum_{x\in B_d}\sum_{a\in J}|P_{\{a\}}(x,o)|^2 .
$$
This is a nonnegative measure with the full continuous mass included. For real $E$, let $p_N(E)$ be the probability that a unit vector on $B_{4N}$ solves $(K-E)f=0$ on $B_{4N-1}$ with core norm on $B_N$ greater than $1/(1024N)$.

**Theorem 1 (derived here, unrefereed).** Fix *any* real $E$ and integer $R\ge2^{128}$. Put
$$
 \ell=\lceil\log_2 R\rceil,\quad d=\lfloor R/3\rfloor,\quad
 N=2^{136}\ell^{10} R,\qquad I=[E-1/R,E+1/R].
$$
Then
$$
 D_d(I)\le\frac{2^{-800}}{R^2\ell^{30}}
              \quad\Longrightarrow\quad p_N(E)<10^{-8}.             \tag{1}
$$

In particular at every point where the finite tests keep failing, **every** large radius has a local inverse-square lower bound up to the stated logarithm. No neighbourhood of such a point has a plateau upper bound of order $R^{-q}$ with $q>2$. This includes possible exceptional points with zero Hall change. The earlier threshold in Theorem 7D was of order $R^{-3}$ up to logarithms. The present constants are small, and (1) does not give a logarithm-free endpoint.

**Idea.** Use the actual plateau measure to bound resolvent blocks, averaged over a small auxiliary energy interval, at several positive imaginary heights. At the largest height the bound is already small on the scale of the separation. A local solution at any smaller height is close, on a changing layer, to a global vector of small spectral energy. Apply this to both solutions in a current crossing the layer. The resulting bound improves the estimate at the next height. The height falls fast enough to reach the real finite-square test with only a power of the logarithm in the spatial enlargement.

## Proof of Theorem 1

⟨1⟩1. **Weighted filters.** Write $W=5/\sqrt{2\pi}<2$. For any bounded complex Borel function $g$ and integer $d\ge1$,
$$
 \mathbb E\|\chi_{B_{3d}^c}g(K)\delta_o\|^2
             \le17\int |g(t)|^2 D_d(dt) .                            \tag{2}
$$

⟨2⟩1. On a field use the labels $(y,a)$ of sites and distinct atoms, with the rectangular matrix $Y_{x,(y,a)}=P_{\{a\}}(x,y)$. It is a contraction since $YY^*=P_{\rm pp}$. Use $M_g$ for multiplication by $g(a)$, so $Y M_g Y^*=g(K)P_{\rm pp}$. The atoms form a measurable list, for example by enumerating the quantiles at all rational probability levels of a probability mixture of the site spectral measures with strictly positive summable weights, retaining each positive singleton mass once. Spectral entries at moving endpoints are Borel by approximation on rational intervals. No covariant ordering is required because the products below sum over the labels. Covariance of their plane kernels implies equality of expected squared root row and column norms by translation and summation over displacements.

⟨2⟩2. Let $Y'$ multiply entries of $Y$ by $l(x-y)$, where
$$
 l(x)=\prod_{i=1}^2\left[d^{-1}
            \sum_{j=0}^{d-1}\mathbf1_{[-d,2d-1]}(x_i+j)\right] .
$$
This is one on $B_d$, lies in $[0,1]$ and vanishes outside $B_{2d}$. In one coordinate the Fourier series is the product of two interval sums, of lengths $3d,d$, up to conjugation and division by $d$. Its normalised Haar $L^1$ norm is at most $\sqrt3$ by Cauchy–Schwarz and Parseval. The product in two coordinates therefore has norm at most three. Fourier inversion writes the multiplier as an integral of unitary diagonal multiplications on both sides, giving $\|Y'\|\le3$. The sharp truncation $Y''$ obtained with $\mathbf1_{B_d}(x-y)$ is also bounded by its finite Fourier series.

⟨2⟩3. Put $S=\int |g|^2 D_d$ restricted to the atomic contribution, that is, the expectation of the sum of $|g(a)|^2 |P_{\{a\}}(x,o)|^2$ over atoms and $x\notin B_d$. In
$$
 Y M_g Y^*=(Y-Y')M_g Y^*+Y'M_g(Y-Y'')^*+Y'M_g(Y'')^*
$$
the first term has mean squared root row norm at most $S$ by the contraction and Hermitian symmetry of each projection. This also bounds its mean squared root column norm. The second root column costs at most $9S$ in mean square by the bound on $Y'$. The last matrix has range at most $3d$ in displacement. In the Hilbert space of random square-summable vectors the atomic tail thus has norm at most $4\sqrt S$. The continuous term costs at most $\sqrt{\int |g|^2 D_d-S}$ by spectral calculus and the definition of $D_d$. Cauchy–Schwarz gives (2). This proof keeps the squared weight on the measure even for a sharply varying multiplier.

⟨1⟩2. **Heights and scales.** Independently of the field choose $u$ uniformly on $[E-1/(100N),E+1/(100N)]$. Until the final step use the product of this law and the original disorder. Set
$$
 \begin{gathered}
 D=K-u,\qquad G_t=(D+it)^{-1}\quad(t\ne0),\\
 a_j=128(8/5)^j,\quad b_j=2^{-a_j},\qquad
 L_j=2^{132}80^j R,\quad t_j=b_j/L_j,\qquad
 J=\min\{j\ge0:a_j\ge32\ell\}.
 \end{gathered}                                                     \tag{3}
$$
In particular $b_{j+1}=b_j^{8/5}$. We have
$$
       L_J\le N/16,\qquad N\le R^3,\qquad t_J\le b_J\le R^{-32}.
                                                                    \tag{4}
$$
Indeed $(8/5)^J<(8/5)\ell/4<\ell$ by minimality, and $80<(8/5)^{10}$. Also $136+10\log_2\ell\le2(\ell-1)$ at $128$ and by differentiation thereafter. All widths used in the spatial cutoffs below are integral. The diagonal domain is common to all shifts and preserved by bounded site multipliers. Finite vectors form a core by bounded hopping. All inverse entries are measurable by open exhaustion and A1. The trial event is Borel since the projection on the kernel of a finite constraint matrix $A$ is the limit of $(1+jA^*A)^{-1}$.

⟨1⟩3. **The starting estimate and the weaker bounds needed at later heights.** Assume (1)'s hypothesis. With product probability at least $1-2^{-110}$ all the estimates below hold. For every $X,Y\subset B_{4N}$ at mutual sup distance greater than $R$,
$$
 \begin{split}
 \|\chi_X G_{\pm t_0}\chi_Y\|&\le b_0 L_0,\\
 \|\chi_X G_{\pm t_{j+1}}\chi_Y\|&\le b_{j+1}^{-1/2}L_j
                                      \qquad(0\le j<J),\\
 t_J\|G_{\pm t_J}\chi_{B_{4N}}\|&\le1/(2048N).
 \end{split}                                                       \tag{5}
$$
The last estimate is independent of $X,Y$.

⟨2⟩1. For $t>0$ put
$$
 Z(t)=\sum_{x\in B_{4N}}\sum_{|y-x|_\infty>R}|(P_I G_t)_{yx}|^2 .
$$
For each fixed $u$, apply (2) with the multiplier $\mathbf1_I(v)/(v-u+it)$ and use covariance. The set of input sites has at most $81N^2$ members and $3d\le R$. The density of $u$ is $50N$ on its interval. For each spectral energy $v$ integrate the squared inverse over the entire real line of $u$, obtaining $\pi/t$. By Tonelli and (1),
$$
       \mathbb E Z(t)\le 2^{18}N^3 D_d(I)/t\le 2^{-374}R/t .         \tag{6}
$$
Here $17\cdot81\cdot50\pi<2^{18}$ and $18+3\cdot136-800=-374$. Thus all the indicated separated compressions have norm at most $\sqrt{Z(t)}+2R$ simultaneously. The additional term uses $\operatorname{dist}(u,\mathbb R\setminus I)\ge1/(2R)$. Adjunction gives the same bound at $-t$ by interchanging $X,Y$.

⟨2⟩2. At $t_0$ we have $b_0 L_0=16R$. The cost of $Z(t_0)>(b_0 L_0/2)^2$ is at most $2^{-372}R/(b_0^3 L_0)=2^{-120}$ by Markov. At $t_{j+1}$ the cost of $Z(t_{j+1})>(b_{j+1}^{-1/2} L_j/2)^2$ is at most
$$
              2^{-372} R L_{j+1}/L_j^2
                      =2^{-504}\,80^{1-j}.
$$
The sum is below $2^{-490}$. In both cases the remaining half of the bound absorbs $2R$.

⟨2⟩3. A1 gives $\mathbb E t_J^2\|G_{\pm t_J}\chi_{B_{4N}}\|_{\rm HS}^2\le81N^2\pi W t_J$ by integrating $t_J^2/((v-u)^2+t_J^2)$ against the mean site measure at fixed $u$. Markov costs at most $2^{31}N^4 t_J\le2^{31}R^{-20}$ per sign. The union bound proves (5).

⟨1⟩4. **Flux from a bound at a larger height.** This step is deterministic. Let $\Lambda\subset B_{4N}$, let $L$ be a positive multiple of eight, $t=b/L$ with $0<b<1$, and suppose for all subsets $X,Y\subset\Lambda$ with mutual sup distance greater than $L$,
$$
              \|\chi_X G_{\pm t}\chi_Y\|\le bL .                    \tag{7}
$$
Take a finite nonempty $C$ whose $3L$ neighbourhood is contained in $\Lambda$. Write $\rho(x)=\operatorname{dist}_\infty(x,C)$, $C^{+s}=\{x:\rho(x)\le s\}$, and
$$
 \mathcal A=\{L/8\le\rho\le23L/8\}.
$$
Let $\psi$ equal one for $\rho\le11L/8$, zero for $\rho\ge13L/8$, linear in $\rho$ between. If $(D+i\omega)f=0$ and $(D+i\omega')w=0$ on $\mathcal A$ for any real $|\omega|,|\omega'|\le t$, then
$$
 |\langle w,[K,\psi]f\rangle|
 \le\frac{2^{11}b}{L}\|\chi_{\mathcal A} w\|\,\|\chi_{\mathcal A}f\| .
                                                                    \tag{8}
$$
Only values on $\mathcal A$ enter the left side.

⟨2⟩1. Write $V$ for the endpoints of changing nearest-neighbour edges of $\psi$. They lie in $11L/8\le\rho\le13L/8$. Let $\theta$ be one for $L/4\le\rho\le11L/4$, zero for $\rho\le L/8$ or $\rho\ge23L/8$, and linear in $\rho$ on both intermediate intervals. Its changing endpoints $Y$ lie in $\mathcal A$ and are at distance at least $9L/8>L$ from $V$, since $\rho$ is one-Lipschitz. By the four bonds per row and column,
$$
 \|[K,\psi]\|\le16/L,\qquad \|[K,\theta]\|\le32/L .
$$
The commutators are supported on the respective endpoints on both sides. Empty changing sets cost zero. These cutoffs need no regularity of the shape of $C$.

⟨2⟩2. Choose $t'=t$ if $\omega\ge0$ and $t'=-t$ otherwise. On the finite-support vector $\theta f$ the equation gives
$$
 \theta f= f_0+G_{t'}[K,\theta]f,\qquad
 f_0=i(t'-\omega)G_{t'}\theta f .
$$
As $|t'-\omega|\le t$ and $\|D G_{t'}\|\le1$, we have
$$
 \|f_0\|\le\|\chi_{\mathcal A}f\|,\quad
 \|D f_0\|\le t\|\chi_{\mathcal A}f\|,\quad
 \|\chi_V(f-f_0)\|\le32b\|\chi_{\mathcal A} f\| .                   \tag{9}
$$
The last estimate uses (7) for $V,Y$ and $\theta=1$ on $V$. Obtain $w_0$ in exactly the same way using $\omega'$. This works for solutions at real energy as well. The approximants are globally in the domain.

⟨2⟩3. In the flux replace first $w$ by $w_0$ and then $f$ by $f_0$. By (9), after factoring out the two norms in (8) the combined cost is at most $2\cdot16\cdot32 b/L$. For the remaining term use
$$
 \langle w_0,[K,\psi] f_0\rangle
       =\langle D w_0,\psi f_0\rangle-\langle w_0,\psi D f_0\rangle .
$$
This costs at most $2t$ after the same normalisation. Since $2+2\cdot16\cdot32<2^{11}$, (8) follows. The proof uses both solution equations. Estimating the gradient against just one approximate solution would lose the small factor in the last step.

⟨1⟩5. **Descent.** On (5) let $s_0=0$, $s_j=L_1+\cdots+L_j$ for $j\ge1$ and $\Lambda_j=B_{4N-s_j}$. Then (7) holds with
$$
          \Lambda=\Lambda_j,\quad L=L_j,\quad b=b_j,\quad t=t_j
                    \qquad(0\le j\le J).                            \tag{10}
$$
In particular all these sets contain $B_{3N}$ since $s_J<2L_J\le N/8$.

⟨2⟩1. At $j=0$ use the first line of (5). Assume (10) holds at $j<J$. Fix nonempty $X,Y\subset\Lambda_{j+1}$ separated by more than $L_{j+1}=80L_j$. Write $L=L_j$, $\sigma=\pm t_{j+1}$ and $f=G_\sigma v$ with $v$ a unit vector supported on $Y$. For $0\le i<24$ take $C=X^{+3iL}$ and use the cutoffs of step 4. All $C^{+3L}$ lie inside $\Lambda_j$ by the choice of $s_{j+1}$. They are disjoint from $Y$ by $24\cdot3<80$. For a unit vector $z$ supported on $C$ put $w=G_{-\sigma}z$. In $\mathcal A$ both vectors solve the required equations, since the supports of their sources are disjoint from that set and $|\sigma|<t_j$.

⟨2⟩2. As $\psi z=z$ and $\psi v=0$, adjunction yields
$$
 \langle z,f\rangle
   =\langle w,(D+i\sigma)\psi f\rangle
   =\langle w,[K,\psi] f\rangle .
$$
Here and below the inner product is linear on the right. The distance from $C$ to $\mathcal A$ is at least $L/8>R$. Hence the second, weaker estimate in (5) gives $\|\chi_{\mathcal A}w\|\le b_{j+1}^{-1/2}L$. Use (8) and the supremum over $z$ to get
$$
        \|\chi_C f\|\le2^{11} b_j^{1/5}\|\chi_{C^{+3L}} f\|,
$$
since $b_j b_{j+1}^{-1/2}=b_j^{1/5}$.

⟨2⟩3. After $24$ steps the distance between $X^{+72L}$ and $Y$ is still greater than $8L>R$. Use (5) on this last restriction of $f$. Thus
$$
 \|\chi_X f\|\le (2^{11}b_j^{1/5})^{24} b_{j+1}^{-1/2}L
              = b_{j+1}L\,2^{264} b_j^{12/5}
              \le b_{j+1}L_{j+1}.
$$
The last comparison uses $b_j\le 2^{-128}$. This proves the induction. There was no new probability cost for these sets, the vectors or the intermediate estimates.

⟨1⟩6. **Return to the real equation.** Use step 4 with (10) at $j=J$ and $C=B_{N+L_J}$. The $3L_J$ neighbourhood of $C$ lies in $B_{3N}$ since $4L_J\le N/4$. For a real-energy trial $f$ on $B_{4N}$ at $u$ extend by zero, and let $w=G_{-t_J}z$ for any unit $z$ supported on $B_N$. Then $\psi Df=0$ and both equations of step 4 hold on $\mathcal A$.

⟨2⟩1. The distance from $B_N$ to $\mathcal A$ is at least $L_J+L_J/8>L_J$, so (10) gives $\|\chi_{\mathcal A}w\|\le b_J L_J$. Using $\psi z=z$ and (5),
$$
 \begin{aligned}
 |\langle z,f\rangle|
 &\le|\langle w,[K,\psi]f\rangle|+t_J\|w\|\|\psi f\|\\
 &\le 2^{11} b_J^2+1/(2048N)\le 1/(1024N).
 \end{aligned}
$$
Indeed $b_J\le R^{-32}$ and $N\le R^3$. Take the supremum over $z$. This rules out the warning event simultaneously for every unit trial at $u$. Its product probability is therefore at most $2^{-110}$.

⟨2⟩2. At any $u$ in the averaging interval the law of the event at $E$ equals its law at $u$ with a common shift $u-E$ on the diagonal variables of $B_{4N-1}$. The length of this shift in standard Gaussian coordinates is at most $5(8N-1)/(100N)<1$. By completing squares the likelihood ratio has second moment at most $e$. Hence $p_N(E)^2\le e\,p_N(u)$ by Cauchy–Schwarz. Average this inequality to get $p_N(E)<10^{-8}$.

⟨1⟩7. **QED** by ⟨1⟩1–6. Only the initial estimates were averaged in the auxiliary energy. The resulting finite test is at the prescribed real energy.

## Consequences for one point and for many points

**Corollary 2.** Let $S_*$ be the set of real $E$ with $p_n(E)\ge10^{-7}$ at every $n\ge10^6$. It is the set $S$ of [Three smaller windows](windows.md) using the strip estimates there. The lower bound itself only needs failure at the indicated size.

1. For every $E\in S_*$ and every integer $R\ge2^{128}$,
$$
 D_{\lfloor R/3\rfloor}([E-1/R,E+1/R])>
                 2^{-800}R^{-2}\lceil\log_2 R\rceil^{-30}.           \tag{11}
$$
Consequently on **every** fixed neighbourhood $J'$ of $E$, either the expected continuous mass there is positive or
$$
 \sum_{|x|_\infty\ge2}|x|_\infty^2
     (\log_2(4|x|_\infty))^{29}\,
           \mathbb E\sum_{a\in J'}|P_{\{a\}}(x,o)|^2=\infty.         \tag{12}
$$
Under HALL Theorems 6–7, local exponential dynamical localisation at $E$ is equivalent to zero continuous mass and finiteness of this moment on **some** neighbourhood. In particular $D_d(J')=O(d^{-q})$ at any $q>2$ suffices for local exponential dynamical localisation at every interior point of $J'$.

2. Suppose $I_0$ is a compact interval contained in an open interval $J'$ and $D_d(J')\le C d^{-q}$ at every $d\ge1$, with $C>0$ and $0\le q\le2$. For $R$ as in Theorem 1 with $1/R<\operatorname{dist}(I_0,\mathbb R\setminus J')$, the number of points of $I_0$ with $p_N(E)\ge10^{-8}$ at the common size of Theorem 1 and pairwise distances greater than $2/R$ is at most
$$
                     2^{800}4^q C\,\ell^{30} R^{2-q}.                \tag{13}
$$
Consequently the upper box dimension of a nonempty $S_*\cap I_0$ is at most $\min(1,2-q)$. If $q>2$ there are no survivors in $I_0$.

⟨1⟩1. Theorem 1 gives (11) by contraposition. Assume the expected continuous mass on $J'$ vanishes. For dyadic $R=2^\ell$ sufficiently large the shrinking interval is inside $J'$. By (11) the sum of $4^\ell\ell^{29}D_{\lfloor2^\ell/3\rfloor}(J')$ diverges by the harmonic series. Tonelli and the zero continuous mass give (12). In detail a site of sup radius $r$ occurs only at $2^\ell<3r$. The sum of the corresponding weights is at most $12 r^2(\log_2(4r))^{29}$ by geometric summation. Conversely exponential dynamical localisation gives an exponentially small plateau on a neighbourhood by HALL Theorem 7, so the continuous part vanishes and (12)'s sum is finite by dyadic summation. If the moment is finite with zero continuous mass, (11) cannot hold at every size and the resulting pass gives exponential dynamical localisation by HALL Theorem 6. The same dyadic summation gives finiteness under any power strictly above two.

⟨1⟩2. For the listed energies the closed intervals of width $2/R$ are disjoint inside $J'$. By (1) each costs more than $2^{-800} R^{-2}\ell^{-30}$ in $D_d$. Their sum is bounded by $C 4^q R^{-q}$ since $d\ge R/4$. This proves (13). Maximal separated sets give covers by intervals of radius $2/R$, so taking the upper logarithmic growth rate gives the dimension bound, including $q=2$. If $q>2$, (11) contradicts the upper bound as the radius grows. **QED** by ⟨1⟩1–2.

**Limit.** The onset, constants and logarithmic loss in this test are large. The proof gives no upper estimate verifying (1) at zero, no unconditional bound on the number of exceptional points and no positive upper exponent for global escape.
