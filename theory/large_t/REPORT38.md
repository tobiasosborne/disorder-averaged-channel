# Finite-time escape at the Gaussian benchmark

## 1. Summary

All results concern instantaneous escape on the infinite square lattice, with a site launch, independent standard normal potentials and $w=\sigma/J=2309/1000$. Write $z=J|t|$. Every terminating decimal in a bound is a rational. PROVED denotes a proof submitted here for checking by a referee of the other model. The project record is maintained separately.

1. **PROVED, computer-assisted.** The enclosures in Table 1 extend the width-0.01 interval of `ft-enclosure`. Every row includes all real times in the indicated interval. No monotonicity of the escape probability is assumed.
2. **PROVED.** Six finite current correctors give upper bounds $a m+b$ on the mean of the instantaneous horizontal second moment when the mean squared time is $m$. Their coefficients, rounded upwards in units of $10^{-12}$, are in §3.1. Together with the Gaussian prefix these improve the upper curve. The comparison at six still leaves O1 open.
3. **REFUTED.** Exact shell populations at the old stopping time $s=15/8$, unit norm, the horizontal shell-current inequalities and the moment budget used here do not force even the *one-coordinate* tail at six below 0.01. An admissible continuation of the true shell masses has tail at least 0.021185342. Even after an exact prefix ending as late as $17/8$, the relaxation permits a doubled coordinate ceiling of at least 0.014545770. This is a counterexample to that relaxation, not to the conjectured Gaussian upper bound.
4. **PROVED.** For all $4\le z\le6$, $P_{10}(t)\ge 10^{-61}$. A coherent test of the single launch Gaussian selects paths with a short total dwell away from the origin. The proof sums walks by length and number of returns, including both signs. The previous uniform floor on $[4.44,6]$ was $10^{-608}$. A closed-form version gives $10^{-928}$ throughout $[6,16]$.
5. **PROVED, computer-assisted.** The seven nonzero Taylor coefficients through degree 34 are exact rationals in `scratch38/taylor34.out`. A walk-restricted remainder gives symmetric width at most 0.01 through $z=2.256$ from this polynomial alone. On short intervals it also gives numerically positive lower endpoints, listed in §4.
6. **PROVED.** A finite family of spatial barriers can distinguish stationary Hermite occupations behind the wave. Equality of weights at the shell where a count can change suffices for an exact operator inequality. An eight-class calculation in §5 quantifies its performance.
7. **REFUTED.** After removing the leading $z^{22}$ zero and normalizing at zero, escape is neither a positive Laplace mixture nor a positive Stieltjes mixture in $z^2$. The exact polynomial-square tests are in §3.5.
8. **PROVED.** Conditioning on one previously unvisited column gives a positive Volterra comparison with a strictly subunit kernel near zero lag. Its polynomial-cost interval computation gives width 0.009849552720 through 3.734375.

<!-- TABLE -->
## 2. Notation

The dictionary's $H,A,o,B_R,p_t,P_R$ retain their meanings. Gaussian averages are included in populations. Site projections below act on the physical lattice in the direct-integral Hilbert space of `ft-certificate`.

| Local symbol | Meaning |
|---|---|
| $z,w,s$ | Dimensionless elapsed time, disorder ratio and prefix stopping time |
| $j$ | Horizontal shell index $\min(11,|x_1|)$ |
| $p,e,q$ in the prefix proof | Polynomial trial wave, error $\psi-p$, positive diagonal payoff tested by the backward trial |
| $m$ in the budget | Mean squared dimensionless time |
| $A_*,\lambda,d_*$ in §3.4 | Dwell time away from the origin, positive tilt parameter, target distance 11 |
| $D_x,n,m'$ in §3.5 | Manhattan distance of a landing, hopping lengths of its two paths |

## 3. Proofs

### 3.1 Current budget and rational enclosures

**Statement.** For each Table 1 row the quoted upper endpoint bounds the interval supremum.

⟨1⟩1. **Current correctors.** In the covariant trace Hilbert space use the horizontal velocity $j_c=i[H/J,X_1]$, with the common phase suppressed, and $L=[H/J,\cdot]$. The instantaneous spectral identity of `k-moment` (a) and the sinc majorant of `z-finite-time` (b), as combined in `ft-certificate` (e), give, for every finite corrector $b$,
\[
  M_2(z)=\sum_x x_1^2p_t(x)\le z^2\|j_c-Lb\|^2+12\|b\|^2.
\]
Use the unnormalized probabilists' Hermites. A key is a displacement $r$ and a sorted multiset of Gaussian sites. Its squared basis norm is the product of the multiplicity factorials. Left hopping moves $r$ and right hopping also translates every mark. The potential difference is $w(v_r-v_o)$, and multiplication by a normal variable raises with coefficient one and lowers with coefficient its multiplicity. These are precisely the four signed pairs of hopping updates and the two signed potential updates in `current.py:action`, with $L$ scaled by 1000. The source has coefficients $+1,-1$ at the two horizontal neighbours. Coefficients of each stored corrector are integers divided by $10^{14}$. Applying the full action, coalescing keys and summing squared coefficients with their basis norms gives upper lines as follows. No projection of the residual is taken.

