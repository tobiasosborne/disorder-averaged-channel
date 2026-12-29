# A smaller exterior threshold and a larger atomic sector

29 December 2026. Working proof, unrefereed. This strengthens [MASS Theorem 7](../proofs/MASS.md#theorem-7-a-smaller-uncertified-energy-region-and-an-atomic-sector) on the same plane. It retains a diagonal term in the estimate of the clipped inverse, averages its cost over the appropriate sites and uses the full cubic in the clean diagonal estimate. All new scalar comparisons are given in [exterior.py](../checks/exterior.py). We use the tilted one-site tails of [REVIEW58 A4, me-certificate](../../REVIEW58.md) with the referee's computer-assisted qualification and the [audit notice](../../../../consolidation/audit/PENDING5.md). A separate [rerun](../RETURNS.md#checks) of the four original programs reproduced their archived output.

## Result

Let $K=K_0+q$ with $K_0=-A_\phi$ on the infinite plane, $\phi=2\pi/3$, iid $q_j=\lambda v_j$, $\lambda=1/5$, $v_j$ standard real Gaussians. Use $G(z)=(K-z)^{-1}$, the maximal multiplication domain, and the origin spectral measure $\mu_o$ as in [REVIEW58 A1, me-spectral](../../REVIEW58.md).

**Theorem (derived here, unrefereed).** Put $s=2/3$, $w=.0002$. For every $|E|\ge3.24$, $\eta\ne0$, $y\in\mathbb Z^2$,
$$
 \sum_x e^{w|x-y|_1}\mathbb E|G_{xy}(E+i\eta)|^s \le8200.            \tag{1}
$$
In particular this exterior is pure point almost surely and
$$
          \mathbb E\mu_o(\{|E|\ge3.24\})> e^{-34.8}.                  \tag{2}
$$
The lower bound exceeds the one in MASS by a factor $e^{2.7}>10$. The rate in (1) is weaker than the $.001$ available in MASS at $|E|\ge3.27$. We retain that stronger rate on its original range. Neither result decides the spectral type on the remaining windows.

**Inputs.** Besides A1 and A4 we use [REVIEW58 A3, me-moments](../../REVIEW58.md) for conversion to spectral type. The proof of the new fractional-moment estimate is given here in full. The only A4 numerical inputs on the random side are the one-site percentage bounds specified in step 5 below.

## Proof

⟨1⟩1. **Clipping.** Checkerboard conjugation followed by negation and $q\mapsto-q$ reduces (1) to $E\ge3.24$ with either sign of height. Put
$$
 d=1+\sqrt3,\quad p(t)=t^3-6t,\quad
 a=.045,\quad c=.46,\quad k=.15,\quad \gamma=\cosh k,\quad
 \Delta=.0151 .
$$
We have $\|K_0\|=d$ by A4. The operator $p(K_0)$ is minus the sum of the four ordinary translations by axial vectors of length three. Indeed the straight paths have coefficient $-1$ since $3\phi=2\pi$. The three orders of two parallel steps with one perpendicular step cancel by the sum of the three cube roots of unity. At a nearest-neighbour endpoint the three collinear paths, four other adjacent backtracks and two detours give the original hopping coefficient times $3+4+2\cos\phi=6$. Write $x\sim_3 j$ for these length-three edges. In particular
$$
  \langle f,(4-p(K_0)) f\rangle
            =\sum_{\{x,j\}:x\sim_3 j}|f(x)+f(j)|^2 .
$$

⟨2⟩1. Let $u_x=(c-q_x)_+$, $U_x=3u_x/4$, and for each site $j$ define
$$
 b_{x,j}=1+\#\{y\sim_3 x:y\ne j,\ q_y>c\},\qquad
 r_j=\sum_{x\sim_3 j}\frac{a U_x}{b_{x,j} a+U_x},\qquad
 V_j=\min(q_j,c+r_j),\qquad D'_j=q_j-V_j .
$$
Then $r_j$ is independent of $q_j$. If $j$ is high, meaning $q_j>c$, and $x$ is low, then $b_{x,j}$ counts all high neighbours of $x$ in this graph. Complete a square on each high-low edge,
$$
  a|f(x)+f(j)|^2+(U_x/b_{x,j})|f(x)|^2
       \ge \frac{aU_x}{b_{x,j}a+U_x}|f(j)|^2 .
$$
No low budget is overspent and high neighbours contribute zero to $r_j$. Since $V_j-c\le r_j$ at high sites and $V_j=q_j$ at low sites, this proves
$$
        c-V+a(4-p(K_0))\ \ge\ \tfrac14\operatorname{diag}u .        \tag{3}
$$
First use finite supports and then truncation on the domain. The clipped operator $K_0+V$ is self-adjoint on its multiplication domain containing that of $K$ since $|V_j|\le |q_j|$. All diagonal rules are measurable and local. The identity
$G=G_c-G_c D'G$ with $G_c=(K_0+V-E-i\eta)^{-1}$ holds on columns since $D'G\delta_y\in\ell^2$. Nonreal inverses are measurable by finite open exhaustion on the finitely supported core.

⟨1⟩2. **The clean diagonal.** Define the bounded operator
$$
     C=.002\,1+\gamma(d-K_0)-a(4-p(K_0)).
$$
It is strictly positive since $p(d)=4$ and $a\max_{[-d,d]}p'<1$. We show
$$
                  \langle\delta_j,C^{-1}\delta_j\rangle<8.2 .       \tag{4}
$$
This step retains the dependence on the cubic throughout, instead of just bounding its derivative.

⟨2⟩1. Put $r=4-p(K_0)$ in spectral calculus. Its spectrum lies in $[0,8]$. On the magnetic three-site fibres $p(K_0)$ is scalar with value $4-r$ and the characteristic polynomial of $K_0$ is $p(t)-(4-r)$ by A4. Equivalently, Fourier transformation in $x_2$ and the length-three coordinate of $x_1$ gives diagonal entries $-2\cos(\theta+\phi j)$ and the cyclic nearest-neighbour hopping with a phase on the wrap. Expanding the three by three determinant gives $t^3-6t+2\cos(3\theta)+2\cos(\theta')$. The plane diagonal of any bounded function of $K_0$ is constant by magnetic translations, hence equals the average of one third of the fibre trace. Denote by $\langle\cdot\rangle$ the resulting probability average on $r$ when the integrand is scalar.

⟨2⟩2. At fixed $r$, the denominator $C$ on an eigenvalue $t$ is $\gamma[d+.002/\gamma-(a/\gamma)r-t]$. Replace the expression before $-t$ by the smaller
$$
             v=d+.00197-.04451r .
$$
Indeed $1.01125\le\gamma<1.01128$ by the positive series through degree four and twice the degree-six term for the remainder. For $r\in[0,8]$,
$$
 v>\sqrt2,\qquad
 p'(v)\le16.43-.68r,\qquad
 p(v)-4+r\ge .0322+.268r+.0155r^2>0 .                             \tag{5}
$$
To check the last two estimates put $h_0=d+.00197\in(2.73402,2.73403)$, $u=.04451$. In the numerator use $p'(h_0)$ and $-6h_0u+24u^2$ for the constant and linear bounds. In the denominator use $.00197 p'(d)$, $1-u p'(h_0)$ and $3h_0u^2-8u^3$ for the three lower coefficients. This proves (5) and $v$ is above the largest root by strict increase on $(\sqrt2,\infty)$. By the logarithmic derivative of the cubic the diagonal in (4) is at most
$$
 \frac1{3\gamma}\left\langle \frac{p'(v)}{p(v)-4+r}\right\rangle
 \ \le\ \frac1{3\gamma}
        \left\langle\frac{62.6}{.12+r}-\frac{105.5}{17.2+r}\right\rangle .
$$
For the second inequality use (5) and multiply by the three positive denominators. The difference polynomial has four strictly positive coefficients, in increasing order greater than $.35,.62,.34,.015$.

⟨2⟩3. Here $\langle r\rangle=4$. The even moments of $4-r$ at order $2i$ are $\binom{2i}{i}^2$, and the odd moments vanish. Indeed the length-three translation graph gives the ordinary square-lattice return count. Allocating $2l$ horizontal steps gives $(2i)!/[l!^2(i-l)!^2]$, then sum by the coefficient of degree $i$ in $(1+x)^{2i}$. Induction by consecutive ratios gives $\binom{2i}{i}^2\le16^i/(3i+1)$ since $(2i+1)^2(3i+4)\le(2i+2)^2(3i+1)$. Thus the absolutely convergent geometric expansion gives
$$
 \left\langle\frac1{.12+r}\right\rangle
 \le\frac{1+\tfrac13\log(1/(1-16/4.12^2))}{4.12}
 <\frac{1+2.86/3}{4.12}.
$$
The logarithm comparison uses the positive exponential series through degree twelve. Jensen gives $\langle(17.2+r)^{-1}\rangle\ge1/21.2$. Substitution and $\gamma>1.011$ prove (4).

⟨1⟩3. **The column with a retained diagonal.** Conjugate $E+i\eta-K_0-V$ by $e^{k d_l(x)}$ on the left and its inverse on the right, with $d_l(x)=\operatorname{dist}(|x-j|_1,2l\mathbb Z)$ for positive integer $l$. Both multipliers are bounded at fixed $l$ and preserve the domain. The increments on nearest-neighbour bonds are $\pm1$, so by Hermiticity the real part of conjugated $K_0$ is $\gamma K_0$. By (3) the conjugated denominator has real part at least
$$
 C+\Delta\,1+\tfrac14\operatorname{diag}u ,
$$
since $3.24-c-d\gamma>.0171$. For $f=-e^{k d_l}G_c\delta_j$ the right side of the equation is $\delta_j$. By Cauchy–Schwarz in the $C$ form and (4),
$$
 \sum_x(\Delta+u_x/4)|f(x)|^2
     \le |f(j)|-|f(j)|^2/8.2\le8.2/4 .
$$
Fatou removes the fold.

⟨2⟩1. Put $\theta=k-3w/2$, $H=1+2/(e^\theta-1)$ and
$$
 d_x'=\sqrt{\Delta/(\Delta+u_x/4)},\qquad
 T_j=H^{-2}\sum_x e^{-\theta |x-j|_1}d_x'.
$$
The weights sum to one by geometric summation. Hölder with exponents $3,3/2$ now gives the deterministic estimate
$$
 \sum_x e^{w|x-j|_1}|G_c(x,j)|^s
 \le\left(\frac{8.2}{4\Delta}H^4\right)^{1/3}T_j^{2/3}
 <163.4\,T_j^{2/3}.                                                \tag{6}
$$
Use the exponential through degree four for the last comparison. The variable $T_j$ is at most one. For the later conditional integration replace $d_j'$ by one to get $\widetilde T_j\ge T_j$, independent of $q_j$.

⟨1⟩4. **An analytic one-site inequality.** Let $V_0$ be a standard real Gaussian, $M_0=(2\pi)^{-1/2}$, $A\ge2.3$, and $\xi\in\mathbb C$. Then
$$
 \frac{\mathbb E (V_0-A)_+^s |V_0-\xi|^{-s}}{\mathbb E |V_0-\xi|^{-s}}
 \le M_0\,1.966\,\exp\!\left(-\tfrac{14}5 A+\tfrac{98}{25}\right).
                                                                    \tag{7}
$$
This estimate is for a single positive ray.

⟨2⟩1. By Jensen the denominator is at least $(1+|\xi|^2)^{-s/2}$. Set $v=A+x/A$ in the numerator, $z=A(\xi-A)$, $t=|x-z|$. Then
$$
 \sqrt{1+|\xi|^2}\le\sqrt{1+v^2}+|v-\xi|
          \le A+(x+1/2+t)/A.
$$
After taking out $M_0 e^{-A^2/2} A^{-1/3}$, the remaining integral is at most
$$
 e^{5/(9A^2)}
 \int_0^\infty x^s e^{-x}\,(1/|x-z|+1/A^2)^s\,dx .
$$
Indeed $(1+(x+1/2+t)/A^2)^s\le(1+t/A^2)^s e^{s(x+1/2)/A^2}$ and the maximum of $-x^2/2+s(x+1/2)$ is $5/9$. Poles on the ray are integrable since $s<1$.

⟨2⟩2. The density $x^s e^{-x}$ on the positive ray is bounded by $h=.392$ and has mass at most $m=.904$. For the maximum use $(s/e)^s<h$ by cubing. For the mass integrate by parts one hundred times in the direction of increasing powers. Jensen under the probability density $x^{100}e^{-x}/100!$ of mean $101$ gives
$$
 \int_0^\infty x^s e^{-x}dx\le
 100!\,101^s\Big/\prod_{j=1}^{100}(j+s)<.904.
$$
For the distance to $z$ the mass through any radius $r$ is at most $\min(m,2hr)$. By integrating superlevel sets of the decreasing distance function, the integral after the exponential in ⟨2⟩1 is bounded by
$$
 2h\int_0^{b}t^{-s}(1+st/A^2)\,dt
     =3(2h)^s m^{1-s}\big(1+b/(6A^2)\big),\qquad b=m/(2h).
$$
This uses concavity on the integrand after replacing the distance law by the interval density $2h$ on $[0,b]$. Since $5/9+b/6<3/4$, it remains to bound
$$
 3(2h)^s m^{1-s} A^{-1/3}\exp\left(3/(4A^2)-(A-14/5)^2/2\right).
$$

⟨2⟩3. The logarithmic derivative is $14/5-A-1/(3A)-3/(2A^3)$. It is strictly decreasing for $A\ge2.3$ since $1/(3A^2)+9/(2A^4)<1$. Its signs at $2.583$ and $2.585$ are positive and negative respectively. In the last display use the smaller endpoint for $A^{-1/3}$ and $3/(4A^2)$ and the larger for the negative square. Cubing and bounding the exponential by its series through degree sixteen plus twice the next term gives less than $1.966^3$. Restoring the Gaussian factor proves (7) by completing the square.

⟨2⟩4. Conditional on the exterior of $j$, the Schur formula gives $G_{jy}$ with a constant numerator over $\lambda v_j-\zeta$ for a fixed complex $\zeta$. Apply (7) at $A=5(c+r_j)$ to $D'_j=(q_j-c-r_j)_+$, using $\widetilde T_j$ in (6). The constant obeys $\lambda^s M_0\,1.966\,e^{-14c+98/25}<.02159$ by $M_0<.399$ and the positive exponential series. Hence
$$
 \mathbb E T_j^{2/3}|D'_j G_{jy}|^s
 \le .02159\,\mathbb E e^{-14 r_j}\widetilde T_j^{2/3}|G_{jy}|^s .   \tag{8}
$$
Zero conditional numerators are allowed.

⟨1⟩5. **Two averages under the same tilted law.** Tilt by $|G_{jy}|^s$ divided by its mean if that mean is nonzero. The mean is finite at fixed height. Denote the tilted expectation by $\mathbb E_*$. At an arbitrary site $x$ the one-site conditional law under the tilt has density proportional to $e^{-v^2/2}|c_1v+c_2|^s/|v-z'|^s$ by the rank-one inverse formula. The numerator is nonzero as a polynomial almost surely under the tilt. By A4 the upper percentages for $|v|>i/8$, $i=4,\ldots,23$, are
$$
    93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8 .
$$
Use these as $p_i$ with $p_3=100$. For an increasing nonnegative bounded function of $|q_x|$ its conditional expectation is bounded by the discrete average $\mathcal A$ placing mass $(p_{i-1}-p_i)/100$ at $i/40$, $4\le i\le23$, and $.08$ at $+\infty$ with the limiting value there. This follows by rounding up and using the upper tails. It holds given every other coordinate, with no joint independence assertion.

⟨2⟩1. First,
$$
 \mathbb E_* e^{-14r_j}\le
 \sum_{i=0}^3\binom3i (1/4)^i(3/4)^{3-i}\beta_{1+i}^4<.3581,
\qquad
 \beta_l=\mathcal A\left[
    \left(\sum_{n=0}^6\frac{(14aU/(la+U))^n}{n!}\right)^{-1}\right],
 \quad U=3(c-|q|)_+/4.                                             \tag{9}
$$
Indeed none of the four counts uses any of the four neighbours since there are no triangles in the length-three graph. Replace $U_x$ by the smaller $3(c-|q_x|)_+/4$ and integrate the four conditional laws successively using the increasing majorant. This gives the mean of the product of the four $\beta_{b_{x,j}}$. Hölder bounds it by the maximum of the fourth moments. Each count is one plus three high indicators, each having conditional probability at most $1/4$ since $5c=2.3>18/8$. The function $\beta_l$ increases in $l$. Integrating one indicator at a time with the uniform conditional bound gives the binomial expression even if counts overlap. The last comparison is rational.

⟨2⟩2. The second average uses the retained diagonal in (6). Apart from the site $j$, four neighbours and eight second neighbours in the length-three graph, every summand of $\widetilde T_j$ uses a variable absent from $r_j$. Therefore
$$
 b_0=\mathcal A\left[\sqrt{\frac{\Delta}{\Delta+(c-|q|)_+/4}}\right]
                 \le .65754,\qquad
 \mathbb E_*[e^{-14 r_j}\widetilde T_j]
       \le \big(b_0+(1-b_0)13k^2/4\big)\mathbb E_* e^{-14r_j}
       \le .683\,\mathbb E_* e^{-14r_j}.                            \tag{10}
$$
For the first bound round each square root upwards by at most $10^{-6}$ before summing. For the second, integrate just the variable $q_x$ in a summand outside the thirteen sites. The conditional expectation of $d_x'$ is at most $b_0$ by the majorant. Inside use one. The total normalized weight of the thirteen sites is at most $13/H^2\le13k^2/4$ because $1/H=\tanh(\theta/2)\le k/2$. Apply Tonelli to the nonnegative sum. Concavity under the additional weight $e^{-14 r_j}$ now gives
$$
      \mathbb E_* e^{-14 r_j}\widetilde T_j^{2/3}
                             \le .3581\cdot .683^{2/3}.             \tag{11}
$$
A product of separately tilted averages without removing the thirteen sites would not give (10).

⟨1⟩6. **Absorption.** For fixed nonzero height the unweighted $s$-power sum of a full column is finite uniformly in the field. Indeed conjugate with the same folded distance at exponent $\log(1+|\eta|/8)$. The change of hopping norm costs at most $|\eta|/2$ by row and column sums. The Neumann series bounds the conjugated inverse norm by $2/|\eta|$. Apply Fatou and Hölder as in step 3 with zero target weight. Put $Z_l=\sum_x e^{w\min(|x-y|_1,l)}\mathbb E|G_{xy}|^s$. The intermediate sum for $G_cD'G$ converges absolutely by Cauchy–Schwarz. Subadditivity at $s<1$, Tonelli and $\min(|x-y|_1,l)\le |x-j|_1+\min(|j-y|_1,l)$ allow (6) to be applied before averaging. Then (8) and (11) give
$$
   Z_l\le163.4+163.4\cdot .02159\cdot .3581\cdot .683^{2/3} Z_l
       \le163.4+.98 Z_l .
$$
Monotone convergence and $163.4/.02=8170$ prove (1). By A3 this gives pure point type on the indicated exterior, using countably many bounded energy intervals and absence of fixed endpoint atoms by A1.

⟨1⟩7. **Atomic mass.** Use the trial
$$
 \psi=\big[1+A K_0+B(K_0^2-4)+F p(K_0)\big]\delta_o,\qquad
 A=.43,\quad B=.14,\quad F=.044 .
$$
The four terms before their coefficients have disjoint supports on Manhattan radii $0,1,2,3$ with $1,4,8,4$ entries of modulus one respectively. For radius two the four returns cancel, each axial entry has a single path and each corner has modulus $|1+e^{i\phi}|=1$. At radius three use step 1. Successive radii alone couple, with $K_0(K_0^2-4)=p(K_0)+2K_0$. Thus
$$
 U_2=1+4A^2+8B^2+4F^2,\quad U_4=1+4A^4+8B^4+4F^4,\quad
 U_K=8A+16AB+8BF
$$
are the squared norm, fourth-power sum and clean quadratic form. The random quadratic form contribution is centred Gaussian of variance $\lambda^2 U_4$. The positive Rayleigh test succeeds at level $3.24$ with probability $\mathcal Q(t)$, where $\mathcal Q$ is the standard normal upper tail and
$$
              8<t=5(3.24U_2-U_K)/\sqrt{U_4}<8.05 .
$$

⟨2⟩1. Use magnetic translates in open squares, requiring the whole support to fit. For distinct centres the standardized random terms have correlation at most $(2A^2+U_4-1)/U_4<.45$. Indeed the two central terms of the scalar product of squared profiles are at most $A^2$ each. The rest cost at most $U_4-1$ by Cauchy–Schwarz. Joint success therefore costs at most $e^{-8^2/1.45}< e^{-44}$ by the Gaussian exponential bound for the sum. Keep successes with no other success within Manhattan distance seven, discarding at most $112 e^{-44}$ in probability for each centre by the union bound. Distinct retained supports are disjoint and joined by no hopping bond. The quadratic form therefore exceeds $3.24$ times the squared norm on their span away from zero. By the min-max principle the positive eigenvalue count above $3.24$ is at least the retained count. Checkerboard conjugation and Gaussian symmetry give the negative count in expectation.

⟨2⟩2. The expected normalized eigenvalue count tends to the plane site mass of this exterior. For any sequence of sites receding from the boundary, recenter the boxes by magnetic translations and couple to the original field. Extend outside by the exterior diagonal. On each finite core vector the operators eventually agree with the plane operator. Strong resolvent convergence follows by testing on the dense image of the core under $K-i$ and using the uniform inverse bound. The site measures converge weakly since the limit has full unit mass. Neither boundary energy is an atom almost surely by A1. Bounded convergence gives convergence in expectation along every such sequence, hence uniformly as boundary distance increases. Strips of fixed width have vanishing relative area, also for the eligible trial centres. Thus
$$
 \mathbb E\mu_o(\{|E|\ge3.24\})
       \ge2\big(\mathcal Q(8.05)-112 e^{-44}\big)>e^{-34.8}.
$$
Indeed integration by parts gives $\mathcal Q(t)\ge M_0 e^{-t^2/2} t/(1+t^2)$ for $t>0$. At $8.05$ use $M_0>.398$ and the positive exponential series through degree nine for $34.8-8.05^2/2$ to obtain $2\mathcal Q(8.05)e^{34.8}>1.06$. Also $224 e^{-9.2}<.04$ by the series through degree sixteen. This proves (2).

⟨1⟩8. **QED** by ⟨1⟩1–7. In particular $e^{37.5-34.8}>10$ by the positive series through degree four. This is a gain in a small lower bound. The first missing input for full mass is still control of the remaining three windows, for instance the vanishing overlap in [MASS Proposition 13](../proofs/MASS.md#proposition-13-quantitative-composition-and-exact-missing-inputs).
