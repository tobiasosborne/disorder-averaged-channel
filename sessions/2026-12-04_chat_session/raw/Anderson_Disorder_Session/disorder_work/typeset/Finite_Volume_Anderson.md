### 5.2. Taking the infinite-time average first in a fixed sample volume

**Proposition 5B (finite-volume time-averaged coefficient).** Fix a finite graph and average the actual unitary dynamics over arbitrarily long times before sending $\varepsilon$ to zero. Then for all $k\ge1$,
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^{-1}\,
 \mathbb E\!\left[\lim_{T\to\infty}\frac1T\int_0^T L_x(t)^k\,dt\right]
 =d_x\,\frac{\binom{2k}{k}}{4^k}\frac{\Gamma(k-1/2)}{\Gamma(k)}.
 \tag{8b}
$$
This distinguishes a true finite-volume Cesàro plateau from the growing-time statement (8). The order of the volume limit matters.

**Proof.**

**〈1〉1.** The inner mean exists since in finite dimension $L_x^k$ is a finite sum of exponentials. Work with $H_\varepsilon=\mathrm{diag}(g)-\varepsilon A$ in units of $W$. Write $d=\min_{y\ne x}|g_y-g_x|$. A graph with one vertex is immediate. Fix $R>4D$.

**〈2〉1a.** On $d>R\varepsilon$, the circle centered at $g_x$ of radius $d/2$ separates a rank-one spectral projection $P$ of $H_\varepsilon$ with $\|P-Q_x\|\le4D\varepsilon/d$. Indeed, on the circle the unperturbed resolvent norm is at most $2/d$ and the perturbed one at most $4/d$. Integrating the resolvent identity gives the bound and continuity along the perturbation preserves rank. Since $P$ commutes with the dynamics, $\|(1-Q_x)U(t)e_x\|\le2\|P-Q_x\|$. Thus $L_x^k\le L_x\le64D^2\varepsilon^2/d^2$ for every time.

**〈2〉1b.** The law of $d$ on the positive half-line is dominated by the sum of the laws of $|g_y-g_x|$, whose densities are bounded by $1/\sqrt\pi$. Consequently the contribution of $d>R\varepsilon$, divided by $\varepsilon$, is $O_N(D^2/R)$ uniformly in time. Two distinct gaps within $R\varepsilon$ have probability $O_N(R^2\varepsilon^2)$ by bounded two-gap densities. Thus at fixed $R$ only the sum of single near-gap events contributes in the limit.

**〈1〉2.** On $|g_y-g_x|\le R\varepsilon$ change variable $g_y=g_x+\varepsilon z$, $|z|\le R$. For fixed other fields, exclude the null set where some other energy equals $g_x$. The limiting diagonal matrix has an isolated doublet on $\{x,y\}$.

**〈2〉2a.** Write $P_0=Q_x+Q_y$. At fixed $z$ the perturbation of that limiting matrix is $\varepsilon(zQ_y-A)$. Its isolated rank-two spectral projection tends to $P_0$ by the same circle argument. On the doublet the first-order matrix is $M=P_0(zQ_y-A)P_0$. To see that the two eigenvectors converge up to phases to its eigenvectors when its eigenvalues differ, take normalized eigenvectors along any subsequence. Their components outside $P_0$ are $O(\varepsilon)$, their eigenvalue shifts divided by $\varepsilon$ are bounded by Weyl's inequality, and projection of the eigenvalue equation gives $M v=\lambda v$ for any limiting pair. The two orthogonal limits exhaust the simple eigenspaces. For adjacent $x,y$ this matrix has gap $\sqrt{z^2+4}$. For nonadjacent $x,y$ it is diagonal with distinct entries whenever $z\ne0$, enough almost everywhere.

**〈2〉2b.** Let $p_\pm$ be the exact squared overlaps of $e_x$ with the two eigenvectors and $\lambda_\pm$ their exact eigenvalues. All other squared overlaps sum to $o(1)$. Uniformly for all times, $L_x(t)$ differs by $o(1)$ from $4p_+p_-\sin^2((\lambda_+-\lambda_-)Wt/2)$, by the spectral expansion of $U_{xx}$. Raising to fixed power $k$ preserves this error. The time mean of $\sin^{2k}$ at any nonzero frequency is $\binom{2k}{k}/4^k$. For adjacent $x,y$, $4p_+p_-\to4/(z^2+4)$ by the two-site diagonalization. For nonadjacent $x,y$ the product tends to zero for almost every $z$.

**〈1〉3.** After division by $\varepsilon$, the change of variable gives the product of Gaussian densities $\phi(g_x)\phi(g_x+\varepsilon z)$ for this pair; the remaining independent densities integrate to one. Dominated convergence on bounded $z$ applies since $\phi$ is bounded and $\phi(g_x)$ integrable. The $g_x$ integral tends to $\int\phi^2=1/(2\sqrt\pi)$. Sum the $d_x$ contributing neighbors, let $R\to\infty$ using step 1b, and substitute $z=2s$. The integral of $(1+s^2)^{-k}$ gives (8b) by the beta integral in Corollary 5. The constants controlling distant and double gaps depend on $N$, preventing a thermodynamic conclusion from this proof. **QED.**