| Frozen corrector | Number of nonzero keys | $10^{12}a$ | $10^{12}b_0$ |
|---|---:|---:|---:|
| 7 | 53980 | 654812071405 | 1405620890971 |
| 12 | 69481 | 604790253706 | 1814193224320 |
| 16 | 53982 | 599582692342 | 1967752802075 |
| 20 | 219625 | 534242511654 | 2397832777687 |
| 28 | 69815 | 573211285579 | 2362108308037 |
| 32 | 53982 | 580929625278 | 2372752816117 |

Here $a\ge\|j_c-Lb\|^2$, $b_0\ge12\|b\|^2$. Positivity of the slope permits pausing the evolution at any earlier target time. Integration gives the line $am+b_0$ for the mean budget. Adjoin the eighteen checked lines in scratch30/currentpoly.out from ft-certificate (e). Each gives separately rounded upper bounds on these same two squared norms for one fixed trial.

⟨2⟩1. **Trading the two costs.** For each rational pair $(A,B)$ in sinc.out,
\[
 \sinc^2 x\left(A^{-1}+4x^2/B\right)\le1\qquad (x\in\mathbb R).
\]
For $u=x^2\le4$ a Taylor upper bound on the nonnegative sinc gives $\sinc^2 x\le f(u)=(1-u/6+u^2/120)^2$. This polynomial decreases on $[0,4]$. In each interval $[i/4096,(i+1)/4096]$ the checker bounds $1/f(u)-4u/B$ below by $1/f(i/4096)-4(i+1)/(4096 B)$. For $u\ge4$, $\sin^2 x\le1$ suffices when $A^{-1}\le4(1-4/B)$. The minimum of all the lower bounds is positive; round its reciprocal upwards to get $A$. For example $(A,B)=(1.01586169,10)$ passes. At spectral variable $\omega$, put $x=z\omega/2$ and apply weighted Cauchy–Schwarz to $j_c=(j_c-\omega b)+\omega b$ in the spectral representation of $L$. Multiplication by $z^2\sinc^2 x$ and the scalar inequality show that $A z^2\|j_c-Lb\|^2+B\|b\|^2$ is another admissible budget. Include the old pair $(1,12)$. Define $F(m)$ as the minimum over the resulting 216 lines $Aam+(B/12)b_0$. Each bound applies on a whole time cell before taking the minimum.

⟨1⟩2. **Prefix data.** Use the exact forward polynomial, its complete exterior residual, and the backward test of `ft-certificate` (a)–(d). In the coordinate shell norm these produce $l_j\le\|p_j(s)\|\le u_j$, $\|e(s)\|_{W_k}\le E_k$ for positive diagonal metrics $W_k$ including the identity, and $|\langle qp(s),e(s)\rangle|\le C_b$. For the old list `prefix.py` executes the independent referee's rational prefix calculation through its final metric test, using `refined.out` from the checked node. The stopping time is $15/8$. The error calculation uses upper RMS residuals on every cell and propagates them under the full dynamics, also accounting for the rounding and the backward terminal mismatch.

⟨2⟩1. **Enlarged trial.** A single additional selection round at horizon $17/8$ adds 1,400,000 exterior keys to the earlier 2,115,612. Selection uses approximate scores and provides only a list. A fresh exact calculation reconstructs its 13,681,815 active-plus-exterior reflection orbits. It uses the two scales $2^{48}$ and $2^{30}$ of `ft-certificate`, steps of $1/8$, degree 12 and sixteen steps per pass, stopping at $s=2$. The positive terminal $q$ here is exactly `refined.weights` divided by $2^{48}$. Any positive $q$ is allowed in the mixed-term test. The rational verifier checks $0<q_j<64$. The two extra radius terms of `ft-certificate` for dual-start rounding cover this choice as well. The same proof constructs a new list of endpoint metrics and bounds from the new integer trajectory.

⟨2⟩2. **Integer implementation.** `large.cpp` uses the archived orbit rules, gathers the same signed integer rows into contiguous storage, and frees construction data before the polynomial passes. For an orbit of size $o_i$, $2^{30}o_i$ is a power of two. Shifting the magnitude of the signed row sum and restoring its sign implements truncation toward zero. A second truncating division by $(k+1)8$ gives the same integer as a single division by the product, since these divisors are positive integers. The upward division of a nonnegative numerator uses its sum with the divisor minus one. Residual RMS calculations retain the exact quadratic Legendre integral and the upward norms of the remaining coefficients from `ft-certificate` (b).

