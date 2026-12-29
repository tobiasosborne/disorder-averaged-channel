# FOUR · Counting failures in the Gaussian magnetic plane

Campaign 8 working proof. All new derivations are unrefereed. This report does not change the result graph.

## Executive summary and scope

* **Derived here, unrefereed.** A passing square of size $n$ gives an exponential rate at least $2^{-72}/n$ on an interval, with no logarithmic loss. Even the warning probabilities at **every** later size $N$ are bounded by $2\exp(-2^{-72}N/n)$. A separating layer of good cells can be chosen after observing the field. The inverse used on the cut stays the same for all possible layer shapes. This is the new step compared with [Campaign 7 HALL §4](../../campaign7/proofs/HALL.md). The argument below proves the finite implications directly.
* **Open.** I do not have an unconditional upper count of four, a central pass or a common two-sided critical exponent. In particular no absence of Hall-silent failures follows from a Hall variation calculation.

Use the [magnetic dictionary](../../../../dictionary-body.tex), [group M](../../../../dag.md), [REVIEW58 §§0,6](../../REVIEW58.md) and [audit notice](../../../../consolidation/audit/PENDING5.md). The recorded inputs are used in their referee versions. In particular the inner gap uses the computer-assisted A4 (me-certificate) with the referee's qualification on the two one-site enclosure programs. No edge input is used. Unless expressly marked conditional, prior campaign drafts motivate arguments but are not premises.

## 1. Good cells and cuts chosen in a random field

Fix $K=K_\phi=-A_\phi+\operatorname{diag}q$ on $\ell^2(\mathbb Z^2)$ in the Landau gauge of the dictionary, $\phi=2\pi/3$, $q_x=\lambda v_x$, $\lambda=1/5$, $v_x$ independent standard real Gaussian. Write $M=1/\sqrt{2\pi}$, $W=M/\lambda<2$, $B_j=\{x:|x|_\infty\le j\}$, $G(z)=(K-z)^{-1}$. Superscripts specifying a site set mean open restrictions. The diagonal is self-adjoint on its maximal multiplication domain, with finitely supported core by truncation. Hopping has norm at most four by row and column sums. The same domain and core therefore work for the sum, also on deletions. We use A1 (me-spectral) for strong resolvent convergence on exhaustion, covariance, cyclic trace per site and site averaging. Kernels are measurable by exhaustion, continuous functional calculus and bounded monotone approximation for Borel spectral projections. Inner products are linear in the second argument.

For real $E$ and integers $n\ge4$ put $B=1024$, $\tau_*=10^{-7}$ and
$$
 X_n(E)=\max\left\{\|\chi_{B_n} f\|:\ f\in\ell^2(B_{4n}),\
 \|f\|=1,\ (K-E)f=0\text{ on } B_{4n-1}\right\},
 \qquad p_n(E)=\Pr\{X_n(E)>1/(Bn)\}.
$$
The constraint matrix has more columns than rows. The maximum exists by compactness, and is the norm of the restriction of the kernel projection to the core. For a finite matrix $C$ that projection is $\lim_{j\to\infty}(1+j C^* C)^{-1}$, so the test is Borel. It uses only the variables on $B_{4n-1}$. On a translated square we take identical restrictions in translated coordinates, with the original bond phases. Their law for this test is unchanged by A1.

**Lemma 1 (initial amplification).** For every real $E$, integer $n\ge4$, $N=Bn$,
$$
 p_N(E)\le(10^6 p_n(E))^{16}+6000N^{-6}.
 \tag{1}
$$
In particular, if $p_n(E)\le2.5\tau_*$, then $p_{Bn}(E)<\tau_*$ and for $b=B^4 n$,
$$
                 p_b(E)\le 2^{-147}.                         \tag{2}
$$

⟨1⟩1. On any nonempty finite induced set $\Lambda$, for $c>0$ the spectral distance to a deterministic $E$ satisfies
$$
 \Pr\{\operatorname{dist}(E,\operatorname{spec}K^\Lambda)\le c\}
                  \le 4c|\Lambda|.                             \tag{3}
$$
Indeed, condition off any site and take the diagonal resolvent at positive height. By Schur inversion its imaginary part divided by $\pi$ is a Poisson kernel in that site's potential. Its integral against the site density is at most $W$. Test against continuous compactly supported functions in energy and send the height down using the spectral theorem and bounded convergence. Thus the mean site measure is dominated by $W$ times Lebesgue measure. Sum over sites and use $W<2$.

⟨1⟩2. We give the amplification argument of [HALL Lemma 5](../../campaign7/proofs/HALL.md) for clarity. On the grid $2n\mathbb Z^2$ form sixteen families of centres at sup radii between $(a_i-64)n$ and $(a_i+64)n$ inclusive, $a_i=1216+160i$, $0\le i<16$. Each has $260 a_i\le940160$ centres by summing the grid shells. Their radius $4n$ squares lie strictly between radii $N,4N$. Distinct families have disjoint supports since $160>2(64+4)$. A good family passes the $X_n$ test at all its centres. The failure probability of finding any such family is at most $(10^6 p_n)^{16}$ by union within families and independence between them.

⟨2⟩1. At a good centre $z$ and for any trial on the larger square, $m_z=\|\chi_{z+B_n}f\|\le (5/N)\max_{|z'-z|_\infty\le4n}m_{z'}$, using the grid and the cover of $z+B_{4n}$ by 25 core boxes. A zero restriction obeys this too. At $r=a_i n$ the layers of radii $r,r+1$ are covered by cores with radial deviations at most $2n$. Iterate sixteen times since $2+4\cdot15<64$. The final norms cost at most one. Taking the square root of the sum of squares over the starting centres bounds the two-layer norm by $1000(5/N)^{16}$.

⟨1⟩3. Exclude distances less than $N^{-8}$ to the spectra of the sixteen open $B_{a_i n}$, at cost at most $16\cdot4(9N)^2 N^{-8}$ by (3). On success, invert on a good $B_r$. The residual is bounded by four times the layer norm because only the hopping from the outside enters. Hence $X_N(E)\le4000\cdot5^{16}N^{-8}\le1/(BN)$ since $N\ge4096$. This proves (1).

⟨1⟩4. For $n_j=B^j n$, $x_j=3\cdot10^6p_{n_j}$, (1) gives $x_{j+1}\le\max(x_j^{16},n_{j+1}^{-3})$, since $6\cdot10^6<3^{16}$ and $36\cdot10^9<4096^3$. For $j\ge1$ we have $n_j^{16}\ge n_{j+1}$. Thus $x_0\le.75$ gives $x_1<.3$ and $x_4\le\max(.75^{16^4},b^{-3})\le2^{-126}$ by $b\ge2^{42}$ and $(3/4)^3<1/2$. Dividing by $3\cdot10^6>2^{21}$ proves (2). **QED** by ⟨1⟩1–4.

**Lemma 2 (a random cut with one deterministic inverse).** Suppose $p_n(E)\le 2.5\tau_*$. Use
$$
          b=B^4 n,\qquad L=2^{14}b,\qquad
          k=\lfloor N/L\rfloor,\qquad 8L\le N\le b^2
$$
with $N$ integral. With probability at least $1-2^{-7k}-b^{-379}$,
$$
 \|(K^{B_{4N}}-E)^{-1}\|\le b^{384},\qquad X_N(E)\le b^{-636}.
 \tag{4}
$$
In particular every entry of this real inverse between $o$ and the rim $|x|_\infty=4N$ has modulus at most $b^{-252}$ on the same event. No inverse on a field-dependent set is estimated probabilistically.

⟨1⟩1. Partition the lattice into cells $C_z=z+[-L/2,L/2)^2\cap\mathbb Z^2$ with centres $z\in L\mathbb Z^2$, where the translation acts on the entire half-open square. Call a cell good if $X_b(E)\le1/(Bb)$ at every centre $y\in b\mathbb Z^2$ within sup distance $L$ of $z$. By Lemma 1 the probability of a bad cell is at most $(2L/b+1)^2 2^{-147}\le2^{-116}$. It depends only on the sites in $z+B_{L+4b}$. Colour the centres by the nine residue classes of $z/L$ modulo three in the two coordinates. Since $3L>2(L+4b)$, distinct cells of the same colour have independent bad events.

⟨1⟩2. Join distinct cells at centre sup distance $L$. Start with all cells meeting $B_N$. With probability at least $1-2^{-7k}$ there is no simple path of $k$ edges from any starting cell whose next $k$ cells are all bad. Indeed there are at most $(2N/L+3)^2\le16k^2$ starting cells, and at most $8^k$ paths per start. In each fixed simple path choose a most frequent colour among the last $k$ cells. The probability they all fail is bounded by $2^{-116k/9}\le2^{-12k}$. Use $16k^2\le 2^{2k}$ for $k\ge8$ and sum.

⟨2⟩1. On this geometric event let $\Omega$ be the union of the starting cells and all cells reachable from them along paths with all cells after the first bad. Loops can be erased. Consequently $B_N\subset\Omega\subset B_{N+kL}\subset B_{2N}$. Every exterior cell adjacent to $\Omega$ is good, since otherwise it would be included. Both endpoints of every lattice bond across the boundary of $\Omega$ lie within distance $L/2+1$ of the centre of one such good cell. This uses only the exterior cell of that bond, even at corners or holes.

