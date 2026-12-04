## A block continued fraction for the channel resolvent

One can also package all the contractions in a single recursion. This representation uses a Laplace variable $p$ with $\operatorname{Re}p>0$, includes the hopping exactly, and has no unknown correlation functions on its right-hand side. Its blocks are operators. This distinction matters for any attempt to obtain a scalar closed form.

Use $\mathcal H_2=\ell^2(\mathbb Z^d\times\mathbb Z^d)$ for Hilbert–Schmidt operator kernels. Put $L_0=[-JA,\,\cdot\,]$. For $n\ge0$ let $\mathcal F_n$ be the Hilbert space with orthonormal basis the Hermite multi-indices of total degree $n$; write $e_v$ for the unit multi-index at $v$. Define $B_n:\mathcal H_2\otimes\mathcal F_n\to\mathcal H_2\otimes\mathcal F_{n+1}$ on basis vectors by
$$
B_n|x,y,\nu\rangle=
 \sqrt{\nu_x+1}\,|x,y,\nu+e_x\rangle
 -\sqrt{\nu_y+1}\,|x,y,\nu+e_y\rangle. \tag{C1}
$$
In particular this map vanishes at $x=y$. Write $D_n(p)=p+iL_0\otimes 1_n$.

**Theorem C.** Start at any integer cutoff $N$ with $R_N^{[N]}(p)=D_N(p)^{-1}$ and recursively set
$$
 R_n^{[N]}(p)=
 \big[D_n(p)+W^2 B_n^*R_{n+1}^{[N]}(p)B_n\big]^{-1},
 \qquad n=N-1,\ldots,0. \tag{C2}
$$
On $\mathcal H_2$,
$$
 \int_0^\infty e^{-pt}\Phi_t\,dt=\lim_{N\to\infty}R_0^{[N]}(p)
 \tag{C3}
$$
in operator norm. At time $t$ the corresponding degree-$N$ vacuum-propagator approximation has Hilbert–Schmidt induced operator-norm error bounded by $\sum_{j>N}(W^2t^2)^j/j!$. Formula (C3) determines the full channel on density operators by Laplace uniqueness and the inclusion of trace class in Hilbert–Schmidt class. Finite-depth kernels in this recursion have no asserted positivity property; the separate Kraus truncation (K3) preserves complete positivity.

**Proof.**

$\langle1\rangle1.$ In Gaussian $L^2$ of the site variables tensor $\mathcal H_2$, evolve the kernel in each realization by $U_g(t)\,\cdot\,U_g(t)^*$. This is a unitary group; its self-adjoint generator is, in each realization, multiplication by $W(g_x-g_y)$ plus the bounded $L_0$. Embedding a kernel as a constant function of $g$ and projecting back to constants gives $\Phi_t$. Multiplication by $g_v$ in the normalized Hermite basis has raising coefficient $\sqrt{\nu_v+1}$ and lowering coefficient $\sqrt{\nu_v}$, by the Hermite recurrence. Thus the generator has diagonal blocks $L_0\otimes1_n$ and off-diagonal blocks $WB_n,WB_n^*$. At fixed $x,y$ this raising map creates one particle with vector $e_x-e_y$ in the usual symmetric tensor realization of $\mathcal F_n$. Its norm is at most $\sqrt{2(n+1)}$ because creation is $\sqrt{n+1}$ times orthogonal symmetrization of a tensor product and $\|e_x-e_y\|\le\sqrt2$. This gives the same bound on the full block. The adjoints supply the lowering estimate.

$\langle1\rangle2.$ Let $L^{[N]}$ be the compression to degrees $0,\ldots,N$. It and every tail submatrix are bounded self-adjoint. The corresponding block resolvents at $\operatorname{Re}p>0$ exist. Inverting starting at the last block and using the Schur complement yields (C2) for the left-upper block of each tail resolvent. The plus sign follows from the two factors $iW$.

$\langle1\rangle3.$ In the interaction picture of the block-diagonal $L_0$, each Dyson term from degree zero is a sum over nearest-neighbour degree paths on $\mathbb N_0$. At step $j$ the total norm bound per vector over the two directions is no larger than $2W\sqrt{2j}$ times its preceding norm. Thus the series from any vacuum vector converges for finite $t$, majorized by $\sum_{j\ge0}(2\sqrt2 W|t|)^j/\sqrt{j!}$. Polynomially weighted versions in the terminal degree converge as well. This permits termwise differentiation on compact time intervals, including one application of the off-diagonal generator, whose norm on degree $j$ grows at most as $\sqrt{j+1}$. On finite-degree vectors the direct-integral generator agrees with these blocks. Closedness and the differentiated series show that it solves the Schrödinger equation for that generator with the specified initial vector. Unitary uniqueness identifies it with the exact evolution. The same expansion in the compression simply omits paths crossing above $N$.

$\langle1\rangle4.$ For paths returning to zero, only even lengths $2j$ occur. Crossing above $N$ requires $j>N$. For a fixed $j$, the sum of all scalar products of raising/lowering norm bounds equals $(\sqrt2 W)^{2j}\langle0|(a+a^*)^{2j}|0\rangle$ for a single auxiliary oscillator, because the scalar steps have precisely the oscillator square-root coefficients. This vacuum moment is $(2j-1)!!$, the standard Gaussian moment, again by the Hermite recurrence. The free-evolution factors have norm one. The ordered time volume $|t|^{2j}/(2j)!$ now yields $(W^2t^2)^j/j!$. Summing the omitted paths proves the stated time bound. Both vacuum compressions have norm at most one by unitarity, so the error is also at most two. Integrating the smaller bound against $e^{-(\operatorname{Re}p)t}$ and using dominated convergence proves (C3). $\square$

The blocks $\mathcal F_n$ carry the positions of previously encountered fields. Forgetting them changes the model to one with a different temporal memory. The recursion retains this information at every depth. Its norm and cutoff estimates do not require a separate localization or diffusion assumption.