⟨2⟩3. **Range checks.** The amended guards accept at most four million active orbits, seventeen million total, raising multiplicity at most 120 and orbit size at most four. The preliminary squared sum with coefficient size at most $4S$, $S=2^{48}$, is at most $4(4\cdot10^6)(4S)^2<2^{127}$. After its norm test every coefficient has norm at most $4S$. Before division a row has at most 24 contributions of magnitude at most $4(26\cdot2^{30})(4S)$. For the narrowed quotient after removal of $2^{30}o_i$, the absolute row sum is at most $4KS$ by the full-space norm/row bound with $K=4+5(\lfloor\sqrt{120}\rfloor+1)=59$; this fits a signed 64-bit integer. The truncation toward zero of an exterior coefficient decreases its norm. Thus the Legendre sum is at most $180(12KS)^2<2^{127}$, and its divided radicand is below $2^{120}$. Higher exterior coefficient norms before division are bounded by $4KS+\sqrt{4(17\cdot10^6)}$ after upward rounding. The norm of the dual start before its first guard is at most $256S$, hence shell squares there are below $2^{120}$. An inner newly computed coefficient has size at most $4KS/8$; even accumulating twelve previously checked coefficients and this entry fits signed 64-bit. The offsets count at most $6(4\cdot10^6)$ edges. The replay uses signed-overflow traps.

⟨2⟩4. **Full one-step extensions.** The third run takes all 8,341,067 keys in the complete one-step closure of the published list as active. Its new one-step closure has 26,373,694 keys. The fourth takes all 13,681,815 keys in the complete closure of the enlarged list as active, with 43,216,443 keys after the next extension. Both run to $17/8$, with 17 cells of width $1/8$ and degree 12 in each direction. The third uses the same $q$ as the second; the fourth uses the twelve positive dyadic weights in wide.weights, checked below 64. These were selected from a previous terminal payoff. The full-closure generator first enumerates the distinct neighbours of the seed list, then enumerates every edge out of the expanded list. It counts destination lengths, prefix-sums them into offsets and puts each edge once into its destination row. The compact edge code stores the signed source orbit size and multiplicity; the original integer coupling is recovered exactly. The largest observed raising multiplicity is 32. The preliminary squared sum in the larger run is at most $4(2^{24})(4S)^2=2^{126}$ and the higher-coefficient rounding term uses $\sqrt{4(54\cdot10^6)}$. The other range arguments in step ⟨2⟩3 are unchanged because the bound on $K$ holds and at most $6(2^{24})$ edges fit a signed 32-bit offset. No exterior amplitude is identified with a different occupation or vertex.

⟨1⟩3. **Continuation.** Set $\tau=T-s$ and take a piecewise Bernstein barrier with $N$ equal remaining-time cells, initial values $g_j(0)=1_{j=11}-\beta j^2$ and rates $r_i\ge0$. The tridiagonal matrix with diagonal $g'_j+r_i j^2$ and off-diagonal $c_j(g_{j+1}-g_j)$, $c_0^2=2,c_j^2=1$ otherwise, is positive semidefinite. The archived `barrier.py` proves this for each witness using integer leading minors of every Bernstein control, adding a common derivative shift with its integrated cost included in $g$. This implies, by the shell-current differentiation of `ft-certificate` (e), a tail payoff $G_j=g_j(\tau)$ plus
\[
 K_0=\beta F(T^2)+\sum_i r_i (v_i-u_i) F((u_i^2+u_i v_i+v_i^2)/3),
\]
where $[u_i,v_i]$ is the corresponding forward-time interval in $[s,T]$. For each desired time in that interval hold the state fixed after that time. Positivity of the control diagonals gives the held-state inequality and the nonnegative slopes justify the same charge. This proves an interval bound without gridding the target time.

⟨1⟩4. **Terminal test.** For rational $c\in\mathbb R$, $\mu\ge0$, $x_k\ge0$, put $h_j=G_j-c$, $D_j=\sum_kx_kW_{k,j}/E_k^2-h_j>0$. The coordinate-tail upper bound is
\[
 K_0+c+\sum_j h_j(u_j^2 1_{h_j\ge0}+l_j^2 1_{h_j<0})
  +2\mu C_b+\sum_kx_k+\sum_j (h_j-\mu q_j)^2u_j^2/D_j .
\]
Expand the squared payoff in $p+e$, use the norm-one identity for the constant part and subtract the tested cross term. In shell $j$, completing the square against $-D_j\|e_j\|^2$ gives the last sum. The cost of the subtracted metrics is at most $\sum x_k$. A deficient denominator is repaired using the identity metric, with its corresponding increase in cost. The rational checker doubles the coordinate bound by square symmetry and the union bound. Times earlier than $s$ are covered by `z-finite-time` (b) through three. Taking the maximum and then a decimal ceiling proves Table 1. The conic solver and sparse least-squares search have no role in the inequalities.

### 3.2 A shell-relaxation obstruction

**Statement.** With the exact masses at $15/8$, the coordinate floor on attainable *upper bounds* at six is 0.021185342. With an exact prefix through $17/8$, doubling a one-coordinate upper bound still cannot give less than 0.014545770.

⟨1⟩1. By the reverse triangle inequality, a true shell norm is at least $l_j-E_k/\sqrt{W_{k,j}}$ for each metric $k$. The exact comparisons in `obstruction.py` show the shells 2 through 6 have amplitudes at least $0.15,0.11,0.060,0.025,0.007$, respectively. In each shell select this magnitude in a scalar channel, leaving the other mass in a stationary orthogonal channel. Such a decomposition of nonnegative shell masses always exists, with a choice of basis or additional unused dimensions. This is an admissible test for inequalities that see only those masses.