⟨1⟩3. For any trial $f$ for $X_N$ and any such endpoint choose a $b$-grid centre within $b$ of the endpoint. Iterate the core inequality of Lemma 1 at scale $b$ for 1024 steps, using the cover with offsets in $\{-4b,-2b,0,2b,4b\}^2$. All centres requiring a pass are within $L/2+1+b+4\cdot1023 b<L$ of the corresponding good cell centre. The boxes fit in $B_{4N}$ with homogeneous interior by the location in ⟨2⟩1, $N\ge8L$ and the same distance bound from the endpoint. Thus the modulus at each endpoint is at most $(5/(Bb))^{1024}\le b^{-1024}$. The norm on the union of all these endpoints is at most $9N b^{-1024}$ by the total area of $B_{4N}$. This holds simultaneously for all the trials.

⟨1⟩4. Independently of how $\Omega$ is chosen, use the fixed open square $B_{4N}$ in (3) at $c=b^{-384}$. The extra probability cost is at most $4(9N)^2 b^{-384}\le b^{-379}$. On this success event
$$
 (K^{B_{4N}}-E)\chi_\Omega f=[K^{B_{4N}},\chi_\Omega] f .
$$
All rows in $\Omega$ are homogeneous. The commutator has norm at most four, since the two opposite hopping blocks have orthogonal inputs and outputs, and uses only the boundary endpoints. Inversion gives $\|\chi_{B_N} f\|\le36 N b^{384-1024}\le b^{-636}$. This proves (4). A real inverse column with source on the rim solves all required homogeneous rows and has norm at most $b^{384}$. Apply (4) after normalising and use self-adjointness of the real inverse for the other orientation. **QED** by ⟨1⟩1–4.


## 2. A length linear in the passing size

**Theorem 3.** For $p_n(E)\le2\tau_*$, set
$$
        b=B^4n=2^{40}n,\qquad
        w_n=2^{-32}/b,\qquad V_n(E)=[E-1/(4000n),E+1/(4000n)].
