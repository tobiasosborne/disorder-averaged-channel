# The upper tail on the magnetic Gaussian plane

Campaign 8. Working proof, unrefereed. This file does not change any status in
[the graph](../../../../dag.md). The [referee list](../../REVIEW58.md#6-statements-that-may-enter-the-record-as-accepted)
and its [computer qualifications](../../REVIEW58.md#0-executive-finding) take precedence over transcriptions.
The results of Campaigns 6 and 7 remain drafts.

## 1. Problem and conventions

Use the infinite plane throughout, hopping time $u=Jt$, $o=(0,0)$,
$K=K_0+q$, $K_0=-A_{2\pi/3}$ with Landau gauge as in [the project goal](../../../../NORTH_STAR.md),
$q_x$ independent $N(0,1/25)$. Write $W=5/\sqrt{2\pi}$, $P_I=\mathbf1_I(K)$,
$U_u=e^{-iuK}$, $B_R=\{x:|x|_\infty\le R\}$ and
$\mathcal T(F)=\mathbb E\langle \delta_o,F\delta_o\rangle$.
For Borel $I$ and integer $R\ge0$ set
$$
 D_R(I)=\mathcal T(P_I)-\sum_{x\in B_R}\mathbb E\sum_{e\in I}|P_{\{e\}}(x,o)|^2,
 \qquad D(R)=D_R(\mathbb R).
$$
All point sums use spectral atoms of the sample. In particular
$D_R(I)=\mathcal T(P_I P_{\rm c})+\sum_{x\notin B_R}\mathbb E\sum_{e\in I}|P_{\{e\}}(x,o)|^2$
by orthogonality and Tonelli, with $P_{\rm c}$ the whole continuous projection.
The first term cancels from any annular difference. In this draft a claim about an
annulus alone makes no assertion of full mass. The target is $D(R)=A_*R^{-a}+O(R^{-a-\delta})$
with $A_*,a,\delta>0$ including the first term. In particular it would imply $P_{\rm c}=0$
almost surely by positivity, covariance and the countable basis.

The [previous transport test](../../campaign7/notes/current-transport.md) concerns
$M_2(u)=\sum_x |x|_2^2\mathbb E|U_u(x,o)|^2$ and
$I(d)=\int_{\mathbb R}\mathbb E\|\chi_{B_d^c}P_{(-\infty,E]}\delta_o\|^2\,dE$.
Time is measured at fixed hopping before spatial scaling. A time exponent, a Fermi
tail exponent and an exponent of $D$ require separate arguments. The
[previous forced-vector test](../../campaign7/proofs/MASS.md#proposition-13-quantitative-composition-and-exact-missing-inputs)
uses free outer rows on the deletion. The [first passing size](../../campaign7/notes/windows.md)
uses failure probabilities at deterministic energies. These reductions motivate the
investigation. No passage of any one of these tests is an initial hypothesis.

## 2. A clean inverse used as a clipping rule

The following argument is independent of the warning-set and time-averaging drafts.
In particular it works with the signs of both clean gaps and uses no numerical
tilted-law enclosures. Let $d=1+\sqrt3$, $p(t)=t^3-6t$.

**Lemma 1 (the comparison).** Suppose $b>d$, $c\ge0$ and $H=b+c$.
Put $T=(b-K_0)^{-1}$ and $a_x=|T(x,o)|$ for $x\ne o$. Take any
$m>0$ with $m\ge T(o,o)$ and define
$$
 r_x=(q_x-c)_+,\qquad L_j=\sum_{x\ne j}a_{x-j}r_x,\qquad
 D_j^+=\left(q_j-c-\frac{(1-L_j)_+}{m}\right)_+.                  \tag{1}
$$
Then $K_0+q-D^+\le H$ in the form sense. One can also use any upper
bounds on the $a_x$ giving a summable family.

For the bounded positive gap take
$\sqrt3-1<b_1\le H_1<H_2\le b_2<2$.
Use (1) with $b=b_1$, $c=H_1-b_1$ to form $D^+$. Form $D^-$ by (1)
with $q$ changed to $-q$, $c=b_2-H_2$ and $T=(K_0-b_2)^{-1}$,
with its own choices of $m,a$. Then
$$
             \operatorname{spec}(K_0+q-D^++D^-)\cap(H_1,H_2)=\varnothing .
                                                                    \tag{2}
$$
The positive diagonal upper bound $m$ need not bound the absolute value of a
negative diagonal. All assertions hold almost surely for the plane.

**Proof.**

⟨1⟩1. On the plane the cubic $p(K_0)$ is minus the sum of ordinary translations
by the four axial vectors of length three. Indeed each straight triple has
product $-1$ since $3\phi=2\pi$. Three orders of two parallel steps and
one perpendicular step cancel by the sum of the three cube roots of unity.
For a displacement of one lattice unit the collinear paths, adjacent
perpendicular backtracks and two detours multiply the one-step coefficient
by $3+4+2\cos\phi=6$. This proves the identity and hence the indicated
clean gaps by $\|p(K_0)\|\le4$. The same proof holds on tori with sides
multiples of three greater than six. The polarities used here and below refer
to the sign of the diagonal perturbation.

⟨2⟩1. The clean inverse is
$$
 (b-K_0)^{-1}=(b^2+bK_0+K_0^2-6)(p(b)-p(K_0))^{-1}.                 \tag{3}
$$
The geometric series for the second factor converges absolutely in the sum of
the moduli in a column since $|p(b)|>4$. Its finite partial sums agree near the
origin with the torus partial sums for all sufficiently large sides. Thus the
inverse entries are limits of torus entries at each fixed pair of sites. Magnetic
translations preserve the diagonal and the moduli. All $L_j$ are finite
simultaneously almost surely by finite expectation and countability.

⟨1⟩2. Write $r'_j=r_j-D_j^+$. Then $0\le r'_j\le 1/m$, and whenever
$r'_j>0$,
$$
               m r'_j+\sum_{x\ne j}a_{x-j} r'_x\le1 .              \tag{4}
$$
Indeed $L_j<1$ there and $r'_j\le(1-L_j)/m$. The matrix
$\sqrt{r'} T\sqrt{r'}$ is bounded above by the identity. To see it on
finite vectors, bound each unordered off-diagonal pair by
$a_{x-j}(r'_x|f_j|^2+r'_j|f_x|^2)$ and sum over the active sites. The
diagonal uses $T(j,j)\le m$. The same argument applies to the reversed
sign. Sites with zero retained excess have no row in this comparison.

⟨1⟩3. For $b>d$ the clean inverse is positive. Its square root times
$\sqrt{r'}$ has norm at most one by step 2, so the reversed product has
the same bound. Conjugating $T^{1/2} r' T^{1/2}\le1$ by $T^{-1/2}$
gives $K_0+r'\le b$. Now $q-D^+\le c+r'$ pointwise, proving the first
assertion. The clipped diagonal is bounded above and can be unbounded below.
The multiplication domain contains the domain of $q$ and finite supports form
a core by truncation, also after bounded hopping.

⟨1⟩4. In the gap put $V=q-D^++D^-$, so
$-c_2-r'_-\le V\le c_1+r'_+$, with $c_1=H_1-b_1,c_2=b_2-H_2$.
The two removed parts occur on disjoint site events. Here $V$ is bounded.
Restrict $V$ to any fixed finite support $F$, setting it to zero elsewhere.
Use the same support for the two retained excesses in the comparison.
For $0<\epsilon<1$ multiply all three diagonal functions by $1-\epsilon$.
On a torus sufficiently large for $F,\epsilon$, step 2 and the entrywise
convergence in step 1 give
$$
  (1-\epsilon)\sqrt{r'_{\pm,F}}\,T_{\pm}^{\rm tor}
                    \sqrt{r'_{\pm,F}} < 1 ,
$$
since the only nonzero block has the fixed finite size of $F$.

⟨2⟩1. The number of eigenvalues below a point of the clean gap is constant
throughout that gap on this torus. Adding $t(1-\epsilon)r'_{+,F}$ to
$K_0^{\rm tor}$ cannot create an eigenvalue at $b_1$ for any $0\le t\le1$.
Otherwise applying the clean inverse to the eigenvalue equation and multiplying
by $\sqrt{r'_{+,F}}$ would contradict the strict bound above. This multiplied
vector cannot vanish because the unperturbed inverse exists. For
$-t(1-\epsilon)r'_{-,F}$ at $b_2$ the reversed inverse gives the same
conclusion. Continuity of the ordered eigenvalues thus keeps the count fixed.

⟨2⟩2. By finite-dimensional min-max, after adding $(1-\epsilon)V_F$,
the eigenvalues in the lower group are at most $b_1+c_1=H_1$, and the
upper group lies at or above $b_2-c_2=H_2$. This uses the two separate
operator comparisons, allowing the two signs to coexist. For a finite vector
and $s\in(H_1,H_2)$ the norm of the torus operator minus $s$ on that vector
is at least $\min(s-H_1,H_2-s)$ times the vector norm. Take the torus so
large that the support and all hopping neighbours embed without wrapping.
This proves the same inequality on the plane, first at fixed $F,\epsilon$.
Let $\epsilon\downarrow0$ and take $F$ containing the test support.
Density and self-adjointness give (2).

⟨1⟩5. **QED** by steps 1–4. In particular (2) uses no assumption about
Dirichlet boundary states in a clean gap.

## 3. Gaussian costs for the comparison

The constants in this section are scalar. Let $0<s<1$, $M=1/\sqrt{2\pi}$,
$\varphi(v)=M e^{-v^2/2}$ and $Q(t)=\int_t^\infty\varphi(v)dv$.
For $h,l>0$ define
$$
 \mathcal R_s(l,h)=
    \frac{(2h)^s l^{1-s}}{1-s}
      \left(1+\frac{s(1-s)}{2-s}\frac{l}{2h}\right).
$$
For $u,A>0$ set
$$
 \begin{aligned}
 b_*&=e^{-Au+u^2/2} Q(A-u),&
 l_0&=b_*-Q(A),& l_2&=l_0+u^2 b_*+u\varphi(A),\\
 c_*&=u-A+s,& x_*&=(c_*+\sqrt{c_*^2+4})/2,\\
 l&=l_0(1+l_2/l_0)^s,\qquad&
 h&=\varphi(A)(1+A^2)^s\min\{e^{(c_*)_+^2/2},\,
                          u x_*e^{c_*x_*-x_*^2/2}\},\\
 J_s(u,A)&=\log(1+e^{.65s}\mathcal R_s(l,h)).
 \end{aligned}                                                       \tag{5}
$$
In the estimates below $l,h$ can be replaced by upper bounds. For $h$ this convention
means to run the integral comparison with the larger height, as distinct from
asserting monotonicity of the displayed formula in both variables.

**Lemma 2 (one variable).** For a standard real normal $v$ and a weight
$F=|\alpha v+\beta|^s/|v-z|^s$, $\alpha,\beta,z\in\mathbb C$,
$(\alpha,\beta)\ne(0,0)$, write $\mathbb E_F f=\mathbb E(Ff)/\mathbb EF$.
Then for $0\le u'\le u$ and $A>0$,
$$
      \mathbb E_F e^{u'(v-A)_+}\le
               \exp[(u'/u)J_s(u,A)] .                               \tag{6}
$$
When the numerator is constant, for all real $A'$ and $T>0$,
$$
 \lambda^s\mathbb E_F (v-A')_+^s
  \le C_s(T)\,e^{-TA'+T^2/2},\qquad
 C_s(T)=\lambda^s M (1+T^2)^{s/2}e^{s^2/2}
             \mathcal R_s(T^{-1-s},(s/(eT))^s),\quad \lambda=1/5 .  \tag{7}
$$
The same upper bounds hold for $F=1$.

**Proof.**

⟨1⟩1. A density $g\ge0$ on $\mathbb R$ of mass at most $l$ and height at
most $h$ has mass at distance at most $r$ from any $z\in\mathbb C$ bounded
by $\min(l,2hr)$. Integration of superlevel sets, including the constant
part, gives
$$
 \int g(v)(1+|v-z|^{-1})^s dv
 \le 2h\int_0^{l/(2h)} t^{-s}(1+st)\,dt=\mathcal R_s(l,h).
$$
This uses concavity of $(1+t)^s$ on the dominating interval. It is valid also
when $g$ vanishes almost everywhere.

⟨1⟩2. The normalising denominator obeys
$$
 \mathbb EF\ge e^{-.65s}
       (|\alpha|^2+|\beta|^2)^{s/2}(1+|z|^2)^{-s/2}.                 \tag{8}
$$
For constant numerator omit the exponential loss. Indeed the denominator
inside the weight uses Jensen's inequality for $\log$ and
$\mathbb E|v-z|^2=1+|z|^2$. For the numerator it suffices to show
$U(b):=\mathbb E\log|v-b|\ge\tfrac12\log(1+b^2)-.65$
for real $b$. Passing to $b+i c$ then follows by Jensen applied to the
convex function $t\mapsto\frac12\log(e^{2t}+c^2)$. Scaling gives the
claim for any nonzero affine numerator by Jensen for the exponential.
All logarithms used here are integrable since a log singularity is locally
integrable and the tails are Gaussian.

⟨2⟩1. Write $U(b)=\int\log|x|\,\varphi(x-b)dx$. Differentiation twice on
compact $b$ intervals is dominated by an integrable Gaussian times a
polynomial and $|\log|x||$. Integration by parts with
$x\log|x|\to0$ at zero gives $U''+bU'=1$ and $U'(0)=0$.
The function $b/(1+b^2)$ has derivative plus $b$ times itself at most
one, so $U'(b)\ge b/(1+b^2)$ for $b\ge0$ by the integrating factor
$e^{b^2/2}$. Evenness handles $b<0$.

⟨2⟩2. One has $U(0)=-(\gamma_{\rm E}+\log2)/2>-.65$, with
$\gamma_{\rm E}=\lim_n(\sum_{k=1}^n1/k-\log n)$.
For detail, $v^2/2$ has the gamma density with parameter $1/2$.
The logarithmic derivative of its normalising integral at parameter
$y>0$ is
$\lim_{n\to\infty}(\log n-\sum_{j=0}^n(y+j)^{-1})$.
Indeed replace $e^{-t}$ by $(1-t/n)_+^n$ and integrate by parts repeatedly
to obtain $n^y n!/\prod_{j=0}^n(y+j)$, with the integral and its
derivative converging by domination. At $y=1/2$ separate even and odd
reciprocals to get $-\gamma_{\rm E}-2\log2$.
For the numerical inequality the decreasing harmonic-minus-log sequence
at $32$ gives $\gamma_{\rm E}<.594$ and $\log2<.694$.

⟨1⟩3. By Cauchy–Schwarz in two coordinates and the triangle inequality,
$$
 |\alpha v+\beta|\le (|\alpha|^2+|\beta|^2)^{1/2}\sqrt{1+v^2},\qquad
 \sqrt{1+|z|^2}/|v-z|\le\sqrt{1+v^2}\,(1+|v-z|^{-1}).
$$
Apply (8) and step 1 with
$g(v)=(e^{u(v-A)_+}-1)\varphi(v)(1+v^2)^s$.
The mass and second moment before the factor $(1+v^2)^s$ are $l_0,l_2$
in (5) by completing the square and integrating the Gaussian tails by
parts. Concavity bounds the mass after this factor by $l$.
Writing $v=A+x$, $x\ge0$, use $1-e^{-ux}\le\min(1,ux)$ and the
derivative bound $|(\log(1+v^2))'|\le1$ to dominate $g$ by
$\varphi(A)(1+A^2)^s \min(1,ux)e^{c_*x-x^2/2}$.
Maximising the two functions separately yields $h$ in (5).
Thus the expectation of the excess over one is bounded by
$e^{.65s}\mathcal R_s(l,h)$. Hölder gives the fraction $u'/u$
in (6).

⟨1⟩4. With constant numerator use only the second pointwise inequality
of step 3 and the sharper normalisation in (8). For $x=v-A'>0$ write
$\varphi(v)=e^{-TA'+T^2/2}\varphi(v-T)e^{-Tx}$.
The product $(1+v^2)^{s/2}\varphi(v-T)$ is at most
$M(1+T^2)^{s/2} e^{s^2/2}$ by the same logarithmic derivative bound
and completing the square. The remaining density $x^s e^{-Tx}$
has height $(s/(eT))^s$ and mass $\Gamma(1+s)T^{-1-s}\le T^{-1-s}$
by concavity under the exponential probability law. Apply step 1,
which proves (7). For $F=1$ omit the factor involving the pole in
these arguments, or take an imaginary pole tending to infinity after
multiplying the weight by its modulus to the power $s$.

⟨1⟩5. **QED** by steps 1–4.

**Lemma 3 (an entire column).** For either choice of sign in Lemma 1,
divide the nonzero displacements into finitely many classes $C_i$, with
$\max_{x\in C_i} a_x\le h_i$, $\sum_{x\in C_i}a_x\le l_i$,
$h_i>0$. At every nonreal spectral variable $z$, with
$G=(K-z)^{-1}$ and $A=5c>0$, any $T>0$ gives
$$
 \begin{aligned}
 \mathbb E |D_j^\pm G_{jy}|^s&\le b_s\mathbb E|G_{jy}|^s,\\
 b_s&=C_s(T)\exp\left[-T(A+5/m)+T^2/2+
         \sum_i (l_i/h_i)J_s(Th_i/m,A)\right].                      \tag{9}
 \end{aligned}
$$
The probability estimate uses the original (unclipped) resolvent in both
places.

**Proof.**

⟨1⟩1. For the upper sign apply one-site elimination at $j$, conditional
on all other potentials. The numerator of $G_{jy}$ is constant and the
denominator is $q_j$ minus a complex number, using the self-adjoint
deletion at nonreal $z$. The case of zero numerator is immediate. The
threshold in (7) for $D_j^+$ is
$A'=A+5(1-L_j)_+/m\ge A+5/m-5L_j/m$, independent of $q_j$.
Thus the remaining weight beyond the first two exponent terms is
$\exp((5T/m)L_j)$.

⟨1⟩2. Tilt the full probability measure by $|G_{jy}|^s$ normalised by
its mean if positive. At each site its one-coordinate conditional
density is the original Gaussian multiplied by a normalised weight of
the form in Lemma 2. Indeed the rank-one inverse formula gives an affine
numerator over an affine denominator with nonzero slope. Identically
zero sections have zero tilted measure. The residual exponent is
$\sum_{x\ne j}(T a_{x-j}/m)(v_x-A)_+$. For a finite subsum integrate
one conditional distribution at a time using (6), with
$u=Th_i/m$ on class $i$. This bounds the mean of the exponential by
the exponential of the sum in (9). Monotone convergence handles the full
lattice. This procedure never assumes independence in the tilted field.
Reflection of each Gaussian proves the negative version with the
corresponding reversed parameters.

⟨1⟩3. **QED** by steps 1–2.

## 4. An unconditional reduction of the three spectral windows

**Theorem 4 (fractional-moment bounds, unrefereed).** Put $s=1/10$.
For all real $E$ in either set of this table, every $\eta\in\mathbb R\setminus\{0\}$
and every $y\in\mathbb Z^2$,
$$
            \sum_x e^{w|x-y|_1}\mathbb E
                  |(K-E-i\eta)^{-1}_{xy}|^s \le B .                 \tag{10}
$$

| Energy set | $w$ | $B$ |
|---|---:|---:|
| $|E|\ge 3.10$ | .0001 | 510000 |
| $1.10\le |E|\le 1.60$ | .00002 | 14000000 |

All numbers are in hopping units. Below is a scalar certificate with a
[small exact check](../checks/UPPER/clip.py). It does not import the numerical
enclosures of A4. The location of the older topological lower bound retains the
computer qualifications in [REVIEW58 §0](../../REVIEW58.md#0-executive-finding).

**Proof.**

⟨1⟩1. **Three clean inverses.** The transformation $q\mapsto-q$ and
conjugation by $(-1)^{x_1+x_2}$ reduce (10) to positive $E$ with both signs of
height. For the exterior apply Lemma 1 at $H=3.085$. For the positive gap take
$H_1=1.08$, $H_2=1.62$. The table specifies the parameters of Lemmas 1–3,
with $T$ in this table the positive scalar of (7), not the operator of (3).
The last column is an upper bound in (9).

| Comparison | $b$ | $c$ | $m$ | $T$ | $b_s$ upper |
|---|---:|---:|---:|---:|---:|
| exterior | 2.89 | .195 | 1.0364 | 3.60 | .0000216 |
| lower end of gap | .84 | .24 | .4222 | 3.06 | .0000000096 |
| upper end of gap, reversed sign | 1.88 | .26 | .4525 | 2.60 | .000000047 |

⟨1⟩2. **Computing the classes for (9).** For the given $b$ write
$P=|p(b)|>4$, $\sigma=\operatorname{sgn} p(b)$, $\alpha=|b^2-2|$.
Use $g_n$ for the column at the origin of the ordinary positive inverse
$(P-A_0)^{-1}$ on the coarse lattice, where $A_0$ is the zero-flux
nearest-neighbour adjacency. Here the coarse coordinates are $n\in\mathbb Z^2$.
Put
$$
 g=g_o,\qquad j=g_{e_1}=(Pg-1)/4,\qquad
 G_0=\sum_n g_n=1/(P-4),\qquad
 H_0=\sum_k g_{(0,k)}=1/\sqrt{P(P-4)} .
$$
The series with positive coefficients gives the sum. Summing out one
coordinate gives the inverse on the line with spectral variable $P-2$,
whose diagonal is $1/\sqrt{(P-2)^2-4}$ by the decaying geometric solution
of its second-order recurrence. The clean diagonal has modulus $\alpha g$
and
$$
        g=\sum_{k=0}^\infty \binom{2k}{k}^2 P^{-2k-1} .             \tag{11}
$$
In fact the number of returns in $2k$ ordinary steps equals
$\sum_{a=0}^k (2k)!/[a!^2(k-a)!^2]=\binom{2k}{k}^2$ by the binomial theorem.

⟨2⟩1. On the coordinate half-plane $n_1\ge0$ one has
$g_n\ge g_{n+e_1}$. The difference solves the ordinary resolvent equation
with source at zero and the ghost value at $n_1=-1$ equal to the negative
boundary value at $0$ by reflection. Thus its boundary diagonal is raised by
one and all off-diagonal entries are $-1$. A negative minimum is impossible
by $P>4$, and a negative value would attain a negative minimum by summability.
This also holds in the other coordinate. In particular
$g_n\le j$ for $n\ne o$, and for any signed unit vector $e$ along an axis,
$$
                \sum_n \min(g_n,g_{n+e})=G_0-H_0 .
$$
For each line the sum of the minima omits exactly the central value.

⟨2⟩2. By the cubic (3), the moduli at the displacements $3n$,
$3n+(\pm1,\pm1)$ and $3n+e$ are respectively
$$
        \alpha g_n,\qquad g_n,\qquad |b g_n+\sigma g_{n+e}| .
$$
Indeed the long-step series on the coarse lattice has alternating signs
for $p(b)>4$ and a single negative sign for $p(b)<-4$. In the short
polynomial of (3) the diagonal is $b^2-2$, a corner entry has modulus
$|1+e^{i\phi}|=1$, and the unit and length-two straight entries out
of a coarse site are $-b$ and $1$. These are the only two paths from
different coarse sites contributing to the same axial residue.
Taking the reversed inverse does not affect the moduli.
For the axial family in a single direction the total is at most
$$
 L=(b+1)G_0-\mathbf1_{\{\sigma=-1\}}2\min(1,b)(G_0-H_0).
$$
This uses $|u-v|=u+v-2\min(u,v)$ on nonnegative numbers. The cancellation
in this estimate matters inside the gap.

⟨2⟩3. Put $a=|b g+\sigma j|$, $a'=|g+\sigma b j|$ and
$k=b+1$ for $\sigma=1$, $k=\max(b,1)$ otherwise.
The classes in order are the four nearest sites, the four axial sites of
length two, the four corners, the nonzero coarse sites, the remaining axial
residues, and the remaining corner residues. Admissible pairs of maximum and
sum in this order are
$$
 (a,4a),\ (a',4a'),\ (g,4g),\ (\alpha j,\alpha(G_0-g)),\
 (kj,4(L-a-a')),\ (j,4(G_0-g)).                                      \tag{12}
$$
For the fifth class both coarse arguments are nonzero and for $\sigma=-1$
the difference is bounded in modulus by the larger term.

⟨1⟩3. **Scalar audit.** Each group below contains three rows giving upper
values $10^5 h_i$, $10^5 l_i$, and $10^5 J_s(T h_i/m,5c)$ for the chosen
$h_i$. Use the rounded upper values of the first row as the inputs of
the third. The logarithm in (5) need not itself be evaluated.

~~~
49874  24189  16315   17308   10599    2725
199494 96755  65258  123427  259950   77724
54933  16323   9568   10325    5653    1289

16137  23156  32611   14572   11258   11258
64545  92619 130441  247174  462379  763824
17697  33861  75449   14969   10146   10146

46266  12246  29488   14073   17243    9172
185063 48982 117952  196267  786177  511645
87292   6722  28149    8148   11002    4621
~~~

⟨2⟩1. Here are closed arithmetic instructions to reproduce the inequalities.
In (11) sum through $80$ and add for an upper bound
$(16/P^2)^{81}/[P(1-16/P^2)]$ by $\binom{2k}k\le4^k$.
Insert the two bounds separately in (12), respecting subtraction. For the
two negative signs both $b g-j$ and $g-bj$ are positive. Round radicals
outward to multiples of $10^{-14}$ by powering integers. For $0\le x\le40$,
bound $e^x$ by the sum through degree $120$ and that sum plus twice term
$121$ by the successive ratios. Invert for negative $x$. Use
$.39894228<M<.39894229$, for example by the alternating sums for
$\pi/4=4\arctan(1/5)-\arctan(1/239)$ through term indices $15,16$
starting at zero. For $0\le x\le4$ use
$$
 Q(x)=\tfrac12-M\int_0^x e^{-t^2/2}dt
$$
and integrate the two exponential polynomials with alternating signs
through indices $35,36$. Their remainder signs follow by Taylor's theorem.
Use reflection when $x<0$. These arguments cover every evaluation in (5).

⟨2⟩2. Upper bound $l^ {10}=l_0^9(l_0+l_2)$ in (5) by the upper bounds
for $l_0,l_2$. In the second term for $h$ use an upper $x_*$ outside
the exponential and a lower $x_*>c_*$ within it. In step 1 of Lemma 2
use these rational bounds on the mass and height. Compare $1+e^{.65s}
\mathcal R_s(l,h)$ with the lower bound for the exponential of the third
row divided by $10^5$. Substitution in (9) gives exponents below
$-8.6744,-16.5589,-15.1124$, with prefactors below $.12578,.14602,.16971$,
respectively. This proves the last column of step 1. The check script uses
the same bounds throughout and tests the final inequalities directly as well.

⟨1⟩4. **From the clipped plane to a weighted column.** Write $K_c$ for
the clipped operator in Lemma 1, $G_c=(K_c-E-i\eta)^{-1}$. Use
$d_l(x)=\operatorname{dist}(|x-y|_1,2l\mathbb Z)$ for a positive integer $l$.
Conjugate the denominator by $e^{k d_l}$ on the left and $e^{-k d_l}$
on the right. These bounded multipliers preserve the domain. Every
nearest-neighbour increment is $\pm1$, so the real part of conjugated
$K_0$ is $\cosh(k)K_0$. The norm of the change in hopping is at most
$d(e^k-1)$ because the remaining term has entries
$\sinh(k)(d_l(x)-d_l(x'))K_0(x,x')$ on bonds, a scalar of modulus
$\sinh(k)$ times the unitary conjugate by $i^{d_l}$. Here
$\|K_0\|\le d$ by the cubic.

⟨2⟩1. For the exterior take $k=.1$, $g_*=.0013$. The real part of
the negative conjugated denominator is at least
$.015-d(\cosh k-1)>g_*$ by Lemma 1. In the gap take $k=.0065$,
$g_*=.0021$. There the unweighted inverse has norm at most $1/.020$
by (2), and $.020-d(e^k-1)>g_*$. The Neumann series gives the bound
$1/g_*$ also in this case. Thus
$\|e^{k d_l}G_c\delta_y\|\le 1/g_*$, and Fatou removes the fold.
Hölder with exponents $2/s$ and $2/(2-s)$ now gives
$$
 \sum_x e^{w|x-y|_1}|G_c(x,y)|^s
  \le g_*^{-s}\left(1+\frac{2}{e^{(sk-w)/(1-s/2)}-1}\right)^{2-s}
  < K_*,\qquad K_*=42400,\ 7600000,                                  \tag{13}
$$
respectively. The two-dimensional sum is the product of two geometric
sums. The last bounds follow by the exponential estimates of step 3
and taking tenth powers.

⟨2⟩2. Measurability of the clipped inverse follows by exhausting in
finite squares on the finite-support core. The diagonal subtractions in
Lemma 1 have modulus at most $|q_j|$. Thus for the full inverse column the
difference $D=K-K_c$ satisfies $DG\delta_y\in\ell^2$. The identity
$G=G_c-G_c D G$ on columns has absolutely convergent inner sums by
Cauchy–Schwarz. For each fixed nonzero height the full column has finite
unweighted $s$-power sum, uniformly in the field. Indeed use the same
fold with $k=\log(1+|\eta|/8)$, whose change costs at most $|\eta|/2$,
and apply the column proof with $w=0$.

⟨1⟩5. For $Z_n=\sum_x e^{w\min(n,|x-y|_1)}\mathbb E |G_{xy}|^s$
apply subadditivity at $s<1$ and the triangle inequality for the truncated
distance. By (13) on the random column at $j$, the coefficient of
$e^{w\min(n,|j-y|_1)}\mathbb E|D_jG_{jy}|^s$ is at most $K_*$ before
averaging. The sum is nonnegative, so Tonelli and (9) give
$$
 Z_n\le K_*+K_* b' Z_n,\quad
 b'=.0000216\ \text{or}\ .0000000096+.000000047.
$$
This step does not separate correlated random entries into products of
means. One has $K_* b'<1$ and $K_* /(1-K_* b')\le B$ in each case.
Monotone convergence proves (10).

⟨1⟩6. **QED** by steps 1–5. The proof tests eighteen scalar entries in
(5), without calculating any random spectra or invoking the certified
tilted percentages in the old gap proof.

## 5. Spectral mass and the part of the plateau now controlled

Let $\mathcal L_e=\{|E|\ge3.10\}$, $\mathcal L_g=\{1.10\le |E|\le1.60\}$,
$\mathcal L=\mathcal L_e\cup\mathcal L_g$. Denote the closures of the
three remaining intervals, in increasing order, by
$$
          J_1=[-3.10,-1.60],\quad J_2=[-1.10,1.10],\quad
          J_3=[1.60,3.10].
$$
The endpoints have zero site mass almost surely by one-site averaging.

**Theorem 5 (unrefereed).** Almost surely $P_{\mathcal L}=P_{\mathcal L}P_{\rm pp}$.
With $s=1/10$ and the corresponding $B,w$ of Theorem 4, for either set
$L=\mathcal L_e,\mathcal L_g$ one has
$$
 \begin{split}
 C(B,w)&=(20M\lambda^{s-1}B+1)(1+8/w)^2,\\
 D_R(L)&\le C(B,w)e^{-w(R+1)/4},\qquad
 \mathbb E\sup_{u\in\mathbb R}
    \|\chi_{B_R^c}U_u P_L\delta_o\|^2
       \le C(B,w)e^{-w(R+1)/4}.                                     \tag{14}
 \end{split}
$$
In the exterior alone,
$$
 \begin{gathered}
     \mathcal T(P_{\mathcal L_e})>4.05\cdot10^{-11}>e^{-24},\qquad
     \mathcal T(P_{\rm c})<1-4.05\cdot10^{-11},\\
     D(R)<1-4.05\cdot10^{-11}
                + C(510000,.0001)e^{-.000025(R+1)} .               \tag{15}
 \end{gathered}
$$
The estimate for the mean atomic mass in (15) exceeds the bound
$e^{-34.8}$ in the [previous exterior draft](../../campaign7/notes/exterior.md)
by a factor greater than $e^{10.8}$. This remains a small portion of the
unit launch. The time supremum in (14) is for the indicated packet.

Using additionally [REVIEW58 A5, A8–A10](../../REVIEW58.md#6-statements-that-may-enter-the-record-as-accepted)
with A4's computer qualification, the three $J_i$ have the respective
markers $c,-2c,c$ of A10 and each obeys
$$
            D_R(J_i)\ge\frac{1}{35000\max(R,8000000)^2}.           \tag{16}
$$
Retain the smaller onset $55000$ of A10 for total escape.

**Proof.**

⟨1⟩1. **Conversion at the new fractional power.** We give the details
because the referee list uses $2/3$ in its numerical bounds. At a fixed
$E$ in either set and a fixed source $y$, Fatou in (10) gives
$\liminf_{n\to\infty}\|G(E+i/n)\delta_y\|^s<\infty$ almost surely,
since the norm to this power is bounded by the sum of the entry powers.
The squared norm is increasing, so its limit is finite.
For $K^{(y)}$ on the deletion, let $h$ be the adjacency column from $y$
and put
$$
 v(z)=(K^{(y)}-z)^{-1}h,\qquad \zeta(z)=z+h^*v(z),\qquad
            G(z)\delta_y=\frac{(1,v(z))}{q_y-\zeta(z)} .
$$
Here $\|h\|=2$. At the fixed energy the deletion has no eigenvalue
almost surely by site averaging at its countably many sites. Conditional
one-site averaging holds also there by the scalar Schur formula and
integration of its Poisson kernel.

⟨2⟩1. If $\|v(E+i/n)\|$ tends to infinity, the normalised vectors
converge weakly to zero. Indeed on every spectral region a fixed positive
distance from $E$ the unnormalised vectors are bounded, and the union of
these spectral subspaces is dense by absence of an atom. Thus
$\zeta(E+i/n)/\|v(E+i/n)\|\to0$, contradicting the bounded full column
for any finite $q_y$. Monotonicity then gives a finite limiting deletion
norm almost surely in the exterior. By the spectral theorem
$v(E+i\eta)\to v(E)$ strongly as $\eta\downarrow0$, with
$(K^{(y)}-E)v(E)=h$, and $\zeta(E)$ real. These assertions are
measurable by nonreal exhaustion and countable limits. Fubini gives them
for almost every exterior and Lebesgue almost every energy in $L$.

⟨2⟩2. By [A1](../../REVIEW58.md#6-statements-that-may-enter-the-record-as-accepted)
the exceptional set for a fixed exterior has zero site spectral measure
almost surely in $q_y$. On the regular set of step 1 if $q_y\ne\zeta(E)$
the full inverse-square integral of the site spectral measure at $E$ is
finite by the Schur column. For a finite measure $\mu$ the points where
$\int|a-E|^{-2}\mu(da)<\infty$ form a $\mu$-null set. Indeed on
$[-k,k]$ with the integral bounded by $k$, each grid interval of length
$h'$ meeting the set contains at most $k(h')^2$ of the measure, and
$2+2k/h'$ intervals suffice. Let $h'\downarrow0$ and exhaust $k$.
At equality $q_y=\zeta(E)$ the nonzero vector $(1,v(E))$ solves the
eigenvalue equation. Intersect over sites to obtain the pure point
restriction. This is the plane version of the argument of REPORT58 §2B.

⟨2⟩3. For each Borel $I\subset L$ of finite length, write
$\mu_{xy}(I)=\langle\delta_x,P_I\delta_y\rangle$. Then
$$
          \mathbb E|\mu_{xy}|(I)\le
             2M\lambda^{s-1}B\,|I|e^{-w|x-y|_1}.                    \tag{17}
$$
To verify this, the site measure averaged only at $y$ has a density
bounded by $W$ by A1. Its convolution with the Poisson kernel of
width $\eta$ equals the Gaussian density of $q_y$ convolved with the
Poisson kernel of width $\Im\zeta(E+i\eta)$ and evaluated at
$\Re\zeta(E+i\eta)$. This follows by the Schur formula. The original
convolution converges in $L^1(\mathbb R)$ to the conditional density by
translation continuity and unit mass of the kernels, so along a subsequence
almost everywhere. On the regular part the density is therefore
$W e^{-\zeta(E)^2/(2\lambda^2)}$ almost everywhere. At visible atoms
the ratio of the two eigenfunction entries is the $x$ component $b_x(E)$
of $(1,v(E))$, using simplicity from A3. When this ratio has modulus at
most one, the absolute product is bounded by the site weight at $y$ times
$|b_x(E)|^s$. For the other atoms interchange $x,y$. The density is
at most $M\lambda^{s-1}\mathbb E_{q_y}|q_y-\zeta(E)|^{-s}$ by
$e^{-u^2/2}(1+u^2)^{s/2}\le1$ and Jensen. Multiply by $|b_x(E)|^s$
and use Fatou and (10) on the full column, first in the joint field and
energy integral. This costs $M\lambda^{s-1}B |I|e^{-w|x-y|_1}$
in either direction. A vanishing entry has zero product. This proves
(17) including the diagonal by the same upper estimate.

⟨1⟩2. **Spatial tails and cuts.** At distance $r=|x-y|_1$ use (17) on
$L\cap[-H,H]$ with $H=5e^{wr/2}$. The complementary variation has mean
at most $(4+\lambda^2)/H^2$ by Cauchy–Schwarz on spectral partitions,
covariance and $\mathbb E\|K\delta_y\|^2=4+\lambda^2$. The full
variation is at most one by the same partition argument, so bounds
both squared packet entries uniformly in time and sums of squared atomic
entries. Sum the resulting $e^{-wr/2}$ outside $B_R$ retaining
$e^{-w(R+1)/4}$. The remaining sum is at most $(1+8/w)^2$ by the geometric
series. This proves (14).

⟨2⟩1. For a Fermi cut at $E$ in (10) the mean absolute value of a projection
entry is bounded by
$$
         (B/(\pi s)+4)e^{-w|x-y|_1}.
$$
Indeed the symmetric height integral of the resolvent divided by $\pi$
gives $1-2P_{(-\infty,E]}$ by the spectral theorem and absence of fixed
atoms. At $|\eta|\le1$ bound the integrand in mean by
$|\eta|^{s-1}B e^{-w|x-y|_1}$. On the two outer rays for an off-diagonal
entry subtract the diagonal inverse of $q-E-i\eta$. The fold of Theorem
4 at $k=.1$ changes hopping by at most $4(e^{.1}-1)<1/2$. Thus the
conjugated inverse difference has norm at most
$8e^{.1}/|\eta|^2$ by the inverse identity. This proves the claimed bound
since $8e^{.1}/\pi<4$. Use one on the diagonal.

⟨2⟩2. Each path of cuts from an old A10 endpoint to the new endpoint
lies in one of the certified sets of Theorem 4. At any fixed cut there is
almost surely no atom by A1, so strong continuity at that cut along any
convergent sequence gives entrywise continuity in probability. A5
constancy on each path and additivity give the three markers using A10.
For any of the three interval projections the difference of the endpoint
bounds uses $w=.00002$ and $C=2(14000000/(\pi s)+4)<10^8$.
In the onset of A8, $1-e^{-w/2}\ge1/100001$ and
$100\sqrt{24C}\cdot 100001^2<e^{40}$. Thus $8000000$ suffices.
Apply A9(iii) to obtain (16). Only this step uses the earlier marker
certificate.

⟨1⟩3. **A deterministic trial at the exterior threshold.** Put $b=3.10$,
$R_0=(b-K_0)^{-1}$, $m=R_0(o,o)$, $h_0=9/8$ and
$$
      f=(1-h_0)\delta_o+h_0 R_0\delta_o/m,\qquad
      f^0=\mathbf1_{\{|x|_1\le20\}} f .
$$
This choice leaves the centre equal to one and increases all other
entries of the normalised clean inverse by the factor $h_0$.
Let $V_4=\sum_x |f^0(x)|^4$. We claim
$$
 \begin{gathered}
  1.2057<V_4<1.2068,\qquad
  |f^0(e)|<.473\ (|e|_1=1),\qquad
  |f^0(x)|<.191\ (|x|_1\ge2),\\
     5\langle f^0,(b-K_0) f^0\rangle <6.6\sqrt{V_4}.                \tag{18}
 \end{gathered}
$$

⟨2⟩1. Use (11)–(12) at this $b$ with the same $P,g,j,a,a'$.
Thus $m=(b^2-2)g$. Moreover
$$
 \|R_0\delta_o\|^2=(b^2-2)(3b^2-6)
       \sum_{k\ge0}(2k+1)\binom{2k}{k}^2 P^{-2k-2}-2b g
$$
by differentiation in $b>d$. Sum both series through $k=12$.
Writing $r=16/P^2$, bound the two tails by
$r^{13}/[P(1-r)]$ and $r^{13}(27/(1-r)+2r/(1-r)^2)/P^2$.
These give $.70344<m<.70345$ and $\|R_0\delta_o\|^2<.96525$.
The first three four-site classes have moduli $h_0(a,a',g)/m$.
The other noncentral entries are bounded by
$h_0\max((b^2-2)j,(b+1)j,j)/m<.105$. This gives the pointwise
claims. Sum the fourth powers on the first three classes and the centre
for the lower bound. For the upper bound add the square of the remaining
maximum times the remaining squared norm, using the full squared norm
$1+h_0^2(\|R_0\delta_o\|^2/m^2-1)$ before truncating.

⟨2⟩2. The exact deficit before truncation is
$1/m+(h_0-1)^2(b-1/m)$ by expanding in $\delta_o,R_0\delta_o$.
The vector $(b-K_0) f$ is supported through radius one. Hence truncating
adds only the quadratic form on the discarded tail, at most six times
its squared norm. In (3) the terms through six coarse steps have
Manhattan radius at most twenty, since the short polynomial has range
two. The remaining column has norm bounded by its absolute sum, so
$$
       \|f-f^0\|\le\frac{h_0}{m}
            \frac{b^2+4b+6}{P-4}(4/P)^7<.0047 .
$$
Substitution gives (18). The rational comparisons for this step and
the previous step are at the end of the check file.

⟨1⟩4. **Counting successes without a grid-density loss.** At each eligible
centre $j$ in an open square use the magnetic translate of $f^0$,
requiring its support to fit. The random quadratic form divided by
$\lambda\sqrt{V_4}$ is a standard Gaussian $Z_j$ because its coefficients
are the translated squared moduli. A success $Z_j>t=6.6$ suffices
for Rayleigh quotient greater than $b$ by (18). For distinct centres
their correlation is at most $.55$ for nearest neighbours, $.24$
otherwise. In the scalar product of the two squared profiles the
terms at their centres sum to at most twice $.473^2$ or $.191^2$
respectively, while the rest cost at most $V_4-1$ by Cauchy–Schwarz.
Divide by $V_4$ and use (18).

⟨2⟩1. Discard a success if any other eligible centre at Manhattan distance
through $41$ succeeds. For correlation at most $\rho$ the joint probability
is at most $Q(t\sqrt{2/(1+\rho)})$ by using the sum of the two Gaussian
variables. Thus the mean retained count per eligible centre is at least
$$
        Q(t)-4Q(t\sqrt{2/1.55})-3440Q(t\sqrt{2/1.24}).
$$
There are $2\cdot41\cdot42=3444$ possible neighbours. Retained
supports are disjoint and joined by no hopping bond. The form exceeds
$b$ times the squared norm on their nonzero span, so min-max bounds the
eigenvalue count above $b$ below by the retained count. Checkerboard and
Gaussian symmetry give the same expected count below $-b$.
Twice the displayed probability exceeds $4.05\cdot10^{-11}$ by
$\varphi(x)x/(1+x^2)\le Q(x)\le\varphi(x)/x$ for $x>0$, from one
integration by parts. The exact check uses the weaker denominator seven
on both upper tails.

⟨2⟩2. The expected eigenvalue count divided by area converges to the
mean site measure of the indicated set. To see it, recenter any
sequence of bulk sites with distance from the boundary tending to
infinity, conjugating by a magnetic translation. Couple those boxes to
the plane field, extending outside by the exterior diagonal. On the
finite-support core the operators eventually agree, so strong resolvent
convergence follows by the uniform inverse bound on the dense image
of the core under $K-i$. The site probability measures converge weakly
and neither endpoint is a fixed atom by A1. Bounded convergence thus
gives convergence in mean along every such sequence, hence uniformly as
the boundary distance increases. Strips of fixed width have vanishing
relative area, including the strip of ineligible centres. This limiting
argument uses single spectral counts only. There is no finite diagonal
ensemble limit. The resulting lower bound and (14), by additivity,
give (15).

⟨1⟩5. **QED** by steps 1–4. In particular with $w_*=.00002$,
$B_*=14000000$, the exact remainder estimate is
$$
 0\le D(R)-\sum_{i=1}^3D_R(J_i)
      \le 2 C(B_*,w_*)e^{-w_*(R+1)/4}.
$$
The components still include all continuous mass. This result gives
no rate of decrease for their sum.

## 6. Stopping point (incomplete)

The common gap is control on the three $J_i$. I have no proof of a vanishing
first-warning survivor length there, summability of the dyadic deletion
increments from MASS Proposition 13, or a sublinear time mean of $M_2$.
There is no unconditional positive power for the total $D$ in this argument.

One unfinished direction concerned fixed-energy boundary Green kernels
$G$ and the Gram kernel $D_E=\operatorname{Im}G$. Changing $q_o$ by $t$
changes a distant diagonal by $-tG_{xo}G_{ox}/(1+tG_{oo})$. Local
approximation of diagonal random variables suggests control of this
product. The magnetic problem needs control of each direction to bound
$|D_E(x,o)|$ by this route. One direction surviving while its reverse
vanishes is unresolved. Even a result for the absolutely continuous
kernel alone would leave singular continuous mass. This paragraph is
an incomplete investigation and supplies no input to §§1–5.