⟨1⟩2. In shells 2 through 11 propagate these ten real amplitudes by a skew tridiagonal matrix $K$ with subdiagonal 1 and superdiagonal $-1$, and zero exterior edges. All other amplitudes stay fixed. Its edge current is bounded by twice the product of the *total* shell norms, so every shell-speed condition is satisfied, and the mass is conserved. The moving mass is $m_*=0.038874$. The derivative of the clipped second moment is at most $2\max_{2\le j\le10}(2j+1)\sum_j|u_j u_{j+1}|\le44m_*$, using $2|ab|\le a^2+b^2$. The true initial clipped moment is at most $F(s^2)$. Each line of $F(z^2)$ grows with derivative at least $44m_*$ for $z\ge s$, checked at $s$ for each line. Thus the comparison trajectory respects the entire pointwise cap, and consequently each budget $F(\mathrm{mean}\ z^2)$ used by the barriers.

⟨1⟩3. The last component of $e^{(33/8)K}u(0)$ is positive. Its degree-62 Taylor polynomial is evaluated exactly; its error is at most $(2\cdot33/8)^{63}/63!$ by the integral remainder, skew symmetry, $\|K\|\le2$ and $\|u(0)\|\le1$. Squaring the lower endpoint gives 0.012700835 for this first test. This refutes the sufficiency of this particular shell relaxation even if one removes the prefix-state uncertainty. It does not impose a lower bound of this size on Gaussian escape.

⟨1⟩4. **Stronger floor and the later prefix.** In shells 0 through 7 select amplitudes $(.10,.25,.20,.111,.063,.026,.007,.001)$, leaving the rest stationary and using zero moving amplitudes in shells 8 through 11. The same rational metric tests certify their availability at $15/8$. Use the unit skew chain on shells 0 through 11; its first edge is within the allowed $\sqrt2$. For the moving mass $m$ and its moment $M(r)$ the current formula gives $|M'|\le4\sqrt{mM}$ by writing $2j+1=j+(j+1)$ and applying Cauchy–Schwarz to the two sums. Integrating, or first differentiating $\sqrt{M+\epsilon}$, gives
\[
 M(r)-M(0)\le4r\sqrt{mM(0)}+4mr^2 .
\]
If $a_{\min}$ is the least slope of all 216 lines, the checker verifies $4m\le a_{\min}$ and $16mM(0)\le(2(15/8)a_{\min})^2$. Thus the permissible budget increase dominates this increment from any model clock time at least $15/8$. The degree-62 test now gives 0.021185342 at elapsed time $33/8$.

For a prefix ending at $17/8$, first reverse the actual Gaussian shell trajectory for $1/4$ time unit. It starts at the *exact* masses of the later prefix. Reversing edge currents preserves every absolute shell-current condition. The earlier physical times have smaller moment ceilings than the forward model clock has, since $F$ is increasing. At model time $19/8$ this trajectory has exactly the masses at physical time $15/8$. Restart the comparison just constructed and run it for $29/8$ to reach six. Its coordinate tail is at least 0.007272885, so any upper certificate obtained by doubling the optimal bound of this relaxation is at least 0.014545770. An even earlier prefix could first follow the true trajectory to $17/8$. The statement concerns the diagonal *mass and moment* constraints, without the occupation tags of §3.3 or signed current information.

### 3.3 Preserving dormant Hermite occupations

**Statement.** Shell barriers can retain finitely many occupation classes with one matching condition at each marked column shell.

⟨1⟩1. In a Hermite basis state, tag a marked shell by its total number of Gaussian quanta there, capped at a fixed integer. The joint tag is $c_*$. Assign shell $j$ a weight $g_{c_*,j}$ independent of its own tag digit, retaining dependence on the other digits. A Hermite edge changes only the tag at the particle shell. Its commutator with this weight vanishes by the matching condition. Vertical hopping preserves the tag and shell. Horizontal hopping preserves the tag, with exactly the same shell block norms as in §3.1, so it suffices to check a tridiagonal barrier for each fixed tag. The proof on finite Hermite vectors extends to the full space by the bounded horizontal commutator and the commuting within-shell evolution.

⟨1⟩2. Use common terminal penalty and rates and the maximum required common Bernstein shift at each cell; then the matching identities hold at all times. In §3.1 step 4, split each shell into its orthogonal tag sectors, keeping the old metric and backward bounds. The measured trial mass of a sector replaces $u_j^2,l_j^2$; the denominator and numerator use its own $G_{c_*,j}$. Completing the square per sector proves the claim. `groups.cpp` records the unrounded sector squares of the old forward trial before the backward multiplication. `lift.py` checks matching, every tridiagonal control and the exact reconstruction inside the previously certified shell norm ranges.

### 3.4 A lower bound from occupation time at the launch

**Statement.** For all $4\le z\le6$, $10^{-61}\le P_{10}(t)\le0.222331657$. The upper endpoint can be intersected with Table 1.