$$
For each $E'\in V_n(E)$, $\eta\ne0$, $y\in\mathbb Z^2$ and integer $N\ge4$,
$$
 \sum_x e^{w_n|x-y|_1}\mathbb E|G_{xy}(E'+i\eta)|^{2/3}\le b^6,
 \qquad
 p_N(E')\le 2\exp(-w_nN).
 \tag{5}
$$
In particular all energies in this closed interval are regular, in the sense defined below. The proof uses A1 and A3 (me-moments), together with Lemmas 1–2.

⟨1⟩1. A shift $E\mapsto E+v$ in $X_n$ translates the active Gaussian vector through standardised distance $u'=(8n-1)|v|/\lambda\le40 n|v|$. For $a>1$ the normal likelihood ratio and Hölder give
$$
          p_n(E+v)\le p_n(E)^{1-1/a}\exp((a-1)(u')^2/2).
 \tag{6}
$$
Indeed the likelihood ratio is the exponential of a centred normal of variance $(u')^2$ minus half that variance. For $|v|\le1/(2000n)$ take $a=200$. Then $p_n(E+v)\le2.5\tau_*$ by $\log(1/(2\tau_*))/200+199(.02)^2/2<.12<\log(5/4)$. Lemma 2 applies throughout this larger interval.

⟨1⟩2. Fix any real $E''$ therein, let $L$ be as in Lemma 2 and put
$$
            m=64 L\lceil\log_2 b\rceil.
$$
We have $8L\le m\le b^2$ since $2^{21}\log_2 b\le b$ at $b\ge2^{42}$ by monotonicity of $b/\log b$. The failure probability in (4) at $N=m$ is at most $2b^{-379}$, since $2^{-7k}\le b^{-448}$. Every rim entry $f$ of the real inverse from $o$ then satisfies
$$
               \mathbb E|f|^{3/4}\le m^{-40}.                        \tag{7}
$$

⟨2⟩1. In fact for any finite induced graph at deterministic real energy, any inverse entry $f$ satisfies
$$
 \Pr(|f|>c\mid\text{off the endpoints})\le\min(1,16/c),
 \qquad \mathbb E|f|^{3/4}\mathbf1_D\le32\Pr(D)^{1/4}
 \tag{8}
$$
for $c>0$ and any event $D$. Delete the endpoints, with almost surely invertible remaining block by (3). For two distinct endpoints, condition further on the difference of the two potentials. The common mean adds a scalar of density at most $\sqrt2 W$ to a Hermitian two by two Schur matrix. Its inverse norm exceeds $c$ only on a union of two intervals of length $2/c$ each. At coincident endpoints there is one interval and density at most $W$. Integrating $(3/4)c^{-1/4}\min(\Pr(D),16/c)$ proves the second claim. The conditional form of that claim follows by the same integration with the corresponding conditional probability.

⟨2⟩2. On the good event of (4), use $|f|\le b^{-252}$. On its complement apply (8). This gives $b^{-189}+32(2b^{-379})^{1/4}\le b^{-80}\le m^{-40}$, as claimed. Real self-adjointness gives (7) for both directions.

⟨1⟩3. We spell out the real-energy iteration and height argument, adapted from [HALL Theorem 6](../../campaign7/proofs/HALL.md). For $s_0=1/4$, every finite real inverse entry $f$ and every site $i$ satisfy
$$
       \mathbb E_{v_i}|q_i f|^{s_0}\le100\,\mathbb E_{v_i}|f|^{s_0}.
 \tag{9}
$$

⟨2⟩1. By Schur inversion off $i$, either the entry vanishes identically or, up to a nonzero constant, it equals $(a v_i+c)/(v_i-c')$ with $\max(|a|,|c|)=1$. This includes constant entries. Multiply the moments by $(1+|c'|)^{s_0}$. On $[-1,1]$ the numerator has modulus at least $1/5$ on length at least one. For $|a|\ge1/2$ the excluded interval has length at most $4/5$, and otherwise $|c|=1$. The unweighted moment is therefore at least $\rho(1)5^{-1/4}>1/10$ with $\rho$ the standard normal density. For the weighted moment use $(1+|c'|)/|v_i-c'|\le1+(1+|v_i|)/|v_i-c'|$, $\lambda<1$, $3s_0\le1$ and Cauchy–Schwarz. This gives
$\mathbb E(1+|v_i|)(1+|v_i-c'|^{-s_0})\le2(1+\sqrt{1+4M})<6$, integrating first within distance one of the pole's real part. This proves (9).

⟨2⟩2. In a larger finite centred open square take its inverse $G'$ at $E''$. If $\Lambda=x+B_{4m}$, $\Lambda^+=x+B_{4m+1}$ fit and $y\notin\Lambda$, restriction of the column with source $y$ bounds $|G'_{xy}|$ by the sum of $|G^\Lambda_{xa}G'_{vy}|$ over the $4(8m+1)$ outward edges $(a,v)$. Refresh all variables in $\Lambda^+$ independently, writing hats for the new field. The resolvent identity gives
$$
 G'_{vy}=\widehat G'_{vy}
 +\sum_{i\in\Lambda^+}G'_{vi}(\widehat q_i-q_i)\widehat G'_{iy}.
$$
Raise to $s_0$ by subadditivity. Conditional on fresh variables and the exterior, the first product costs at most $m^{-40/3}|\widehat G'_{vy}|^{s_0}$ by (7). For each summand Hölder with exponents $3,3,3$ on the old variables in $\Lambda^+$ bounds the product by
$m^{-40/3}32^{1/3}(1+|\widehat q_i|^{s_0})|\widehat G'_{iy}|^{s_0}$. Both endpoints $v,i$ are still free for (8), and $\mathbb E|q_i|^{3s_0}\le1$ by the second moment. Apply (9) in the fresh field. We obtain
$$
       \mathbb E |G'_{xy}|^{s_0}\le m^{-5}
                   \max_{v\in\Lambda^+}\mathbb E |G'_{vy}|^{s_0}
$$
since $4(8m+1)(1+(8m+3)^2\,32^{1/3}101)m^{-40/3}\le m^{-5}$.

⟨2⟩3. Starting at $o$ iterate $\lfloor r/(4m+1)\rfloor$ times with $r=|y|_\infty$. Each prior step fits with the collar, and the target remains exterior by the maximal travel $4m+1$. End with (8). Interpolate with the $3/4$ moment at $2/3=(1/6)s_0+(5/6)(3/4)$. This gives
$$
      \mathbb E|G'_{oy}(E'')|^{2/3}
           \le32 m^{-(5/6)\lfloor r/(4m+1)\rfloor}
           \le32m\,m^{-r/(6m)} .                                    \tag{10}
$$
No real-energy limit of full volume inverses has been used.

⟨1⟩4. Fix $E'\in V_n(E)$ and set $\delta'=1/(4000n)$. For $0<|\eta|\le\delta'$, the same finite expectation at $E'+i\eta$ is at most $32m\,m^{-r/(12m)}$.

⟨2⟩1. For a fixed finite graph the scalar inverse entry is rational with only real poles. Its logarithmic modulus at $E'+i\eta$ is at most the Poisson mean of the boundary logarithm unless identically zero, in which case the estimate is automatic. Indeed map the disk by $z\mapsto E'+i\eta(1+z)/(1-z)$ and factor the resulting rational function. The mean of $\log|e^{i\theta}-a|$ is $\log\max(1,|a|)$ by the log series in the disk and factoring out $a$ outside. At unit modulus the radial limit follows by domination near the singularity by a constant plus $|\log|\theta-\arg a||$ with circular distance. Comparing at zero gives the inequality since no pole lies inside. The boundary measure becomes Poisson measure of width $|\eta|$ by the change of variables.

⟨2⟩2. The interval of radius $\delta'$ has Poisson mass $a'=2\arctan(\delta'/|\eta|)/\pi\ge1/2$. Multiply the log inequality by $2/3$, exponentiate and use Jensen separately on the interval and its complement. Take expectations by Hölder with exponents $1/a',1/(1-a')$ and Tonelli. The first conditional arithmetic mean after averaging is bounded by (10), and the other by 32 from (8). This proves the claim at both signs of height.

⟨1⟩5. Pass to the plane by A1 and Fatou, and use adjunction at the opposite height for columns. We have
$$
        \frac{\log m}{1000m}\ge
        \frac{\log 2}{1000\cdot 2^{21} b}\ge w_n .
$$
Since $|y|_1\le 2r$, the small-height estimate is at most $32m e^{-2w_n|y|_1}$. For larger heights, conjugate by $\exp(a\min(|x|_1,j))$ with $a=\log(1+\delta'/8)\ge\delta'/16$. This preserves the multiplication domain and changes hopping by at most $4(e^a-1)=\delta'/2$ in norm by the row and column sums. The Neumann series and $j\to\infty$ give the bound $(2/\delta')^{2/3}e^{-2a|y|_1/3}$. Now $a\ge3w_n$ and $(2/\delta')^{2/3}\le 1000m$. Sum against the weight in (5) using the geometric series and magnetic covariance. The constant $1000m(1+2/w_n)^2\le2^{78}b^4\le b^6$ suffices. A3 gives spectral localisation on the interval and on neighbourhoods of its endpoints, the latter by applying the proof with a slightly larger preliminary shift in (6) or using Lemma 1 and reapplying the theorem there.

⟨1⟩6. For later use, if a bound of the first type of (5) holds at an energy $E'$ with constants $w,C$ at all nonzero heights then
$$
             p_N(E')\le(4096N)^{2/3}(2N+1)^2 C e^{-w(3N-1)} .
 \tag{11}
$$
For every trial restrict to $B_{4N-1}$, writing $f'$ for this restriction extended by zero. The norm of $(K-E')f'$ is at most four by the hopping commutator, with support in the layers $4N-1,4N$. On the warning event the block of $G(E'+i\eta)$ from these layers to $B_N$ has norm at least
$(X_N-\|\eta G(E'+i\eta)\chi_{B_{4N-1}}\|)/4$. At each fixed deterministic $E'$, the error tends to zero almost surely by A1, the spectral theorem and finite rank on the right. Hence the liminf of the block norm exceeds $1/(4096N)$ on that event. Its $2/3$ power is bounded by the sum of the entry powers. Apply Fatou along $\eta=1/j$ and use the assumed bound for rows by adjunction, at distance at least $3N-1$. This proves (11).

⟨2⟩1. If $N\ge2^{37} b\log b$, then $(4096N)^{2/3}(2N+1)^2 b^6\le2^{12}N^3 b^6\le e^{w_nN}$. At the lower endpoint use $2^{37}\log b\le b$ for $b\ge2^{42}$ and $2^{12}b^{12}\le b^{32}$, then the logarithmic derivative $3/N\le w_n$. Thus (11) gives $p_N(E')\le e^{-w_nN}$. For $8L\le N\le 2^{37}b\log b\le b^2$ use Lemma 2. The good norm there is below $1/(BN)$, $b^{-379}\le e^{-w_nN}$ and $2^{-7\lfloor N/L\rfloor}\le e^{-w_n N}$. Below $8L$ use the unit bound. This proves the second inequality of (5). **QED** by ⟨1⟩1–6.


## 3. Spectral weight at a single prescribed energy

The next argument gives a cost at a point without selecting an energy interval around it. We rederive the part of [pointwise escape](../../campaign7/notes/pointwise-escape.md) needed here. In particular we need neither existence of all complex boundary values nor a statement about spectral type at a random mark to apply the local test.

For $R\ge0$ integral, $E\in\mathbb R$, $\eta>0$ put
$$
 \gamma_R(E,\eta)=\frac{\eta}{\pi}
            \mathbb E\|\chi_{B_R^c}G(E+i\eta)\delta_o\|^2,\qquad
 \underline\gamma_R(E)=\liminf_{\eta\downarrow0}\gamma_R(E,\eta).
 \tag{12}
$$
Positive height is in the plane. These are Borel, by continuity for positive heights and a countable dense set of heights. A1 and $\eta G^*G=\Im G$ give $0\le\gamma_R\le W$. Write $\rho_\lambda(v)=\lambda^{-1}\rho(v/\lambda)$ and $\mathcal P_s(v)=s/(\pi(v^2+s^2))$.

**Lemma 4 (two possibilities sufficient here).** Fix a deterministic $|E|\le4$. Exactly one of the following holds.

1. Almost surely $K-E$ has a unique inverse on all finitely supported inputs, with values in its multiplication domain. Write $G_0$ for this inverse, with no boundedness assertion. After deletion of any finite set the same assertion holds almost surely on the complement. For each site $x$ put
$$
 h_x=A_\phi(\cdot,x)|_{\{x\}^c},\quad
 z_x=(K^{(x)}-E)^{-1}h_x,\quad
 w_x=\delta_x+z_x,\quad a_x=E+h_x^* z_x,\qquad
 \widehat{\mathbb E}_x=\text{expectation omitting }q_x .
$$
Here $K^{(x)}$ denotes deletion of the site $x$, and the added vector is extended by zero at $x$. Then
$$
 \lim_{\eta\downarrow0}\gamma_R(E,\eta)=
 \widehat{\mathbb E}_x \rho_\lambda(a_x)
        \frac{\|\chi_{(x+B_R)^c} w_x\|^2}{\|w_x\|^2}
                   \quad\text{for every }x,R.                      \tag{13}
$$
2. Almost surely the deletion equation $(K^{(x)}-E)z=h_x$ has no domain solution, simultaneously for all $x$. Then for all $R$,
$$
       \underline\gamma_R(E)\ge \rho_\lambda(2^{15})/4 .
 \tag{14}
$$

The distinction at a fixed energy is almost sure. We assert no common event for all energies.

⟨1⟩1. By A1 there is no eigenvalue at the specified energy almost surely. This holds also on every finite deletion by the same single-site proof as in (3), using the Schur formula for the self-adjoint complement and the spectral theorem. In each case use positivity at the countably many sites, and take a countable intersection over finite deletions. The solvability event for $h_x$ is Borel. Indeed by the spectral theorem it is finiteness of the limit of $\|(K^{(x)}-E-i\eta)^{-1}h_x\|^2$ along $\eta=1/j\downarrow0$. At a finite limit the columns converge in norm to the inverse with zero kernel component. This follows by dominated convergence against the scalar spectral measure for $h_x$, using the integrable inverse square. These statements also hold for each finitely supported deterministic input on a deletion.

⟨2⟩1. The event has probability zero or one, by the affine argument of [MASS Lemma 1](../../campaign7/proofs/MASS.md). Fix every potential except $q_y$, $y\ne x$. The domain and all equations except row $y$ are independent of this variable. Partial solutions give an empty or complex affine set of pairs
$$
          \big(z(y),[(K^{(x)}-E)z](y)-q_y z(y)-h_x(y)\big).
$$
A solution exists iff the set meets the line $v=-q_y u$ in these coordinates. For a point other than zero this happens at most once. A complex line avoiding zero works except possibly for its parallel direction. A set containing zero always works. Thus each one-coordinate section is null or conull. Refreshing any finite number of coordinates preserves the event almost surely by successive independent resamplings. The refreshed indicator is independent of the original coordinates in that finite set, so the event is independent of every cylinder, hence of itself by a monotone class argument. Magnetic covariance makes the alternative identical at all $x$.

⟨1⟩2. In the solvable case $a_x$ is real by the domain equation and
$(K-E)w_x=(q_x-a_x)\delta_x$. The coefficient is almost surely nonzero. Taking countably many sites and then linear combinations constructs $G_0$ on all finitely supported inputs. It is unique by ⟨1⟩1 and Hermitian in matrix entries by self-adjointness on the range of those inputs.

⟨2⟩1. Let $\Lambda$ be finite. The compression of $G_0$ to $\Lambda$ is nonsingular. Otherwise some nonzero input supported there would map to a vector vanishing on $\Lambda$ and solving the homogeneous deletion equation, impossible by ⟨1⟩1. For a coordinate input off $\Lambda$, correct it by a linear combination of inputs on $\Lambda$ so that the image under $G_0$ vanishes there. Its restriction solves the deleted inverse problem in the domain. This proves the deletion assertion. All resulting inverse columns are measurable functions of the undeleted variables alone, using the positive-height limit in ⟨1⟩1.

⟨1⟩3. Put $z_{x,\eta}=(K^{(x)}-E-i\eta)^{-1}h_x$, $w_{x,\eta}=\delta_x+z_{x,\eta}$ and $\zeta=E+i\eta+h_x^* z_{x,\eta}$. The Schur formula gives the full column $w_{x,\eta}/(q_x-\zeta)$ and $\Im\zeta=\eta\|w_{x,\eta}\|^2$. After averaging $q_x$, covariance gives
$$
 \gamma_R(E,\eta)=\widehat{\mathbb E}_x
    (\mathcal P_{\Im\zeta}*\rho_\lambda)(\Re\zeta)
             \frac{\|\chi_{(x+B_R)^c} w_{x,\eta}\|^2}{\|w_{x,\eta}\|^2}.
 \tag{15}
$$
The first factor is bounded by $W$. In the finite case norm convergence and the Poisson approximation of the continuous Gaussian density give (13) by dominated convergence. In the other case $\|z_{x,\eta}\|\to\infty$ almost surely. The vectors $z_{x,\eta}/\|z_{x,\eta}\|$ converge weakly to zero. Indeed their images under $K^{(x)}-E$ have norm at most $\|h_x\|/\|z_{x,\eta}\|+\eta$, so they converge weakly to zero against the dense range of this self-adjoint operator with zero kernel. The second factor in (15) therefore tends to one at each fixed $R$. It remains to lower-bound the expectation of the first factor.

⟨1⟩4. We give an elementary uniform estimate for $0<\eta\le1$. In the deletion, condition on all sites off the four neighbours of $x$ and on the neighbours' centred differences. Their arithmetic mean $v$ is an independent normal of standard deviation $\lambda/2$, density less than four. Schur inversion onto these four sites gives
$$
           h_x^* z_{x,\eta}= h_x^*(v\,1-Z)^{-1}h_x
$$
with $Z$ independent of $v$ and $\Im Z\ge\eta\,1$. In this formula $h_x$ is restricted to its four-site support. The sign of $\Im Z$ follows from the imaginary part of the complementary inverse. Except on an event of conditional probability at most $4\cdot 2\cdot 4/256=1/8$, $v$ stays at distance at least $1/256$ from the real parts of all four eigenvalues of $Z$.

⟨2⟩1. On the good event the inverse has norm at most $8\cdot256$. In a unitary upper triangularisation its eigenvalues have modulus at most 256. Its imaginary part is nonnegative by the inverse identity. Positivity on two coordinates bounds each strictly upper triangular entry by twice the geometric mean of the corresponding imaginary diagonal entries, hence by 512. The row and column sums give the claim. It follows that $|\zeta|\le5+4\cdot8\cdot256<2^{14}$. On an interval of radius $\Im\zeta$ around $\Re\zeta$ the Gaussian density is at least $\rho_\lambda(2^{15})$, and the Poisson kernel places half its mass there. Averaging proves a lower bound of $\rho_\lambda(2^{15})/4$. The loss from the second factor in (15) tends to zero by bounded convergence in the divergent case. **QED** by ⟨1⟩1–4.

**Lemma 5 (real inverse residues and their spectral weights).** Work in case 1 of Lemma 4. Fix a nonempty finite set $\Lambda$ of $m'$ sites. Write $\Omega=\Lambda^c$, $J'=(A_\phi)_{\Omega\Lambda}$, and define the map $U$ on $\mathbb C^\Lambda$ by
$$
 Ue=e+(K^\Omega-E)^{-1}J'e ,
$$
with the two terms in their respective subspaces. Let $v$ be the average potential on $\Lambda$ and $q^0=q|_\Lambda-v$. Conditional on $q^0$ and the exterior, $v$ has density $g(v)=\rho(v/s)/s$, $s=\lambda/\sqrt{m'}$, and
$$
 (K-E)Ue=(v\,1-C)e,\qquad
 C=E\,1+(A_\phi)_{\Lambda\Lambda}-\operatorname{diag}q^0+
                   (J')^*(K^\Omega-E)^{-1}J' .
 \tag{16}
$$
The right side is supported in $\Lambda$. Let $(\theta_j,e_j)_{j=1}^{m'}$ be the eigenvalues and normalised eigenvectors of $C$. Almost surely the eigenvalues are simple. For subregions $X,Y\subset\Lambda$ with $\operatorname{dist}_\infty(X,Y)>R$ and $\operatorname{dist}_\infty(X,\Omega)>R$, set
$$
          a_j=\|\chi_X e_j\|^2,\qquad c_j=\|\chi_Y e_j\|^2 .
$$
Then
$$
 \begin{split}
 \chi_\Lambda G_0\chi_\Lambda&=(v\,1-C)^{-1}\quad\text{almost surely},\\
 \mathbb E\sum_j g(\theta_j)&\le W m',\\
 \mathbb E\sum_j g(\theta_j)a_j c_j&\le |X|\underline\gamma_R(E).
 \end{split}                                                       \tag{17}
$$
In the last line the spatial separation from the complement of the test set matters.

⟨1⟩1. The inverse in (16) is used only on the finite-support range of $J'$, and is Hermitian there in the sense of Lemma 4. Multiplication gives (16) with the two hopping signs cancelling in the last term of $C$. The mean and centred differences are independent by Gaussian orthogonality. For each admissible exterior the discriminant of the Hermitian matrix is a nonzero polynomial on the centred subspace. Indeed choose widely separated diagonal entries and subtract their mean, which still gives simple spectrum by the variational bound for a bounded Hermitian perturbation of a diagonal matrix. A nonzero real polynomial has a null zero set by induction and Fubini, and the centred Gaussian has a density on its subspace. For $m'=1$ simplicity is automatic. The ordered eigenprojections are measurable by finite-dimensional spectral calculus. One may choose vectors via the first nonzero projected coordinate. The mean is independent and misses this finite spectrum almost surely, so (16) and uniqueness of the inverse give the first line of (17).

⟨1⟩2. We prove the identity for an individual $x\in\Lambda$. For any Borel function $b_x$ of a nonzero domain vector, valued in $[0,1]$ and invariant under nonzero scalar multiples, we have
$$
   \widehat{\mathbb E}_x \rho_\lambda(a_x)b_x(w_x)
    = \mathbb E\sum_j g(\theta_j)|e_j(x)|^2\, b_x(Ue_j).
 \tag{18}
$$
The symbols $a_x,w_x$ are those of (13). It suffices to check this at a fixed admissible exterior, integrating over the remaining $m'-1$ independent coordinates on the left. For $m'=1$ the equality follows immediately from (16).

⟨2⟩1. Write $v\,1-C=\operatorname{diag}(q|_\Lambda)-C_0$ with $C_0$ fixed by the exterior. For almost every $u=(q_y)_{y\in\Lambda\setminus\{x\}}$ the principal minor off $x$ is nonsingular, by its full diagonal monomial. There is then a unique real $q_x=\alpha(u)$ making the matrix singular. Indeed Schur elimination gives
$$
 \alpha(u)= (C_0)_{xx}
       + c^*(\operatorname{diag}u-C_0')^{-1}c ,
$$
where $c$ is the column of $C_0$ from $x$ on the remaining sites and $C_0'$ its compression there. The kernel vector $e$ with $e(x)=1$ has remaining entries $(\operatorname{diag}u-C_0')^{-1}c$. Equation (16) gives $(K-E)Ue=0$ at this tuned coordinate. By uniqueness on the one-site deletion, which holds for almost every $u$ by Lemma 4 and Fubini, $Ue=w_x$ and $\alpha(u)=a_x$. Thus no assumption about the spectrum at a random value of $q_x$ is being made.

⟨2⟩2. Change variables to $d_y'=u_y-\alpha(u)$ for $y\ne x$ on this graph. Differentiating the Schur inverse gives $\partial_{u_y}\alpha=-|e(y)|^2$, hence the Jacobian determinant is $1-\sum_y\partial_{u_y}\alpha=\|e\|^2$ by the rank-one determinant formula. It is strictly positive wherever the minor is invertible. In the full space of potentials the change from $q|_\Lambda$ to $((q_y-q_x)_{y\ne x},v)$ has absolute determinant one, first subtracting $q_x$ and then adding the mean correction to it. Its density therefore factors as the induced density of differences times $g(v)$. The centred vector is a linear function of just the differences.

⟨2⟩3. For almost every difference vector, the preimages in ⟨2⟩2 correspond precisely to the simple eigenvalues $\theta_j$ with $e_j(x)\ne0$, by setting $v=\theta_j$ in (16). At a simple eigenvalue the minor off $x$ is nonsingular exactly when $e_j(x)\ne0$, since the adjugate is a nonzero multiple of the rank-one eigenprojection. Also $1/\|e\|^2=|e_j(x)|^2$. The multibranch change of variables follows by covering the nonsingular-minor domain by countably many neighbourhoods of injectivity from the inverse function theorem, partitioning in order and summing the ordinary change-of-variables formulas. Null sets omitted in ⟨2⟩1 have null images by local smoothness. Thus the product of Gaussian densities on the graph times $du$ changes into the sum over preimages of $g(\theta_j)|e_j(x)|^2$ times the law of the differences. The terms with $e_j(x)=0$ vanish. This proves (18) after integration in the exterior.

⟨1⟩3. With $b_x=1$, sum (18) over $x\in\Lambda$ and bound the left side by $Wm'$. For $x\in X$ take $b_x(w)=\|\chi_{(x+B_R)^c}w\|^2/\|w\|^2$. Its left side is (13). Put $l_j=\|\chi_\Omega Ue_j\|^2$. Both $Y$ and $\Omega$ are outside the radius $R$ for every such $x$, so
$$
                  b_x(Ue_j)\ge (c_j+l_j)/(1+l_j)\ge c_j .
$$
Sum over $x\in X$. This proves (17), even if the exterior parts of the extended vectors are arbitrarily large. **QED** by ⟨1⟩1–3.


**Lemma 6 (operator-norm cost of a long inverse block).** Under the hypotheses of Lemma 5, for any $t'>0$ and $l>0$,
$$
 \Pr\{\|\chi_Y G_0\chi_X\|>t'\}\le
 2e^{-l^2/2}
  +\frac8{t'}\exp\!\left[\frac12
      \left(l+\frac2{s t'}\right)^2\right]
                        \sqrt{W m' |X|\,\underline\gamma_R(E)} .
 \tag{19}
$$
This uses the actual Gaussian law in the entire square and the single energy $E$.

⟨1⟩1. We first give a weak integral estimate. For a finite real diagonal $D'$ with entries $\theta_j$ and a matrix $Z'$ with columns $z_j$, for $c>0$,
$$
 \left|\left\{v\in\mathbb R:
       \|Z'(v\,1-D')^{-1}(Z')^*\|>c\right\}\right|
                \le \frac2c\sum_j\|z_j\|^2 .                        \tag{20}
$$
The finite set of poles can be omitted. For the upper tail, away also from the eigenvalues of $D'+(Z')^*Z'/c$, count negative eigenvalues of
$$
      \begin{pmatrix}v\,1-D'&(Z')^*\\Z'&c\,1\end{pmatrix}
$$
by eliminating first one diagonal block and then the other. The triangular eliminations are invertible congruences, which preserve the maximal dimension of a subspace of strict negativity. Thus the number of eigenvalues above $c$ of the matrix in (20) equals the number above $v$ for $D'+(Z')^*Z'/c$ minus that for $D'$. Integrating the difference gives the difference of traces, by integrating the finite lists of step functions over a common interval containing both spectra. The count dominates the indicator of the upper tail. Negate $v$ and $D'$ for the lower tail. This proves (20).

⟨2⟩1. On any subset of the poles use vectors
$$
 z_j=\left((c_j/a_j)^{1/4}\chi_X e_j,\ (a_j/c_j)^{1/4}\chi_Y e_j\right)
$$
in the direct sum, omitting zero products. The block from $X$ to $Y$ of the resulting matrix in (20) is the corresponding sum of residues $\chi_Y e_j e_j^*\chi_X/(v-\theta_j)$. Its norm is at most that of the matrix, and $\|z_j\|^2=2\sqrt{a_j c_j}$. This choice avoids a sum over all individual entries or a logarithm of the number of poles.

⟨1⟩2. Condition as in Lemma 5. Outside probability $2e^{-l^2/2}$ we have $|v|\le l s$ by the Gaussian exponential bound. For such $v$ the sum of the residues of the full inverse with $|\theta_j|>ls+2/t'$ has block norm at most $t'/2$ by orthogonality of its full spectral projections. On the other poles apply ⟨2⟩1 and (20) at $c=t'/2$. The conditional cost is at most $8 g(0)/t'$ times the sum of $\sqrt{a_j c_j}$ over those poles. For each of them
$$
 g(0)\le g(\theta_j)\exp\!\left[\tfrac12(l+2/(st'))^2\right].
$$
After taking expectation, Cauchy–Schwarz and (17) bound $\mathbb E\sum_j g(\theta_j)\sqrt{a_j c_j}$ by the square root in (19). **QED** by ⟨1⟩1–2.

## 4. A single-energy inverse-square test

**Theorem 7.** Put $\nu_*=2^{-2^{54}}$. For each $|E|\le4$, integer $R\ge0$, let
$$
       n'=\max(4,R+1),\qquad
       j_*=\lceil\log_8\log_2(2n')\rceil,\qquad
       N_*=B^{j_*}n'\le B n'\log_2(2n')^{10/3}.
$$
Then
$$
       (n')^2\underline\gamma_R(E)\le\nu_*
                 \quad\Longrightarrow\quad
                    p_{N_*}(E)\le 2^{-50}.                         \tag{21}
$$
In particular at **each** persistent failure ($p_n(E)\ge10^{-8}$ for every integer $n\ge10^6$),
$$
      \liminf_{\eta\downarrow0}\frac{\eta}{\pi}
          \mathbb E\|\chi_{B_R^c}G(E+i\eta)\delta_o\|^2
               >\frac{\nu_*}{\max(4,R+1)^2}
                  \qquad(R\ge0).                                   \tag{22}
$$
The lower bound is for one prescribed energy with no averaging over an energy interval. Lemmas 4–6 and the amplification geometry in Lemma 1 suffice. A3 is not needed for (21).

⟨1⟩1. The premise of (21) excludes (14), since $\rho_\lambda(2^{15})/4>\nu_*$ by the Gaussian formula, $W>1$ and $\log 2>1/2$. Work in case 1. Put
$$
     n_j=B^j n',\quad \gamma_j'=2^{-16\cdot8^j},\quad
     C_0'=2^{-18},\qquad C_j'=2^{32j}\quad(j\ge1).
$$
At scale $N=n_j$, take $\Lambda=B_{4N}$, $X=B_N$ and $Y=B_{4N}\setminus B_{2N-1}$. These sets have the separations in Lemma 5 since $N>R$. Apply (19) with $t'=C_j' N$ and $l=12$. We obtain
$$
         \Pr\{\|\chi_X G_0\chi_Y\|> C_j' N\}\le 2^{-60}
                              \qquad(j\ge0).                       \tag{23}
$$
Indeed use Hermitian symmetry on finite blocks, $s\ge1/(45N)$ and $\sqrt{Wm'|X|}\le 40N^2$. The exponential factor is at most $\exp((12+90\cdot 2^{18})^2/2)\le2^{2^{51}}$, and $B^j/C_j'\le2^{18}$. The second term is at most $320\cdot2^{18}2^{2^{51}}\sqrt{\nu_*}<2^{-80}$, and $2e^{-72}<2^{-80}$. This estimate is separate at each scale. In particular it does not demand joint success over infinitely many scales.

⟨1⟩2. We prove
$$
             \Pr\{X_{n_j}(E)>\gamma_j'\}\le 2^{-50}
                                      \quad(j\ge0).                \tag{24}
$$
For $j=0$ use the cutoff equal to one on $B_{2N}$ and decreasing linearly in the sup radius to zero at $3N$, zero beyond. Denote the multiplication by $\psi$. For any trial $f$ for $X_N$, $(K-E)\psi f=[K,\psi]f$ is supported on $Y$ and has norm at most $4/N$ by the hopping row and column sums. The vector $\psi f$ is finitely supported. Since $G_0$ inverts the operator on all finitely supported inputs, uniqueness gives $\psi f=G_0[K,\psi]f$. Therefore (23) implies (24) at $j=0$ by $4 C_0'=\gamma_0'$.

⟨2⟩1. Suppose (24) holds at $j-1$ with $j\ge1$. Use $m=n_{j-1}$, $N=Bm$, now applying the sixteen families of Lemma 1 at scale $m$ with good threshold $\gamma_{j-1}'$. Failure of finding a good family has probability at most $(10^6\cdot 2^{-50})^{16}<2^{-60}$. For a successful radius $r=a_i m$, use a cutoff equal to one through radius $r$ and decreasing linearly to zero at $r+m$. The commutator is supported in both slots on the shell from $r$ to $r+m$. The bound for the norm of the trial on this **whole shell** is
$$
                    1000(5\gamma_{j-1}')^{16}.
$$
Indeed the initial grid centres covering it have deviation at most $2m$ from $r$ by the grid spacing $2m$, and the same sixteen iterations as in Lemma 1 fit. The shell lies inside $B_{4N}$ but need not be outside $B_{2N}$ for the first families. To handle this, in this induction **use just the last eight families**, $8\le i<16$. Their inner radii are at least $2496m>2N$. The bound on the failure probability is then $(10^6\cdot2^{-50})^8<2^{-60}$. All these cutoffs use the same event (23).

⟨2⟩2. Invert the residual as at the base step. On the intersection of the two success events,
$$
 X_N(E)\le 4000 B\, C_j' (5\gamma_{j-1}')^{16}
                      \le (\gamma_{j-1}')^8=\gamma_j'.
$$
The last comparison uses $4000 B\,5^{16}<2^{60}$ and $60+32j\le128\cdot8^{j-1}$ for $j\ge1$. A union bound gives (24). Independence was used only between distinct families of local trials. It is not required between any of them and (23).

⟨1⟩3. With $u'=\log_2(2n')\ge3$, we have $8^{j_*}\ge u'$ and $j_*\le u'$ by the ceiling. Therefore $16\cdot8^{j_*}\ge10+10 j_*+\log_2 n'$, so $\gamma_{j_*}'\le 1/(BN_*)$. The size estimate follows from $B=2^{10}$. This proves (21). Any such pass at $N_*$ also gives passes below $10^{-8}$ at arbitrarily large sizes by Theorem 3, contradicting persistence. **QED** by ⟨1⟩1–3.

The branch with no real inverse was handled before the multiscale argument. In the other branch we inverted residuals using a single actual inverse on finitely supported inputs. We did not pass a finite-volume inverse to zero height. In (18) the roots move with the **whole** common shift, and the factor $|e_j(x)|^2$ comes from its Jacobian. Using only one-site averaging without the change of variables would not give (19).


## 5. Uniform spectral decay and the converse at all regular points

Call $E$ regular if on some bounded open neighbourhood $I$ there exist $C,w>0$ with $\mathbb E|\omega_{xy}|(I)\le C e^{-w|x-y|_1}$ for every pair of sites. Let $S$ denote the complement. We will also use the definition with the expected supremum over real hopping times of $|(e^{-iuK}\mathsf P_I)_{xy}|$ in place of variation. For Borel $I$ use A1's additive escape
$$
 D_R(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_R}\mathbb E
                      \sum_{e\in I}|\mathsf P_{\{e\}}(x,o)|^2 .
$$
It includes the entire continuous part in $I$. Set
$$
   T_*(E)=\inf\{n\ge4:p_n(E)<\tau_*\},\qquad \inf\varnothing=\infty .
$$
Starting at four here changes the values of some finite passing sizes compared with a start at $10^6$.

**Theorem 8.** For every real $E$, regularity in either definition is equivalent to $T_*(E)<\infty$, and to failure of persistence. For $|E|\le4$, it is also equivalent to the hypothesis of (21) at just one $R$. In particular $E\in S$ implies (22). On all Borel sets $I$,
$$
            D_R(I)=\int_I\underline\gamma_R(E')\,dE'.                \tag{25}
$$
This integral uses the specified liminf version, including at a possible failure. For all $E'$ with $p_n(E')\le 2\tau_*$, or $E'\in V_n(E)$ for a point with $p_n(E)\le2\tau_*$, the limit in (12) exists and
$$
       \underline\gamma_R(E')\le 2^{16} W e^{-w_n R/4}
                       \quad(R\ge0).                              \tag{26}
$$
On any finite-length Borel set $I$ consisting of such energies with the **same** $n$,
$$
 \mathbb E\sup_{u\in\mathbb R}|(e^{-iuK}\mathsf P_I)_{xy}|
 \le\mathbb E|\omega_{xy}|(I)
                  \le 2^{11}W |I|\,e^{-w_n|x-y|_1/32}.             \tag{27}
$$
Thus the exponential estimates have prefactors independent of the passing size when measured per unit energy. These claims use A1, A2 (me-gap), A3 and §§1–4.

⟨1⟩1. We first verify (25). For any $E'$ the total positive-height density is the Poisson convolution of the mean site measure $\mathbb E\mu_o$, which has density bounded by $W$ by A1. It converges in $L^1$ as $\eta\downarrow0$ to that density, by the approximate identity property from $L^1$ translation continuity. It converges pointwise at almost every $E'$ by the Lebesgue differentiation theorem, or directly at every Lebesgue point by decomposing the Poisson tails into doubling annuli. The inside sum in (12) subtracted from the total has a limit at **every** $E'$. Indeed the proof of (15) with the inside in place of the outside applies for all real energies. On the finite branch it converges by norm convergence and on the divergent branch to zero by weak convergence. The energy restriction in Lemma 4 was only used to get the uniform lower bound (14). Thus $\gamma_R$ converges almost everywhere to its liminf.

⟨2⟩1. For a fixed $x$, the measures $(\eta/\pi)\mathbb E|G(E'+i\eta)_{xo}|^2\,dE'$ converge against continuous compact tests $\varphi$ to the corresponding squared atomic sum measure. In fact expand the square by the spectral theorem. For spectral variables $a,b'$ the integrated factor is
$$
 \int\frac{\eta\,\varphi(E')}{\pi(a-E'-i\eta)(b'-E'+i\eta)}\,dE'.
$$
The absolute integral is bounded by $\|\varphi\|_\infty$ by Cauchy–Schwarz on the two Poisson densities. On the diagonal this converges to $\varphi(a)$. Off the diagonal split the integral by which spectral variable is closer. On each part one of the Poisson integrals is taken away from its centre by at least $|a-b'|/2$, so the limit is zero. The spectral entry measure has variation at most one by spectral Cauchy–Schwarz on partitions. Fubini, dominated convergence including the field, and evaluation of the diagonal by atoms give the assertion. Subtract the finite inside sum from the total and use the bound $W$ to pass to the pointwise density in compact tests. Uniqueness of Borel measures gives (25).

⟨1⟩2. At any $E'$ as in (26), (5) applies with the same $b,w_n$, and (6) also gives $p_n(E')\le2.5\tau_*$. We are on the finite branch. To see it, $\mathbb E\|G(E'+i\eta)\delta_y\|^{2/3}\le b^6$ by the entry sum, so spectral monotone convergence for the squared norm gives an inverse on every coordinate input almost surely. By the compression argument of Lemma 4 this gives inverse columns on deletions. The positive-height columns converge in norm to their real inverses. Thus (13) applies, also outside the energy range of (14).

⟨2⟩1. Write $a_o,w_o$ as in Lemma 4 at $E'$. Conditional averaging of $|G_0(x,o)|^{2/3}$ over the root gives $|w_o(x)|^{2/3}J_0(a_o)$, with
$$
 J_0(a)=\mathbb E|q_o-a|^{-2/3}
       \ge(\lambda^2+a^2)^{-1/3}\ge\rho_\lambda(a)/W
$$
by Jensen and $(1+u)^{1/3}e^{-u/2}\le1$ for $u\ge0$, $\lambda\le1$. Since $\|w_o\|\ge\max(1,|w_o(x)|)$, the summand in (13) at $x$ is bounded in mean by $W\mathbb E|G_0(x,o)|^{2/3}$. Fatou in (5) gives
$$
            \underline\gamma_R(E')\le W b^6 e^{-w_n(R+1)} .         \tag{28}
$$
For $R\ge R_1=2^{36} b\log b$ this is at most $W e^{-w_nR/2}$.

⟨2⟩2. For $8L\le N\le b^2$ take $z\in N\mathbb Z^2$ with $5N\le |z|_\infty\le11N$. These fewer than $2^{10}$ cores $z+B_N$ cover $B_{10N}\setminus B_{5N}$. The boxes $z+B_{4N}$ miss the root, so their events (4) retain the same probabilities under $\widehat{\mathbb E}_o$. At every covered core the restriction of $w_o/\|w_o\|$ solves the homogeneous interior equations. On joint success (4) bounds the annulus mass by $2^{10}b^{-1272}$, by summing the squared core norms. Use the unit bound on failure and the upper bound $W$ in (13). A union bound gives
$$
 \underline\gamma_{5N}(E')-\underline\gamma_{10N}(E')
       \le 2^{12}W(2^{-7\lfloor N/L\rfloor}+b^{-379}).
$$
For $40L\le R<R_1$ start with $N=\lfloor R/5\rfloor\ge8L$ and double until $5N\ge R_1$. Each preterminal size is at most $b^2$ as $2^{37}\log b\le b$. The geometric terms sum to at most twice the first, which is at most $e^{-w_n R/4}$ before doubling the bound, using $\lfloor N/L\rfloor\ge R/(12L)$. The number of terms is at most $2\log_2 b+1\le b$, so their other errors sum to at most $b^{-378}\le e^{-w_nR/4}$. Use (28) for the terminal tail and monotonicity at the first radius. For $R<40L$ use $W$. This proves (26).

⟨1⟩3. By A3 the indicated $I$ is almost surely pure point and atoms are simple. For $r=|x-y|_\infty>0$ take $k=\lfloor(r-1)/2\rfloor$. For each normalised eigenvector in $I$ at least one of the disjoint squares $x+B_k,y+B_k$ carries mass at most half. Partition the atoms according to this choice, breaking ties in favour of $x$. In the first class the sum of squared amplitudes at $x$ is bounded by twice the sum of launch weights there times the mass outside $x+B_k$. Its mean is at most $2D_k(I)$ by simplicity and covariance. The sum of squared amplitudes at $y$ has mean at most $W|I|$ by A1. Cauchy–Schwarz on the eigenvectors and in expectation, then interchange of the sites for the second class, bounds expected variation by $2\sqrt{2W|I|D_k(I)}$. Measurability follows, for instance, by enumerating atoms at rational quantiles of a positive summable probability mixture of the site measures, retaining positive singleton masses once and normalising their first nonzero site columns. Quantiles and singleton masses are Borel by approximation on rational intervals.

⟨2⟩1. Use (25)–(26) and $k\ge |x-y|_1/4-1$. The numerical constant $2^{11}$ absorbs $2\sqrt{2^{17}}e^{w_n/8}$. For coinciding sites use A1. The entry variation dominates the filtered time supremum, measurable by continuity and restriction to rational times. This proves (27).

⟨1⟩4. A pass at any $n$ gives an open interval by (5) and A3. Conversely suppose the expected supremum has an exponential bound $C e^{-w|x-y|_1}$ on a bounded open $I$ around $E$. Cesàro averaging the squared filtered entry at $x,o$ gives its expected squared atomic sum in $I$, by dominated convergence of the integrated phase kernel against the spectral entry measure and its conjugate, of variation at most one. Sum inside $B_R$ first and subtract from $\mathcal T(\mathsf P_I)$. Unitarity and the bound of one on entries give
$$
                D_R(I)\le C(1+4/w)^2 e^{-w(R+1)/2}.                \tag{29}
$$
If $|E|\ge4$ then A2 at distance one, using the clean norm from A4 or the three-site cubic, gives (11) and thus passes at all large sizes. For $|E|<4$ choose sufficiently large $R$ so the interval of radius $1/(4000N_*)$ about $E$ is contained in $I\cap[-4,4]$ and the right side of (29) is less than $2\nu_*/(4000N_*(n')^2)$. This is possible by the explicit size in (21). By (25) some $E'$ in this interval satisfies the hypothesis of (21), hence $p_{N_*}(E')\le2^{-50}$. Formula (6) at $n=N_*$ with $a=2$ gives $p_{N_*}(E)<\tau_*$. This argument uses an integral only to obtain a nearby pass. The conclusion about $E$ follows by translating the finite event itself.

⟨2⟩1. By (5) every pass gives $p_N\to0$, so a finite first pass excludes persistence and conversely failure of persistence gives a pass. At $|E|\le4$ a pass gives (26), which eventually implies the hypothesis of (21). That hypothesis in turn gives a pass directly. **QED** by ⟨1⟩1–4.


## 6. The regular-cut index and the finite warnings

Use
$$
 g=(1+\sqrt3)/2,\quad \epsilon=.003,\quad b_*=2+\sqrt3,\qquad
 I_- =(-b_*,-g-\epsilon),\quad I_0=(-g+\epsilon,g-\epsilon),
 \quad I_+=(g+\epsilon,b_*).
$$
Use the original A10 (mk-third) windows so that the enclosure below only needs refereed input and the preceding proofs. The smaller windows $b_*=3.24,\epsilon=.032$ may be substituted **conditionally** on the two additional uniform fractional-moment estimates in [inner](../../campaign7/notes/inner.md) and [exterior](../../campaign7/notes/exterior.md). No later estimates require this substitution.

**Theorem 9.** $S$ is compact, invariant under reflection and meets each of $I_-,I_0,I_+$. It lies in their union. On its complement the Hall marker
$$
        C(E)=\mathfrak c(\mathsf P_{(-\infty,E]})
$$
is a locally constant odd integer, zero on the exterior and respectively $1,-1$ on the strips around $-g,g$. Its variation over finite ordered lists of regular cuts belongs to $\{4,8,\ldots\}\cup\{\infty\}$. In particular the net changes across the three intervals are $+1,-2,+1$.

For $N\ge10^6$ let $H_N=\{E\in[-4,4]:p_N(E)\ge\tau_*\}$, and for $N\ge4$ let $H_N^*=\{E\in[-4,4]:T_*(E)>N\}$. Both are finite unions of closed intervals, singletons allowed. For $N\ge10^6$,
$$
  S+[-1/(4000N),1/(4000N)]\subset H_N^*\subset H_N
       \subset I_-\cup I_0\cup I_+,\qquad H_{BN}\subset H_N.
 \tag{30}
$$
In fact the first inclusion holds for $N\ge4$. Each $H_N$ is also contained in $H_{\lfloor 2^{-78}N\rfloor}^*$ when the latter size is at least four. Thus single-size and all-earlier-size survivors have comparable spatial scales.

If $p_n(0)\le2\tau_*$ at some $n\ge4$, zero has a regular neighbourhood containing $[-1/(4000n),1/(4000n)]$, and the positive half of $S$ meets both
$$
         (1/(4000n),g-\epsilon),\qquad (g+\epsilon,b_*).             \tag{31}
$$
Exactly four exceptional points, if there are four, force only the signed unit jumps $+1,-1,-1,+1$ and variation four. The proof uses A1–A5, including the scope of A4 in REVIEW58 §0. It checks the clean orientation directly.

⟨1⟩1. A4 on the strips and A2 on the exterior give (11) with $w=.002$, $C=10^5$, uniformly at the benchmark. Thus $p_N(E)<\tau_*$ there for every $N\ge10^6$. For example bound (11) by $4096N(3N)^2\,10^5 e^{-.002(3N-1)}$ and check at $10^6$ by $e>2$, then use logarithmic differentiation. These energies are regular by Theorem 8. At any regular point, Theorems 3 and 8 give a uniform exponential envelope for nearby Fermi cuts by A3. Each deterministic cut has zero singleton projection almost surely by A1 at the countably many sites. Thus entries vary continuously in probability at each such cut, and A5 (mk-marker) makes the integer locally constant. The uniform coupling paths from A2 and A4, with A5, identify the exterior and strip integers with the clean ones. At the exterior they are zero. With the optional extra strip estimates, a path of energies at the fixed coupling suffices from each old endpoint to its improved one, by A3 and A5. The same test of (11) at $10^6$ works with $w=.00005,C=1200000$ since $e^{149}>2^{149}$.

⟨2⟩1. Put $\mathscr P\delta_x=(-1)^{x_1+x_2}\delta_x$. The domain is invariant under $\mathscr P$ and negating the field, and $K(-q)=-\mathscr P K(q)\mathscr P$. Thus $p_n$ is even, and at opposite deterministic energies the cuts are complements up to this diagonal conjugation in law, by A1. It preserves covariance since translation changes $\mathscr P$ only by a sign. The diagonal phases cancel in the absolutely convergent marker series of A5 and complementation negates the marker by additivity. This gives oddness. Reflection of $S$ follows from the warning criterion or functional calculus. No equality of opposite directed propagators in one sample is used.

⟨1⟩2. We verify the orientation calculation of [HALL §6](../../campaign7/proofs/HALL.md), since a nonzero congruence alone would not give the unit value. In horizontal cells $x_1=3j+r$, $r=0,1,2$, take the Fourier transform with phase $e^{-i(jk+x_2l)}$ and normalised Haar measure. By the orthonormal Fourier basis and the forward bond phases, the clean fibre is
$$
 L'(k,l)=\begin{pmatrix}d_0&-1&-e^{-ik}\\-1&d_1&-1\\-e^{ik}&-1&d_2\end{pmatrix},
 \qquad d_r=-2\cos(l-2\pi r/3).
$$
The lowest projection $p$ is smooth periodic by a contour in the clean gap. Indeed each fibre spectral point belongs to the plane spectrum by testing its eigenvector on shrinking momentum balls. Its rank is constant and equals one at $(\pi,\pi)$ by the eigenvalues $-2,1-\sqrt3,1+\sqrt3$ there. The latter follow from the eigenvector $(0,1,1)^t$ and traces $\operatorname{tr}L'=0,\operatorname{tr}(L')^2=12$.

⟨2⟩1. On smooth periodic vectors the position commutators become $3i p_k+[D',p]$ and $i p_l$, $D'=\operatorname{diag}(0,1,2)$. The trace per site is one third the integrated matrix trace by magnetic covariance. In the range and kernel blocks of $p$, its derivative $p_l$ has zero diagonal blocks by differentiating $p^2=p$, and $[D',p]$ has off-diagonal blocks $-D'_{12},D'_{21}$. Hence $\operatorname{tr}p[[D',p],p_l]=-\partial_l\operatorname{tr}(D'p)$ integrates to zero. A5 gives $(2\pi i)^{-1}\int\operatorname{tr}p[p_k,p_l]\,dk\,dl$, oriented by $dk\wedge dl$.

⟨2⟩2. The section $p(1,0,0)^t$ vanishes only at $(\pi,\pi)$. At a zero a lowest eigenvector can be written $(0,1,z')^t$, since two leading zero entries would force the last one to vanish. The eigenvalue equations give $z'=-e^{ik}$ and real eigenvalue $d_1-z'=d_2-1/z'$. Therefore $z'=\pm1$ and $l=0$ or $\pi$. At $l=0$ neither $0$ nor $2$ belongs to the lowest band, while at $\pi$ only $z'=1$ gives $-2$, as claimed.

⟨2⟩3. Near this zero project the second basis vector and divide by its second entry, which at the zero equals $1/2$. This gives the smooth eigenvector $(w_0,1,w_2)^t$. In coordinates $\alpha'=k-\pi,\beta'=l-\pi$ its eigenvalue differential vanishes by pairing with $(0,1,1)^t$ since the last diagonal derivatives are $\sqrt3,-\sqrt3$. The first two row differentials give $4\,dw_0+dw_2=i\,d\alpha'$ and $dw_0+dw_2=\sqrt3\,d\beta'$. Consequently the leading term $(i\alpha'-\sqrt3\beta')/3$ of $w_0$ has modulus at least one third the radius. By straight homotopy on a sufficiently small positive circle and then deforming $\sqrt3$ to one, $w_0$ has winding $+1$.

⟨2⟩4. Use this vector normalised as a unit section $s'$ on the disk. Off the zero the normalised first section is $s'\zeta$ on their overlap, $\zeta=\overline{w_0}/|w_0|$. For any unit section $s'$ substitution into $p=s's'^*$ gives $\operatorname{tr}p[p_k,p_l]=\partial_k(s'^*\partial_l s')-\partial_l(s'^*\partial_k s')$ by cancellation of the scalar connection products. By Stokes on the disk and its complement the curvature integrates to the integral of $-\zeta^{-1}d\zeta$ around the disk. The winding of $\zeta$ is $-1$, giving marker $+1$ on the lower strip. This fixes the orientation.

⟨1⟩3. Oddness gives the other strip integer. Local constancy and connectedness force at least one exception in each open intervening interval. To compute the possible variation, adjoining reflected cuts and the anchors $-b_*,-g,g,b_*$ cannot reduce the variation of a finite list. Include zero if regular. For the resulting nonpositive half with values $0=c_0,c_1,\ldots,c_j$ starting in the exterior, the whole variation is $2(\sum_{i=1}^j|c_i-c_{i-1}|+|c_j|)$ by reflection. The expression in parentheses is even modulo two. The anchors give four and a finite integer supremum is attained. This proves the claimed restriction without assuming that each component is active.

⟨1⟩4. Gaussian translation of the finite event gives a real analytic function $p_n$, even entire in a complex translation parameter. Indeed the density ratio is $\exp(u'Z-(u')^2/2)$ for a standard normal $Z$ and signed shift $u'$ as in (6). On $|u'|\le c$ use the integrable majorant $\exp(c|Z|+c^2/2)$. At each fixed field the homogeneous equations bound the interior norm by $4/(|E|-\max_{B_{4n}}|q_x|)$ for sufficiently large $|E|$. Thus $p_n\to0$ at infinity by bounded convergence. Its level $\tau_*$ is attained only finitely often on $[-4,4]$ by isolated zeros. This proves the finite-union claim, also for finite intersections. The first inclusion in (30) follows from Theorem 3, since a pass by size $N$ excludes all exceptional points at distance at most $1/(4000N)$. The enclosure keeps this neighbourhood inside $[-4,4]$. The rest follows from ⟨1⟩1 and Lemma 1. If $T_*(E')\le\lfloor2^{-78}N\rfloor$ then (5) at its passing size gives $p_N(E')\le 2e^{-64}<\tau_*$. This proves the additional comparison.

⟨1⟩5. The pass at zero would give (31) by Theorem 3 and oddness of the regular value there. With just four exceptional points, the two outer counts are equal positive integers and the middle count is positive. They must be $1,2,1$ in the three intervals. The middle pair is reflected and excludes zero. On adjacent regular intervals the values are constant, and the mirrored jumps agree by oddness. Summing to the net changes gives the indicated signs and variation. **QED** by ⟨1⟩1–5.


## 7. A weighted moment test for upper counting

The first moment test below has no hypothesis at zero. It can bound the number *including silent points*, even on intervals where there might be no regular cut between two proposed points. Its smallness is an independent missing estimate. At the predicted exponents its required scale is much larger than the signal of four narrow peaks. The second version also tests the split. Both use only finite Gaussian expectations.

For $N\ge10^6$ and real $p\ge2$ write
$$
 \begin{split}
 \mathcal B_p(N)&=\min_{a,c\in\mathbb R}
        \|p_N(E)(E^4+a E^2+c)\|_{L^p([-4,4],dE)},\\
 \mathcal A_p(N)&=\min_{a,c\in\mathbb R}
        \|p_N(E)(1+a E^2+c E^4)\|_{L^p([-4,4],dE)},\\
 K_{N,p}&=14(2000N)^{1/p}/\tau_*,
 \qquad \delta_B=K_{N,p}\mathcal B_p(N),\quad
 \delta_A=K_{N,p}\mathcal A_p(N),\qquad \Delta_*=4g\epsilon .
 \end{split}                                                       \tag{32}
$$
In this section $p$ is the exponent of an energy norm. The warning probability is always denoted $p_N$. For integer $p$ the power $p_N^p$ is also the probability of simultaneous warnings in $p$ independent copies at the **same** energy.

**Theorem 10 (finite bounds and conditional count).**

1. Each minimiser exists, is unique, and as a polynomial of $E^2$ has two distinct roots $0<u<v<16$. For $\mathcal B_p$ put $\delta=\delta_B$, and for $\mathcal A_p$ put $\delta=256\delta_A$. If $\delta<\Delta_*^2/16$, the entire $H_N$, hence $S$, is contained in
$$
   \{E:|E^2-u|\le 4\delta/\Delta_*\}
       \ \cup\ \{E:|E^2-v|\le 4\delta/\Delta_*\}.                    \tag{33}
$$
Each squared interval contains a squared exceptional point, one in the middle and one in the outer windows. When $u>4\delta/\Delta_*$ these are four disjoint explicit energy intervals obtained by taking both square roots. The inequality $\delta_A<1$ by itself implies $p_N(0)<\tau_*$, giving the split (31).
2. If $\liminf_{N\to\infty}\delta_B=0$ with any choices $p=p(N)\ge2$, then there are either three or four exceptional points, and the total variation is four. In the first case the only middle exception is a double jump at zero. In the second the two middle jumps are both $-1$. There are no further failures of any kind. One central pass in addition forces the four-point case. Independently, $\liminf\delta_A=0$ already gives the four-point case with no central hypothesis. Under either count the whole spectrum is almost surely pure point.
3. At $p=2$ both tests use just five scalar integrals, via
$$
 m_j=\int_{-4}^4 E^{2j}p_N(E)^2\,dE,\quad
 \mathcal M_N=(m_{i+j})_{0\le i,j\le2},\qquad
 \mathcal A_2^2=\frac{\det\mathcal M_N}{m_2m_4-m_3^2},
 \qquad
 \mathcal B_2^2=\frac{\det\mathcal M_N}{m_0m_2-m_1^2}.
 \tag{34}
$$
Here $m_j$ are local energy moments, unrelated to the time-dependent displacement moment $m_2(t)$. Thus the first ratio being $o(N^{-1})$ even on a subsequence would suffice. Neither ratio has been proved this small. There is also an unconditional lower bound $\delta_A\ge\Delta_* /(2^{24} N)$.

⟨1⟩1. A local polynomial bound follows from the actual Gaussian likelihood. For $E\in H_N$ and $|v'|\le 1/(4000N)$ we have $p_N(E+v')\ge\tau_*/2$. Otherwise apply (6) back from $E+v'$ at $a=200$, using $\log(2/\tau_*)/200+199(.01)^2/2<.10<\log 2$, a contradiction. This interval lies in $[-4,4]$ by (30). For every real polynomial $P$ of degree at most four,
$$
       \sup_{H_N}|P|\le K_{N,p}\|p_N P\|_{L^p([-4,4])}.
 \tag{35}
$$

⟨2⟩1. On $[-1,1]$ with probability measure $dt'/2$, the polynomial
$$
 k(t')=1-\tfrac52(3(t')^2-1)/2+\tfrac{27}8(35(t')^4-30(t')^2+3)/8
$$
integrates against any degree-four polynomial to its value at zero. Check the even monomials of degrees $0,2,4$ by integrating $t'^{\,2j}$ to $1/(2j+1)$ and use parity. The two polynomials after the coefficients $-5/2,27/8$ have moduli at most one by differentiation, hence $|k|\le7$. Apply this identity to $P(E+t'/(4000N))$, then Hölder, and use the lower probability and interval length $1/(2000N)$. This proves (35) with no bound on the coefficients of $P$.

⟨1⟩2. The weighted norm is a norm on polynomials of degree at most four since (30) supplies an interval with positive weight. Finite-dimensional norm equivalence gives existence by coercivity on each affine family, and strict convexity of the integrated $p$th power gives uniqueness. Write the minimiser as $Q(E^2)$. In the monic case first derivatives in the two free coefficients show that $Q$ is orthogonal to $1,t'$ under the pushforward by $t'=E^2$ of $p_N^p |Q(E^2)|^{p-2}\,dE$. In the constant-term-one case the same assertion holds with the extra weight $E^2$. The derivative is justified on a compact domain with bounded coefficients in a neighbourhood of the minimiser. Both measures are positive on open subintervals of $(0,16)$ away from the finitely many zeros of the weights. If $Q$ had at most one sign change in $(0,16)$, multiply it by a constant or by a linear polynomial vanishing at that sign change, with sign chosen to make the product nonnegative. It has strictly positive integral, a contradiction. Thus $Q$ has degree two and both roots stated in part 1.

⟨1⟩3. Consequently $\sup_{H_N}|(E^2-u)(E^2-v)|\le\delta$, using $uv\le256$ in the second case. We have two squared anchor points $s_1,s_2$ in $S^2=\{E^2:E\in S\}$, one from each side of the positive strip, allowing $s_1=0$. Their distance is at least $\Delta_*$. Each is within $\sqrt\delta$ of a root by the product bound. Under the strict condition in part 1 they must choose distinct roots and $v-u>\Delta_*/2$. For any squared survivor the distance to the more distant root is at least $(v-u)/2>\Delta_*/4$. The product bound gives (33), and the two squared intervals are disjoint. If $p_N(0)\ge\tau_*$, (35) for the constant-term-one polynomial gives $\delta_A\ge1$. This proves the central claim.

⟨2⟩1. Three distinct fixed squared points have positive minimum separation. A sequence of the two squared covers in (33) with widths tending to zero cannot contain them all. By (30) this excludes them from $S^2$ under either liminf condition. Thus $S^2$ has precisely two elements by the anchors, regardless of how many connected components any finite warning set has. Reflection and Theorem 9 give the two possible counts. For a singleton middle exception, the two adjacent constant values must equal the two strip labels, giving $-2$. In the other case use Theorem 9. A central pass, supplied automatically by the normalised test, excludes a zero point. For the spectral type, cover the open regular set by countably many intervals as in (5) and use A3 simultaneously there. Each remaining deterministic point has zero spectral projection almost surely by A1 at every site and countability. This proves part 2.

⟨1⟩4. The matrix in (34) is the Gram matrix of $1,E^2,E^4$ in the weighted norm at $p=2$, hence positive definite. Completing the square in the two free coordinates gives the Schur complements stated there, with positive denominators. For the lower bound on $\delta_A$, fix $s_1,s_2$ as above with positive outer point $\sqrt{s_2}$. The square $s_3=(\sqrt{s_2}+1/(4000N))^2$ is also a squared survivor by (30) and $s_3-s_2\ge1/(2000N)$. Interpolate $Q(0)=1$ at the three squared nodes. All numerators of the Lagrange coefficients are at most $16^2$, and the absolute denominators are at least $\Delta_* /(2000N)$, since both gaps involving $s_1$ are at least $\Delta_*>1/(2000N)$. By (35), $1\le 3\cdot16^2\cdot2000 N\delta_A/\Delta_*$. This implies the asserted bound. **QED** by ⟨1⟩1–4.

An adversarial case is a broad interval of persistent failures with a single jump somewhere inside. Such an interval already contains three squared values, hence fails the first test of part 2. A closed null set with arbitrarily many isolated or accumulation points fails for the same reason. No shrinking of Lebesgue length alone is used. Conversely a point at zero can use a root of the monic quadratic and evade the split. Fixing the other polynomial's value at zero prevents this even if its coefficients diverge, by (35).