⟨1⟩1. **The test vector.** Fix the target $(d_*,0)$, $d_*=11$. The squared modulus of the mean target amplitude multiplied by $\exp(i b v_o)$ bounds its expected squared modulus from below by Cauchy–Schwarz. This test has norm one for every real $b$, so $b$ may depend on the target time. Use $b=wz+\lambda/w$, $\lambda=19$, and nonnegative time. For a path with total residence $z-A_*$ at the origin and times $l_x$ elsewhere, the Gaussian expectation of the combined phase is exactly
\[
 e^{-\lambda^2/(2w^2)}\,
 e^{-\lambda A_*-w^2(A_*^2+\sum_{x\ne o}l_x^2)/2}.
\]
Complete the square in the characteristic function at the origin and multiply the independent characteristic functions at all other sites. The bounded-hopping expansion around the unbounded diagonal is absolutely summable in norm, majorized by $\exp(4z)$, so expectation and time integration can be exchanged. Each $n$-hop path contributes $i^n$ times this nonnegative integral. The lattice is bipartite, so after removing $i^{d_*}$ all contributions are real with sign $(-1)^{(n-d_*)/2}$.

⟨1⟩2. **Counting returns exactly.** In an indeterminate $u$ let $G_0$ and $G_d$ count walks from $o$ to $o$ and to $(d_*,0)$ by length. At admissible parity their coefficients are $\binom{n}{n/2}^2$ and $\binom{n}{(n+d_*)/2}^2$ respectively, with zero at inadmissible lengths. The two diagonal coordinates $x_1+x_2,x_1-x_2$ each take a sign step, and every pair of sign steps is a lattice edge. Decomposition at the first return gives the first-return generating series $B=1-1/G_0$. Decomposition into a sequence of returns and a final nonreturning part gives $D=G_d/G_0$. Thus $c_{nk}=[u^n]B^kD$ counts paths with exactly $k$ returns to the origin and a final landing at the chosen target. The recursions in floor38.py compute these coefficients through $n=150$ and verify that summing over $k$ recovers $G_d$.

⟨1⟩3. **Reduction to one integral.** There are $k+1$ dwell segments at the origin and $q=n-k$ elsewhere. Summing the simplexes at fixed $A_*=v$ gives the weight
\[
 \frac{(z-v)^k v^{q-1}}{k!(q-1)!}\,dv,\qquad 0<v<z .
\]
Integrate the $k+1$ coordinates of total $z-v$ and $q$ of total $v$, eliminating the last coordinate of each group. Conditional on $v$, the normalized nonorigin times at distinct sites have Dirichlet parameters $d_i$ equal to the numbers of segments at these sites; the uniform segment simplex has all parameters one. Put $R=\sum (l_i/v)^2$. Simplex integration gives $\mathbb E R=\sum d_i(d_i+1)/(q(q+1))$. At least $d_*$ different nonorigin sites are visited, one for each first crossing of a new positive column. Moving a unit from a smaller non-singleton parameter to a larger one increases the numerator, and merging parameters also increases it. Its maximum subject to these constraints is attained by $(q-d_*+1,1,\ldots,1)$ of length $d_*$. Set
\[
 h_+=\frac{(q-d_*+1)(q-d_*+2)+2(d_*-1)}{q(q+1)},\qquad h_-=1/q.
\]
On a positive path Jensen gives $\mathbb E e^{-w^2v^2 R/2}\ge e^{-w^2v^2 h_+/2}$. On a negative path $R\ge1/q$ by Cauchy–Schwarz, so replacing $R$ by $h_-$ gives an upper bound on the magnitude. All paths of the same $n,k$ therefore use the same bounding exponential $e^{-\lambda v-cv^2}$, $c=w^2(1+h_\pm)/2$.

⟨1⟩4. **Remainders.** Integrate the signed terms through $n=35$ on $[0,4]$. Drop the positive terms on $[4,z]$. For the negative terms there use $(z-v)^k\le6^k$, omit the quadratic exponential and integrate up to infinity. Integration by parts gives the additional bound, per path,
\[
 (6^k/k!)\,\lambda^{-q} e^{-4\lambda}\sum_{i=0}^{q-1}(4\lambda)^i/i! .
\]
For $35<n\le150$ retain only the negative terms and bound their entire integrals by $(6^k/k!)\lambda^{-q}$. For $n>150$ the scaled integrand before the common coherent factor is at most one, so the sum of absolute contributions is at most $24^{151}/[151!(1-24/152)]$ by the geometric ratio test.

⟨1⟩5. **Directed evaluation.** Expand $(z-v)^k=\sum_{j=0}^k\binom{k}{j}(z-4)^j(4-v)^{k-j}$ on $[0,4]$. Enclose the integrals of these nonnegative coefficients on a mesh of width $1/2048$, using endpoint bounds for each monotone factor $v^{q-1}$, $(4-v)^{k-j}$ and $e^{-\lambda v-cv^2}$ separately. The checker divides the exact rational exponent at 80 decimal digits, takes both adjacent decimal numbers, evaluates correctly-rounded decimal exponentials and expands each by one further representable number. It rounds outwards again when converting to integers in units of $10^{-64}$. All polynomial products, sums and tail charges then use integers or fractions. For the resulting signed coefficient lower polynomial, take the lower endpoint of every monomial on each of 256 equal cells in $z-4$. Subtract step 4's tails. The aligned amplitude after division by the coherent factor is at least $193209\cdot10^{-21}$ throughout. Using the full lower fraction before display, squaring, multiplying by $e^{-\lambda^2/w^2}$ and adding the four disjoint symmetry-related sites gives $10^{-61}$ rounded down to a power of ten. Time reversal preserves site probabilities since $H$ is real. Repeating with $\lambda=21$ and half the mesh density gives the weaker $10^{-68}$.

⟨1⟩6. **Closed form at later times.** For $0<a\le z\le T$ and $\lambda>13$, put
\[
 b(a,T,\lambda)=2-\frac{w^2d_*(d_*+1)}{\lambda^2}
 -\frac{d_*}{\lambda a}
 -\frac{\exp[4T/(\lambda(1-16/\lambda^2))]}{1-169/\lambda^2}.
\]
Then $P_{10}(t)\ge4e^{-\lambda^2/w^2}\lambda^{-22}[b(a,T,\lambda)]_+^2$. The straight path has no return and $q=d_*$. After multiplying its integral by $\lambda^{d_*}$ the total away time has Gamma shape $d_*$ and rate $\lambda$ before truncation. Lower its Gaussian weight by $1-w^2v^2$, since $R\le1$. The dropped unweighted Gamma probability above $z$ is at most $d_*/(\lambda a)$ by Markov, and the full quadratic loss is at most $w^2d_*(d_*+1)/\lambda^2$. For the other paths use $T^k\lambda^{-(n-k)}/k!$ as the absolute integral. The sum of this majorant over *all* paths is $D(1/\lambda)\exp[\lambda T B(1/\lambda)]$ by step 2. Subtract the straight path's majorant $\lambda^{-d_*}$ before charging the others. Since $B(u)\le G_0(u)-1\le4u^2/(1-16u^2)$ and $D(u)\le G_d(u)\le u^{d_*}/(1-169u^2)$ for $0<u<1/13$, this gives the displayed bracket. The first coefficient ratio bound follows from the central binomial ratio at successive even lengths, which is at most four before squaring. For the second, the ratio before squaring is $(d_*+2k+2)(d_*+2k+1)/[(k+1)(d_*+k+1)]\le d_*+2=13$. On clearing denominators the difference is $(d_*-2)k^2+(d_*^2-2)k\ge0$.

For all $6\le z\le16$, $10^{-928}\le P_{10}(t)\le0.999944565749$ using $\lambda=104$ and the upper bound of z-retention (f) in z-table. For every $z\ge6$ take $a=T=z$ and $\lambda=8z+12$. Then $\lambda\ge60$ and $z/\lambda\le1/8$; inserting these two inequalities in the bracket gives $b>1/40$ by rational comparison and an outward exponential bound in farloop.py. Thus $P_{10}(t)\ge e^{-(8z+12)^2/w^2}/[400(8z+12)^{22}]$ for all such $z$. This lower function decreases to zero.

### 3.5 Exact time coefficients and a spatially restricted remainder

**Statement.** The coefficients through degree 34 are those of taylor34.out. There is an explicit uniform remainder whose symmetric width passes 0.01 through $2.256$.

⟨1⟩1. **Integer dynamic programme.** Apply $1000 H/J$ repeatedly to the launch in the unnormalized Gaussian Hermite basis. The four hopping coefficients are $-1000$, the raising coefficient is $2309$ and a lowering coefficient is $2309$ times the multiplicity. For a horizontal landing with $x_1\ge11$, multiply equal keys of the $n$th and $m'$th powers with their factorial weights. Multiply this scalar product by $(-1)^{(n-m')/2}\binom{n+m'}n$ when $n+m'$ is even, and divide by $(n+m')!\,1000^{n+m'}$. This is the conjugate pair of the two exponential coefficients; swapped unequal lengths contribute twice when only one ordering is visited. Odd total degrees cancel by reality. Summing over the four half-planes is exact at these degrees because a point in two requires at least 22 physical hops on each leg. Finite powers on the launch are finite Hermite vectors. The entire path expansion in step 3 also justifies identifying the formal coefficients with the true Taylor coefficients (at any one order only finitely many walks and Gaussian moments occur).

⟨1⟩2. **Safe pruning.** At intermediate step $a$ of the first power, with position $(x,y)$ and multiset $M'$, concatenate the remainder of the first leg with the reversed second leg. This path in the Hermite graph must reach a landing column at least 11 and then return to the vacuum at $o$. Remaining horizontal length is at least $11+|x-11|$, vertical length at least $|y|$, and at least $|M'|$ lowering actions are needed. These three types of actions are disjoint. Retain the key only if the sum of these bounds and $a$ is at most 34. Both legs have at least eleven actions and need only be built through 23. The largest single time layer has 655,421 keys. The leading coefficient is $4/(11!)^2$. The next coefficient divided by the leading one is
\[
 -23/144-11w^2/156 .
\]
The clean contribution comes from $J_{11}(2z)^2+J_{12}(2z)^2$ to this order. The disorder contribution comes only from the two straight eleven-hop paths. Their independent 12-component uniform dwell simplexes have mean squared difference $2(2/13-1/12)$, giving the second term. The script separately checks all seven coefficients at zero disorder against the Bessel expansion of the clean coordinate tail. For fixed requested degree the computation is finite; before pruning the crude bound is $1+6+\cdots+6^n$ keys through layer $n$, with at most six updates per retained key.

⟨1⟩3. **Remainder on the real axis.** A pair of hopping paths with lengths $n,m'$ ending at the same $x$ has time factors $z^{n+m'}/(n!m'!)$ times a phase of modulus one and the Gaussian factor
\[
 \mathbb{E}_{u,v}\exp[-w^2z^2\|\ell(u)-\ell'(v)\|^2/2].
\]
Here the two normalized dwell profiles are the site sums of independent uniform simplexes. This follows by the same Gaussian characteristic function calculation as in step 1 of §3.4, now for a difference. Absolute convergence on any compact complex-time disk follows from the majorant $\exp(8|z|+w^2|z|^2)$, since the two normalized nonnegative profiles have squared distance at most two. If $s'=n+m'\le34$, expand the Gaussian exponential through power $k-1$ with $k=(34-s')/2+1$. The real-axis remainder is bounded by the $k$th power of its nonnegative argument divided by $k!$ by Taylor's integral remainder. For $34<s'\le60$ use $k=0$ and the bound one.

⟨1⟩4. **Moment bound for a single path.** For $i>0$, Jensen with weights $\ell_u$ gives $(\sum_u\ell_u^2)^i\le\sum_u\ell_u^{i+1}$. A site's normalized dwell has moment $(a_u)_{i+1}/(n+1)_{i+1}$, with rising factorial and segment multiplicity $a_u$. A path ending at Manhattan distance $D_x$ visits at least $D_x+1$ sites. Any one site is visited at most $1+(n-D_x)/2$ times, since deleting the successive closed excursions between its visits removes at least two hops per repeat. To maximize the sum of the rising factorials, transfer units to the largest unsaturated bins until they saturate. The one-unit increase is increasing in the bin size. Extra nonempty bins beyond $D_x+1$ can be emptied by transfers to bins below the cap; the total capacity of $D_x+1$ bins is at least $n+1$ here since $D_x\ge11$. This gives exactly the function mom in remainder.py, also taking moment zero to be one. By $\|\ell-\ell'\|^2\le\|\ell\|^2+\|\ell'\|^2$, binomial expansion and independence give the sum of products of the two bounds for moment $k$.

⟨1⟩5. **Summation.** The number of $n$-hop walks to $(x,y)$ is $\binom{n}{(n+x+y)/2}\binom{n}{(n+x-y)/2}$ at admissible parity, by the two sign coordinates. Sum step 4 over lengths and exterior endpoints, allowing double counting of corners in a positive upper bound. Multiply by $(w^2/2)^k/(k!n!m'!)$ and $z^{s'+2k}$. Beyond total length 60 use the absolute tail $(8z)^{61}/[61!(1-8z/62)]$ for $8z<62$, by summing the unrestricted four hopping choices on each leg and bounding a geometric series. All terms increase in nonnegative $z$. The exact last passing thousandth of this symmetric-width test is 2.256, with the next failing. The bound is used with the degree-34 polynomial, before intersecting with any other enclosure.

⟨1⟩6. **A test of Padé bracketing.** Define $f(s)=P_{10}(\sqrt{s}/J)/(c_{22}s^{11})$, with $c_{22}=4/(11!)^2$ and $f(0)=1$. Write $f(s)=\sum d_i s^i$. For a positive Laplace representation $\int e^{-s y}\,d\mu(y)$, $y\ge0$, the moments must be $m_i=(-1)^i i!d_i$. Indeed for $s>0$ differentiation under the integral is justified by exponential domination, and monotone convergence as $s\downarrow0$ identifies the finite derivatives with moments. But with $p(y)=y^2-19y/20+6/29$, exact summation gives $\sum p_i p_j m_{i+j}<-0.000179$. For a positive Stieltjes representation $\int(1+s y)^{-1}\,d\mu(y)$ the same differentiation and monotone limit give moments $n_i=(-1)^id_i$, and $n_2-n_1^2<-0.136$. The mass is one in either case. These contradictions already arise from coefficients through degrees 30 and 26 respectively. They rule out these positivity justifications even on a right neighbourhood of zero. They go beyond ft-positivity, which considered the unfactored escape.

### 3.6 A positive comparison using independent new columns

**Statement.** A Volterra recursion with a nonnegative kernel uses a strictly subunit return bound for short time differences. On the mesh used here it gives, for all $0\le z\le3.734375$, $0\le P_{10}(t)\le0.009849552720$.

⟨1⟩1. Let $f_j(v)$ be the column-$j$ amplitude in the evolution restricted to $x_1\le j$, and $a_j(v)$ its norm including disorder expectation. Start with $a_0\le1$. Add column $j$ to the previous half-plane. Duhamel expresses $f_j(t)$ as the projection of $i\int_0^t U_{\le j}(t-v)I_j f_{j-1}(v)\,dv$, with $I_j$ the isometry across the boundary. Drop the projection before squaring its norm. Unitarity leaves the return propagator on column $j$ at time difference $u-v$. Condition on all fields except the fresh column, of which $f_{j-1}$ is independent. A uniform conditional operator-norm bound $k(|u-v|)$ for that averaged return gives
\[
 a_j(t)^2\le\int_0^t\!\int_0^t k(|u-v|)\,a_{j-1}(u)a_{j-1}(v)\,du\,dv .
\]
This follows by Cauchy–Schwarz over the remaining fields. At the final cut add the whole region $x_1\ge11$ instead of one column and project onto that region. The same formula holds for the half-plane norm, with the return at column 11 of the full lattice.

⟨1⟩2. Write $D(v)=e^{-w^2v^2/2}$. The one-column averaged return differs from $D(v)$ times clean vertical propagation in operator norm by at most $(1-D(v))(e^{2v}-1)$. In the vertical hopping expansion each word has Gaussian weight between $D(v)$ and one, the zero-hop word agrees exactly, and the sum of absolute nonzero word weights before Gaussian averaging is bounded by $e^{2v}-1$. This sharpens the factor used in the one-column calculation in z-finite-time (a). Coupling the column to other columns changes its compressed return by at most $c^2v^2/2$, with $c=1$ for the last column of a half-plane and $c=\sqrt2$ for a two-sided interface. Indeed, once a trajectory leaves the column it must reenter to contribute. Applying Duhamel across the decoupled cut at each end leaves two boundary couplings with norm $c$ and three contractions, integrated over a triangle of area $v^2/2$. This holds for arbitrary fields in the other columns. Hence take
\[
 k(v)=\min\{1,\,1-(1-D(v))(2-e^{2v})+c^2v^2/2\}.
\]
It is nonnegative, and below one at sufficiently small nonzero $v$ since $w^2>c^2$.

⟨1⟩3. With time-cell width $1/128$, bound the kernel on each cell pair using the lower lag in $1-D$ and the upper lag in $2-e^{2v}$ and in $v^2/2$. Use one whenever the product estimate does not improve one. Multiply the two upper norms from the preceding column. All terms are nonnegative, so extending the two integration limits to the right endpoint of the target cell gives a uniform cell upper bound. The script virgin.py sums integers, rounds the square root upward and caps each norm by one. Four times the final squared bound covers the square exterior. The row at four is already 0.040693872816. This independent recursion has $O(11N^2)$ operations and $O(N)$ storage for $N$ time cells, and loses accuracy earlier than the Hermite certificate.

## 4. Checks and reproduction

No disorder samples enter any endpoint. Selection of corrector columns, conic search and selection of the enlarged orbit list use approximate arithmetic. The verifiers recompute the inequalities on the frozen inputs. The earlier square-lattice samples in REVIEW30, section (f), were not used to set a coefficient or a remainder.

* **Low-time positive intervals.** For all $z\in[0.50,0.51]$, $4.7475\cdot10^{-22}\le P_{10}(t)\le8.5439\cdot10^{-22}$. For all $z\in[0.80,0.81]$, $1.044445344\cdot10^{-17}\le P_{10}(t)\le1.993021718\cdot10^{-17}$. For all $z\in[1,1.001]$, $4.6880704798\cdot10^{-16}\le P_{10}(t)\le2.52361377623\cdot10^{-15}$. Each is obtained by bounding the signed polynomial monomials individually and paying the remainder at the upper time. The clean Bessel check uses an infinite two-dimensional lattice, and the small orbit-code test uses finite sets of keys in the infinite square-lattice graph.
* **Direct graph checks.** The uncompressed coordinate test in scratch30/independent.py matches every printed shell and residual of the modified contiguous-row checker on 80 full-space states with 189 exterior states. An independent enumeration of the next closed layer matches every printed integer of the implicit closure code on 102 active reflection orbits. These are implementation checks. The large enclosures use complete integer trajectories, not an extrapolation from these tests.
* **Replay.** From theory/large_t/scratch38 run the following. PYTHONDONTWRITEBYTECODE prevents writes into imported earlier scratch directories. The command file replay38.sh contains the exact invocations, including prefix regeneration, graph builds and the checks against frozen outputs. The scalar mode uses the saved integer trajectories. The full mode rebuilds them. The optional selector is unnecessary for either replay.

        nice -n 10 bash replay38.sh
        nice -n 10 bash replay38.sh --full

* **Exact supporting outputs.** current.out lists the integer upper lines; taylor34.out lists every Taylor coefficient, remainder.out the integer pass/fail test and shortrows.out the positive short-time intervals. floor19.out records the coherent lower test, farloop.out the later-time bounds, obstruction.out the tridiagonal counterexample, and virgin.out the positive Volterra calculation. The longer polynomial costs time per retained key; it does not remove the large absolute contribution from nonmonotone paths at $z=6$. The authoritative earlier Dyson, direct cubature and bridge-mode costs used for comparison are ft-costs (a)–(c), not estimates of these new algorithms.
