# Referee Report on REPORT 56

- **Report refereed:** `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/REPORT56.md`
- **Author's brief:** `theory/large_t/briefs/BRIEF56.md`
- **Standing referee rules:** `CLAUDE.md`, `theory/large_t/briefs/REFEREE3.md`, `COMMON3.md`, `COMMON4.md`
- **Referee scratch directory:** `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/review56_gemini_scratch/`
- **Round:** 1 of at most 2
- **Note on external manuscripts:** No unrefereed preprint or Lean repository was used as an input or executed; every lemma in §§1–12 was verified directly from the proof written in `REPORT56.md`. The report's sampled diagnostic (`scratch56/efc.py`) was read for consistency with §13 and not rerun (sampled floating-point evidence decides nothing).

---

## 1. Verdict table

### Summary items (REPORT56.md, Summary items 1–4)

| Summary item | Claim in REPORT56.md | Verdict | Remarks |
|---|---|---|---|
| **1** | **Theorem 17** (full-spectrum exponential bound $\mathbb E\sup_t\lvert\langle x\rvert e^{-itH}\lvert y\rangle\rvert \le \mathbb E\|\mu_{xy}\|_{\rm TV} \le 2 e^{-\kappa|x-y|_1}$ on $\mathbb Z^2$ and every finite open rectangle, uniformly for $2 \le \sigma/J \le 3$, with explicit $\kappa$ via (9), (24)) | **CORRECT** | Every step of §§1–10 (Lemmas 1–8, Corollary 9, Proposition 10, Corollary 11, Lemmas 12–16, Theorem 17) verified line by line; all constants, limits, measurability, independence, and changes of measure hold. |
| **2** | **Corollary 18** (window rate $W_m(1+\log(2JT))^2/(JT)$ for $JT\ge 1$, finite-cut plateau error (34) $32m^{3/8}(l+1)^{3/2}e^{-\kappa l/2}$, finite-box small-gap bound (35) proving `f-target` (1) with $\alpha=1/2$, $C_B=16m(2+4W_1)$; plus spatial shell bound and a.s. pure point spectrum) | **CORRECT** | Uses only Theorem 17 and the `accepted` node `f-cut` (d), (4); all constants recomputed and verified against `nodes/f-cut.tex`, `nodes/p-window.tex`, `nodes/h-spatial.tex`, `nodes/f-target.tex`, `nodes/z-table.tex`. |
| **3** | **Corollary 19** (finite-box test at $w=2309/1000$ with threshold $10^{-160}$ replaces $r_*$ by $\max r$, passed analytically by the list (24), and finitely verifiable in principle by rational interval arithmetic) | **CORRECT** | Checked for all $r\ge 10^6$ (including Lemma 12 steps 3–5 and $r_{10000}>2r$), for narrow/clipped subrectangles, and for the convergence of the interval-arithmetic specification. |
| **4** | **Conjecture** ($C=100, \kappa=1/30$ at $w=2.309$) and **NUMERICS (sampled)** | Properly labelled (not a proved claim) | Properly marked as CONJECTURE and sampled float64 diagnostic; raw log files `scratch56/efc-89-56001.txt`–`56004.txt` match the table and residual bounds in §13. |

### Component results in §§1–12

| Result | Verdict | Notes |
|---|---|---|
| Lemma 1 (ports, unitarity, formula (1), energy change, cutoff-Cauchy bound (2)) | **CORRECT** | Identities verified in exact Gaussian rationals (including coincident ports); (2) checked analytically and by 50-digit quadrature. |
| Lemma 2 (contraction resolvent circle moments) | **CORRECT** | Constant $\le 36\cdot 2^{1/4}\cdot 8 < 343 < 10^4$. |
| Averaging convention (trace integral $\le k\pi$; phase derivative $\partial_u\arg\det\mathcal L = \operatorname{tr}(D'\operatorname{Im}G)$) | **CORRECT** | Verified analytically and to $10^{-36}$ in 60-digit arithmetic with mixed-sign $D'(u)$. |
| Lemma 3 (fixed interface weighted regularity (3)) | **CORRECT** | All three regimes (Steps $\langle1\rangle3$–$\langle1\rangle5$) and triple parametrization checked; exact symbolic check of block elimination, Schur complement, and $\partial_s e_r$. |
| Lemma 4 (fixed-size cell two-sided local mean and relative error (5)) | **CORRECT** | Checked for both square and narrow tiles (down to short side $1$) and coincident artificial ports $\lambda\le a_0$; formula (7) and Step $\langle1\rangle5$ monomial extraction verified symbolically and to 48+ digits. |
| Lemma 5 (independent tile decisions and pass energy bound (8)) | **CORRECT** | Preserves true product Gaussian law; conditioning and $\lambda \le L_m^{-32} \le L_{j+1}^{-32}$ verified. |
| Lemma 6 (good cores and observation resolvent bound (10)) | **CORRECT** | Minor anti-concentration, simultaneous union over $\le 2^{(8Q)^2}$ nets, and overlap counts verified. |
| Lemma 7 (cost-distance Combes–Thomas decay and belt comparison) | **CORRECT** | Minor expository note on $a=6$ in Step $\langle1\rangle2$ (absorbs $e^{1/(100D_1)}<2$ into prefactor $16\to 100$); statement holds verbatim. |
| Lemma 8 & Corollary 9 (local jump density $d_n^\circ$, (12)–(15)) | **CORRECT** | Wide and narrow cases checked; planar logarithmic cutoff (14) verified. |
| Proposition 10 & Corollary 11 (planar decrease (16) and finite scale list (24)) | **CORRECT** | All 8 steps checked; uniformity in $N$ and $E$, $N$-free estimates in Step $\langle1\rangle7$, and true-system identification in Step $\langle1\rangle8$ verified. |
| Lemma 12 & Lemma 13 (physical rectangle contraction (25) and iteration (27)) | **CORRECT** | Cutoff comparison, Cauchy-shift pointwise domination, 10000-step attenuation, and independent $(U_{\rm in}, V'_{\rm out})$ decoupling verified. |
| Lemma 14 & Lemma 15 (central real-energy fractional moment (28) and spectral averaging (29)) | **CORRECT** | Two-site identity verified in exact Gaussian rationals; rank-one spectral averaging verified to 45 digits. |
| Lemma 16 & Theorem 17 (large-energy tails (32), finite boxes, and $\mathbb Z^2$ limit (33)) | **CORRECT** | Minor expository clarification on the induction in Lemma 16 Step $\langle1\rangle2$; strong resolvent convergence and Fatou lower semicontinuity verified. |
| Corollary 18 & Additional check | **CORRECT** | All constants recomputed; uses only Theorem 17 and `f-cut` (d), (4). |
| Corollary 19 | **CORRECT** | All thresholds and finite-verification bounds checked. |
| Obstructions O1 & O2 (§12) | **CORRECT** | Both proofs are complete and elementary. |

---

## 2. Explicit answers to questions 1–7

### Question 1: Where does dimension two enter, and what fails first on $\mathbb Z^3$?

Running the proof on $\mathbb Z^3$ at the same disorder $2 \le \sigma/J \le 3$:
- **Sections 1–5** survive with only finite-dimensional local adjustments: §1 holds on any finite graph; §§2–3 adapt to a fixed-size $64^3$ tile (handling edge/corner boundary cuts in finite dimension, with hopping norm 6 instead of 4); §4 is dimension-independent; §5 (Lemmas 6–7) works in $\mathbb Z^3$ by changing $l_0 = Q^{1/4}$ to $l_0 = Q^{1/5}$ (since a graph ball of radius $l_0+2$ has volume $O(l_0^3)$, giving $Q/l_0^4 = Q^{1/5} \gg \log(Q^3)$) and using $20^3$ colors.
- **Section 6, Lemma 8(a)–(b), (c)(13), and Corollary 9** also survive in $\mathbb Z^3$ with $N^{-3}$ and $r^3$ scaling.
- **The first step that fails fundamentally in $\mathbb Z^3$ is Lemma 8(c), equation (14)** (line 357), and this failure is fatal to Proposition 10 Step $\langle1\rangle3$ (eq. (18)). In $\mathbb Z^d$, the radial shell at $\ell_\infty$-radius $s'$ contains $\Theta((s')^{d-1})$ sites. In $d=2$, this is $8 s'$, so for the logarithmic ramp $\phi$ supported on $[2r, M_0^2 r/4]$ with $|\nabla \phi(s')| \le 10/(s'\log M_0)$,
  $$\sum_{s'=r}^{M_0^2 r/4} 8 s' \cdot \frac{100}{(s'\log M_0)^2} = O\!\left(\frac{1}{\log M_0}\right) \xrightarrow[M_0\to\infty]{} 0,$$
  uniformly in $r$. This reflects the scale-invariance and vanishing point/ball capacity of the critical dimension $d=2$. In $d=3$, the shell count is $\Theta((s')^2)$: the same logarithmic ramp gives energy $\Theta(M_0^2 r / (\log M_0)^2)$, and even the optimal 3D harmonic cutoff $\phi(s') \approx \frac{(2r)^{-1} - (s')^{-1}}{(2r)^{-1} - (M_0 r)^{-1}}$ has Dirichlet energy $\sum_{s'=2r}^{M_0 r} (s')^2 \cdot r^2 (s')^{-4} = \Theta(r)$ (the Newtonian capacity of a 3D ball of radius $r$ grows linearly in $r$), so $\mathbb E[\mathbf 1_{\mathcal P} K] = \mathbb E[\mathbf 1_{\mathcal P}\mathcal E_S(\phi)]$ scales as $\Theta(r d_n^\circ)$ rather than $O(d_n^\circ/\log M_0)$. Consequently $K = \|T_c\|_2^2$ cannot be made small (it grows with $r$), destroying $|\det D'| \ge \sqrt{1-K}$ and $\|(D')^{-1}-(D')^*\|_{\rm tr} \le K/\sqrt{1-K}$ in Proposition 10 Step $\langle1\rangle7$.
- **Two further steps are also $d=2$-critical ($r^{d-2} = 1$):**
  1. In **Proposition 10 Step $\langle1\rangle8$** (line 493), the $L^2$ Gaussian shift exponent on the annulus $\mathcal C$ of radius $\sim M_0 r$ is $|\mathcal C|\lambda^2 u^2/(2w^2) \sim (M_0 r)^d (M_0^{10}/r)^2 u^2 \propto r^{d-2}$. For $d=2$, $r^2$ and $r^{-2}$ cancel identically, leaving an $r$-independent bound $\exp(M_0^{224})$ beaten by $a_* = 2^{-M_0^{1000}}$. For $d=3$, it grows as $\exp(c M_0^{223} r)$ where $r = L_m^{100}$ depends on the scale $m$, overwhelming $a_*$.
  2. In **Lemma 12 Step $\langle1\rangle3$** (line 538), the pointwise Gaussian domination shifts $|\mathcal C_{\rm new}| \sim r^d$ sites by $v$ of Cauchy scale $\lambda = C_0/r$. Keeping $|\mathcal C_{\rm new}| v^2 \lesssim 1$ forces $|v| \lesssim r^{-d/2}$, whose Cauchy($\lambda$) probability scales as $r^{1-d/2}/C_0$: constant ($1/(100 C_0)$) in $d=2$, but $r^{-1/2}/C_0 \to 0$ in $d=3$.

Thus the argument genuinely uses the planar geometry $d=2$ at the exact critical places expected from scaling/capacity theory and does not prove too much in $\mathbb Z^3$.

---

### Question 2: Where does $2 \le \sigma/J \le 3$ enter, and does the argument work for every $\sigma > 0$?

The hypothesis $2 \le w \le 3$ ($w = \sigma/J$) enters **purely quantitatively** (to fix explicit numerical constants without carrying $w$ and $w^{-1}$), never qualitatively. The exact occurrences are:

1. **Lemma 5 Step $\langle1\rangle1$ (line 278):** On $|q_x| \le 2L$ with $|E| \le E_0 = 4096$, the Gaussian density $\frac{1}{\sqrt{2\pi} w} \exp(-(q_x+E)^2/(2w^2))$ is bounded below by $10^{-1}\exp(-10 L^2)$ using $w \le 3$ (prefactor) and $w \ge 2$ (exponent). For general $w \in [w_{\min}, w_{\max}] \subset (0,\infty)$, the exponent is $O((L+E_0)^2/w_{\min}^2)$, still dominated by $L^3/2$ once $L_0$ is chosen large enough relative to $w_{\min}^{-2}$ and $E_0$.
2. **Lemma 6 Step $\langle1\rangle4$ (line 315):** Uses $\rho_w \le 1$ (valid for $w \ge 1/\sqrt{2\pi}$) in the multiaffine minor anti-concentration bound $2k\delta^{1/k}$, and $w \le 3$ in the Gaussian tail $\mathbb P(|q_i| > Q) \le 2e^{-Q^2/100}$. For general $w>0$, the minor bound gains a factor $\max(1, M/w_{\min})$ and the tail becomes $2e^{-Q^2/(8 w_{\max}^2)}$, absorbed by increasing $L_0$ (hence $Q$).
3. **Lemma 8 Step $\langle1\rangle2$ (line 364):** Common-mean density on $(5B')^2$ sites is bounded by $5 B'$ using $w \ge 2$ (in general $\frac{5 B'}{\sqrt{2\pi} w_{\min}}$).
4. **Proposition 10 Step $\langle1\rangle8$ (line 493):** $L^2$ shift exponent $|\mathcal C|\lambda^2 u^2/(2w^2) \le M_0^{224}$ uses $2w^2 \ge 8$ (in general $\frac{25}{2 w_{\min}^2} M_0^{222}$, handled by increasing $M_0$ or $a_*^{-1}$).
5. **Lemma 12 Step $\langle1\rangle3$ (line 538):** Quadratic exponent $-81 r^2 v^2/(2w^2) \ge -1$ for $|v|\le 1/(10r)$ uses $w \ge 2$. For general $w_{\min}>0$, using $|v|\le w_{\min}/(10r)$ keeps the quadratic exponent $\ge -1$ while changing the Cauchy interval probability from $1/(100 C_0)$ to $w_{\min}/(100 C_0)$, hence multiplying (26) by $w_{\min}^{-1}$; adjusting $u_*$ downward (e.g. $u_* \propto w_{\min}^{16}$) preserves the contraction.
6. **Lemma 14 Step $\langle1\rangle1$ (line 567) & Lemma 15 Step $\langle1\rangle1$ (line 581):** Two-site common-mean density $\le 1$ uses $w \ge 1/\sqrt{\pi}$; (30) uses $\mathbb P(|w v_x| \le 6) \ge 3/4$ ($w \le 3$) and $\rho_w(b) \le e^{-b^2/18}$ ($2 \le w \le 3$). For general $w$, rescaling the interval to $|w v_x| \le 2w$ gives constants depending polynomially on $w_{\min}^{-1}$ and $w_{\max}$.
7. **Lemma 16 (lines 598–620):** The central energy cutoff $E_0 = 4096$ needs $E_0 \gg w_{\max}$ (so $e^{-E_0^2/(16 w_{\max}^2)}$ crushes the prefactor) while for $w \downarrow 0$ the diagonal $1/2$-moment scales as $O(w_{\min}^{-1/2})$ and the contraction factor $12/\sqrt{|E|}$ is independent of $w$.
8. **Corollary 18 (lines 658, 662):** Uses $M/w \le 1/5$ from $w \ge 2$ (easily kept explicit as $M/w$).

**Answer:** Yes, the exact same argument proves $\mathbb E\|\mu_{xy}\|_{\rm TV} \le 2\exp(-\kappa(w)|x-y|_1)$ for **every** $\sigma/J = w > 0$, uniformly on any compact interval $[w_{\min}, w_{\max}] \subset (0,\infty)$, with $L_0, u_*, M_0, a_*, \delta_*, E_0$ (and hence $r_*$ and $\kappa$) depending on $[w_{\min}, w_{\max}]$ (and $\kappa(w) \to 0$ as $w \downarrow 0$).

---

### Question 3: Probabilistic bookkeeping of §§1–7 and all changes of measure

Every probabilistic step was checked for measurability, independence, and preservation of the physical product Gaussian law:

1. **Tile labeling and preservation of the true law (§4, Lemma 5 Step $\langle1\rangle1$; §7 slot implementation, line 391):**
   - On each disjoint tile $T$, we first draw the physical Gaussian vector $q_T \sim g_{\rm true}$ and an independent uniform $U_T \sim \mathrm{Unif}[0,1]$.
   - On the support of the §3 branch density $g_j(q_T)$ at height $L_j$: on $B$, singles are $\mathrm{Unif}[0,1]$ (density $1$) and each triple maps $(s,\theta_1,\theta_2)\in[0,1]^3$ linearly with $|\det J| = 3\sqrt 3$ (density $1/(3\sqrt 3) < 1$, coordinates in $[-2.5, 2.5]$); on $I$, density $\le 1$ on $[10,11]$ or $[L_j, 2L_j]$; on $O$, integrating the $r\in[0,1]$ shift mixture gives marginal density $f_O(q_O) \le 1$ on $[10,12]^{|O|}$; at the root, $c = p_0^{\mathsf t} A_0^{-1} p_0 \in [0, 2/3]$ is a deterministic function of $(q_I, q_O)$ alone (not depending separately on $r$!), and $q_{\rm root} = c + v$ has conditional density $\le (Z_{\rm norm}\pi a_0)^{-1} < 2 L_j^{32}$ supported on $|v|\le 1$.
   - Hence $g_j(q_T) \le 2 L_j^{32}$ and every coordinate on $\operatorname{supp}(g_j)$ satisfies $|q_x| \le 2 L_j$, where $g_{\rm true}(q_T) \ge (10^{-1} e^{-10 L_j^2})^{6000}$, yielding $p(L_j) g_j(q_T)/g_{\rm true}(q_T) \le 2^{-L_j^3/2}$.
   - Placing disjoint slots $I_j \subset [0,1]$ of length $2^{-L_j^3/2}$ ($\sum_{j\ge 0} 2^{-L_j^3/2} < 1$) and assigning label $j$ on the initial segment of $I_j$ of length $p(L_j) g_j(q_T)/g_{\rm true}(q_T)$:
     - preserves the exact original product Gaussian law of $q$ (by construction, $q$ is drawn first from $g_{\rm true}$);
     - gives $\mathbb P(\mathrm{label}_T = j) = p(L_j)$ independently across disjoint tiles;
     - gives exact conditional density $f(q_T \mid \mathrm{label}_T = j) = g_j(q_T)$, so given $(\mathrm{label}_T = j, q_{T\setminus\{\mathrm{root}\}})$ without revealing the numerical value of $U_T$, $q_{\rm root}(T) - c(T)$ has the exact cutoff-Cauchy law of Lemma 1.

2. **Adaptive choices and hidden real shifts during passes (Lemma 5 & Proposition 10 Step $\langle1\rangle2$):**
   - In Pass 2 of Proposition 10 (closing labels $n,\dots,m-1$ on tiles $T \in \mathcal T_{\rm comp}$), the start-of-pass data $f' = f + t'\psi$ depend on $\mathbf 1_{\mathcal P_D}$ and $\operatorname{sgn}(H_{c,D}^0)$.
   - Fix any pending tile $T \in \mathcal T_{\rm comp}$ with $\mathrm{label}_T = j \in \{n,\dots,m-1\}$, and let $\mathcal F_{-T}$ be generated by all labels, all physical variables except $q_{\rm root}(T)$ (including all gap tiles and all already-closed tiles $T'\neq T$), and all $U_{T'}$ for $T'\neq T$.
   - Because slots are disjoint, $\mathrm{label}_T = j < m$ forces $U_T \in I_j \subset [0,1]\setminus \bigcup_{k\ge m} I_k$ automatically, so on $\{\mathrm{label}_T = j\}$ the event $\mathcal P_D = \bigcap_{T'\subset D}\{U_{T'}\notin \bigcup_{k\ge m} I_k\}$ reduces to $\bigcap_{T'\subset D, T'\neq T}\{U_{T'}\notin \bigcup_{k\ge m} I_k\} \in \mathcal F_{-T}$ and reveals nothing about $U_T$ or $q_{\rm root}(T)$.
   - Likewise, $H_{c,D}^0$ is a function of the intermediate open matrix $S'$, where $T$'s root is open at reference $c(T)$ (independent of $q_{\rm root}(T)$), so $H_{c,D}^0 \in \mathcal F_{-T}$.
   - The Bernoulli interpolation marks $\eta$ of Pass 2 are fresh and independent of $(q, U)$.
   - Therefore, at every single-root closure in Pass 2, the conditional law of $q_{\rm root}(T)$ given $(\mathcal F_{-T}, \eta)$ is still the exact Lemma 1 law, and after bounding by $2 c_f^2 |\mu_a| m_a(f)$ the random data $f'$ disappear completely before Lemma 4 and the same-tile label $j \leftrightarrow j+1$ comparison are applied.

3. **Independence of good cores in Lemma 6–7:**
   - Each core's goodness event depends on $q_x$ in radius $3Q+1$ and tile labels of tiles with roots in radius $3Q$ (hence only $(q_x, U_T)$ within distance $3Q+150 < 5Q$ of the anchor). Same-color cores modulo 20 have anchors at distance $\ge 19 Q > 10 Q$, so their $(q_x, U_T)$ sets are disjoint and their events are mutually independent under the true product law of $(q, U)$.
   - In Lemma 6 Step $\langle1\rangle4$, the minor lower bounds $|P_{\mathcal N}(q)| \ge 2^{-Q^8}$ and null-set exclusions are imposed simultaneously over all $\le 2^{(8Q)^2}$ deterministic $l_0$-nets $\mathcal N$, avoiding any conditioning circularity with the random label-$n$ net.

4. **Change of measure in Proposition 10 Step $\langle1\rangle8$ ($\exp(M_0^{224})$):**
   - For fixed $D$ and fixed real $u$ with $|u|\le M_0^{100}$, let $\tilde q = q + \lambda u \mathbf 1_{\mathcal C_D}$. Every tile meeting $\mathcal C_D = \{M_0 r \le |i-c_D|_\infty \le 2 M_0 r\}$ lies wholly inside the gap $(r, M_0^2 r/3)$ of $D$.
   - $\mathcal P_D$ depends solely on $U$, so $\mathcal P_D(\tilde q, U) = \mathcal P_D(q, U)$. On $\mathcal P_D$, no tile in the gap has a label $\ge m$ under either $(q,U)$ or $(\tilde q, U)$, and all labels $n,\dots,m-1$ in the gap are closed in $S'$, so gap tiles carry no open ports and use their true (shifted) physical values, while all non-gap tiles are disjoint from $\mathcal C_D$ and completely unaffected. Hence $H_{c,D}(q, U; z) = H_{c,D}^0(q + \lambda u \mathbf 1_{\mathcal C_D}, U)$ identically on $\mathcal P_D$.
   - The $L^2(p_0)$ norm of the shifted Gaussian density $p_0(\tilde q - \lambda u \mathbf 1_{\mathcal C_D})/p_0(\tilde q)$ is exact by completing the square:
     $$\left(\prod_{x\in\mathcal C_D} \mathbb E_{Y\sim N(0,w^2)}\!\left[e^{(2\delta Y - \delta^2)/w^2}\right]\right)^{1/2} = \exp\!\left(\frac{|\mathcal C_D|\lambda^2 u^2}{2 w^2}\right) \le \exp\!\left(\frac{25 M_0^2 r^2 \cdot M_0^{20} r^{-2} \cdot M_0^{200}}{8}\right) \le \exp(M_0^{224}).$$
   - Because $D$ is chosen independently of $(q, U, z)$, applying Cauchy–Schwarz on $(D, \tilde q, U)$ bounds $\mathbb P(\mathcal G \cap \{|H_c(z)|>b\} \cap \{|u|\le M_0^{100}\})$ by $\exp(M_0^{224}) \sqrt{\mathbb P(\mathcal P \cap \{|H_c^0|>b\})} \le \exp(M_0^{224})\sqrt{a_*/b}$ under the original product law of $(D, q, U)$.

5. **Change of measure in Lemma 12 Step $\langle1\rangle3$ (domination by $1/(10^4 C_0)$):**
   - Closing $\mathcal C_{\rm new}$ with a common Haar phase $z$ shifts $q$ on $\mathcal C_{\rm new}$ by an independent Cauchy($\lambda$) variable $v$ ($\lambda = C_0/r$).
   - At each output point $y \in \mathbb R^\Lambda$, the mixture density satisfies
     $$\frac{p_{\rm mix}(y)}{p_0(y)} = \int_{-\infty}^\infty \exp\!\left(\frac{v\sum_{j\in\mathcal C_{\rm new}}(y_j+E)}{w^2} - \frac{|\mathcal C_{\rm new}| v^2}{2 w^2}\right) \frac{\lambda}{\pi(v^2+\lambda^2)}\,dv.$$
   - Restricting the integral to $[0, 1/(10r)]$ or $[-1/(10r), 0]$ according to the sign of $\sum_{j\in\mathcal C_{\rm new}}(y_j+E)$ makes the linear exponent $\ge 0$, keeps the quadratic exponent $\ge -81 r^2 (10r)^{-2}/8 = -81/800 > -1$, and retains Cauchy probability $\ge \frac{1}{10r}\cdot\frac{\lambda}{2\pi\lambda^2} = \frac{1}{20\pi C_0} > \frac{1}{100 C_0}$. Thus $p_{\rm mix}(y) \ge e^{-1}(100 C_0)^{-1} p_0(y) > (10^4 C_0)^{-1} p_0(y)$ pointwise everywhere, transferring the expectation directly to the original physical product Gaussian law.

---

### Question 4: Proposition 10 and Corollary 11

All elements of Proposition 10 and Corollary 11 were checked in detail:
- **Definition of $d_n^\circ$ and bound (15):** $d_n^\circ = \mathbb E X_i$ is defined on a finite open square of radius $2\mathscr B_n$ (whole $64\times 64$ tiles, stage $n$, no probes) with $X_i$ in (11) bounded in $[0, \mathscr B_n^2]$; every symbol is defined before use, uniformly in $w\in[2,3]$, $|E|\le 4096$, with no infinite-volume limit. Corollary 9 compares $N^{-2}\mathbb E\mathcal E_S(f)$ at stages $n$ and $m$ on a square of side $N \ge S_m^\circ$ via (12) and (8), giving $d_m^\circ \le d_n^\circ + 10^6 b_n(1 + d_n^\circ)$ and $0 \le d_n^\circ \le \mathscr B_0^{100} = D_*$.
- **Uniformity in $N$ and $E$:** Every constant in Steps $\langle1\rangle1$–$\langle1\rangle8$ is independent of the finite ambient side $N$ (a multiple of $H_*$ with $N \ge 100 S_m^\circ H_*^{10}$) and of $E\in[-4096, 4096]$. In particular:
  - Step $\langle1\rangle4$ (eq. (19)) proves wall-belt percolation across large squares uniformly in $N$ (including edge large squares $D$ touching the boundary of the $N\times N$ square), bounding the far tail $\sum_{|a-c_0|_\infty\ge 100 H_*}\sum_{j\in\mathcal C} |\mathsf F(a)|_2^2 |S_{aj}|^2$ in expectation by $1/100$.
  - Step $\langle1\rangle7$ Substep $\langle2\rangle1$ splits $\mathsf F_\nu = \mathsf F_{I,\nu} + \mathsf F_{J',\nu}$, keeps $\mathsf F_{J',\nu}$ paired with $D'_{I_c J_c'}$ (bounded by $M_0^{-7}$ via (22) and (19)), and only applies $\|(D')^{-1} - (D')^*\|_{\rm tr} \le K/\sqrt{1-K}$ to $O(1)$-norm blocks, avoiding any factor of $\|\mathsf F_\nu\| \sim N/r$.
  - Substep $\langle2\rangle2$ likewise uses only $\|\mathsf F_\nu T_c\|_2 \le M_0^3$ and $\|T_c\|_2 = \sqrt K$.
- **Two-sided bound (20):** On $\mathcal G \subset \mathcal P$:
  - $K \le 10^{-10000}$ fails on $\mathcal P$ with probability $\le 10^{-10000}$ by (18) and Markov;
  - $J_c \ge 10^{-2003}$ holds with probability $\ge 0.99$ by Lemma 8(b) applied in the intact deep square of radius $r/4$ (where $d_n^\circ \ge u_* = 10^{-2000}$ gives $J_c \ge d_n^\circ/100 \ge 10^{-2002}$);
  - $J_c \le M_0$ fails with probability $\le 0.01$ via (13) and (8) on the radius-$2r$ cutoff extension $\tilde{\mathsf F}$;
  - $\|\mathsf F_\nu T_c\|_2^2 \le 1 + 10^4 M_0^4 K \le M_0^6$ fails with probability $\le 0.01$ by (19);
  - combined with $\mathbb P(\mathcal P^c) < r^{-10}$, $\mathbb P(\mathcal G) \ge 1/2$.
- **Lower bound in (23):** On $\mathcal G$, $D'(D')^* = I - T_c T_c^*$ gives $|\det D'| \ge \sqrt{1-K} > 1/2$ and $\|(D')^{-1} - (D')^*\|_{\rm tr} \le K/\sqrt{1-K}$. Expanding $h_c(0)/\det D'$ gives the internal term $J_c + \sum_{a\in I_c}|\mathsf F(a)|_2^2(1 - \sum_{j\in I_c}|D'_{aj}|^2) \ge J_c \ge 10^{-2003}$ minus internal/external errors $\le 4K + 2M_0^{-7}(M_0^{-7}+2K) \ll 10^{-9000}$, yielding $|h_c(0)| \ge 10^{-2005}$.
- **Subharmonicity argument:** By Lemma 1 Step $\langle1\rangle2$, $S(z)$ is rational and analytic on a neighborhood of the closed unit disk $\{|z|\le 1\}$, hence so is $h_c(z)$. For $\varepsilon > 0$ and $p = 1/8$, direct differentiation gives $\Delta (|h_c|^2 + \varepsilon)^{p/2} = 2p|h_c'|^2(|h_c|^2+\varepsilon)^{p/2-2}(\varepsilon + \frac p2 |h_c|^2) \ge 0$, so the circular mean is nondecreasing; letting $\varepsilon \downarrow 0$ gives $\int |H_c(z)|^{1/8} dm = \int |h_c(z)|^{1/8} dm \ge |h_c(0)|^{1/8} \ge (10^{-2005})^{1/8}$, so $\mathbb E[\mathbf 1_{\mathcal G}\int |H_c|^{1/8} dm] \ge \frac12 (10^{-2005})^{1/8} > 10^{-252}$, contradicting the Step $\langle1\rangle8$ upper bound $b^{1/8} + M_0^5 \sqrt{2 M_0^{-100}} < 10^{-1000}$.
- **Contradiction for the true system:** The contradiction assumption $d_n^\circ \ge u_*$ and $d_n^\circ - d_m^\circ \le \delta_*$ is about the unmodified stage-$n$/stage-$m$ numbers $d_n^\circ, d_m^\circ$ (no artificial probes). Step $\langle1\rangle2$ bounds the probe-free first variation $\mathbb E[\mathbf 1_{\mathcal P}|H_c^0|] \le a_*$. Steps $\langle1\rangle3$–$\langle1\rangle7$ temporarily attach probes on $\mathcal C$, and Step $\langle1\rangle8$ closes them via Lemma 1 (1) to recover the **exact probe-free** $H_c^0$ at the shifted field $q + \lambda u\mathbf 1_{\mathcal C}$ on $\mathcal P$, comparing back to Step $\langle1\rangle2$ via the Gaussian Radon–Nikodym ratio. Thus the contradiction genuinely refutes $d_n^\circ \ge u_*, d_n^\circ - d_m^\circ \le \delta_*$ for the true system.
- **Corollary 11:** The integer recursion (24) satisfies $L_{n_j} \ge \delta_*^{-1}$ and $L_{n_{j+1}} \ge S_{n_j}^\circ M_0^{1000}$ at every step; since $0 \le d_n^\circ \le D_*$ and $j_* \delta_* = 2 D_*$, at least one $j \in \{0,\dots,j_*-1\}$ must have $d_{n_j}^\circ < u_*$, uniformly bounded by $r_* = L_{n_{j_*}}^{100}$ even though the winning index $j$ may depend on $E$.

---

### Question 5: Sections 8–10

1. **Passage from auxiliary scheme to physical rectangle with arbitrary deterministic masks (Lemma 12 Steps $\langle1\rangle1$–$\langle1\rangle4$):**
   - Step $\langle1\rangle1$ retains the filled deterministic mask (strength $\lambda = C_0/r \le \min((2r)^{-1/2}, L_m^{-32})$) during the pass from stage $n$ to $m$ on the entire rectangle (wide or narrow; longer side $\ge 10 r > 2r \ge S_n^\circ$), giving $\mathbb E U_m^2 \le 10^{-1980}$.
   - Step $\langle1\rangle2$ uses the slot event that no tile touching radius $5r$ has label $\ge m$ (failure $\le r^{-10}$), on which $\mathcal L_m$ and $\mathcal L_{\rm true}$ agree identically inside radius $5r$; the commutator bound (21) with cutoff $1$ through $2r$ and $0$ from $3r$ on gives $U \le (1 + 4/C_0) U_m$, yielding $\mathbb E U^2 \le 10^{-1900}$.
   - Step $\langle1\rangle3$ closes $\mathcal C_{\rm new}$ via (1) and Lemma 2 and transfers to the unshifted physical Gaussian law by the pointwise domination $p_{\rm mix} \ge (10^4 C_0)^{-1} p_0$.
   - Step $\langle1\rangle4$ iterates (21) 10000 times across concentric shells of thickness $l' = \lceil 8/\lambda\rceil \le 9r/C_0$ from $4r$ inward to $r_{10000} \ge 3.91 r > 2r$, giving $D'' \le 2^{-10000} V'$ deterministically.
2. **Independence in Lemma 12 Step $\langle1\rangle5$:**
   - $q_{\rm in}$ agrees with $q$ on $|i-x|_\infty \le 3r$ and uses fresh independent copy $q^{(1)}$ on $|i-x|_\infty > 3r$; $q_{\rm out}$ agrees with $q$ on $|i-x|_\infty > 3r$ and uses a second fresh independent copy $q^{(2)}$ on $|i-x|_\infty \le 3r$.
   - Hence $q_{\rm in}$ and $q_{\rm out}$ are strictly independent and each has the exact original product Gaussian law.
   - Cutoff $\varphi_1$ ($1$ on $\le 2r$, $0$ on $\ge 3r$) is nonzero only on $|i-x|_\infty < 3r$, where $q_{\rm in} = q$, and changing edges lie in $\mathcal C$; cutoff $\varphi_2$ ($0$ on $\le 3r+1$, $1$ on $\ge 4r$, slope $\le 2/r$) is nonzero only on $|i-x|_\infty \ge 3r+2 > 3r$, where $q_{\rm out} = q$, and changing edges lie in $\mathcal C$. By (21), $U \le 2 U_{\rm in}$ and $V' \le 2 V'_{\rm out}$ deterministically (even when $\mathcal C$ is clipped by physical rectangle boundaries). Thus $\mathbb E(UV')^s \le 4^s (\mathbb E U^2)^{s/2} \mathbb E(V')^s$.
3. **Iteration in Lemma 13:**
   - $\mathcal C \subset [x_1-4r, x_1+4r]\times[x_2-4r, x_2+4r]$ is partitioned by $\le 8\times 8 = 64 \le 100$ subsquares of side $\le r+1$ (diameter $\le r$), each at distance $\ge |x-y|_\infty - 4r$ from $y$. Subadditivity of $(\cdot)^{s/2}$ ($s/2 = 1/8$) and (25) give contraction by $100 \cdot 10^{-10} = 10^{-8} < 1/2$ per $4r$-step while distance $\ge 10r$.
   - At distances $< 10r$ (including small rectangles where no step is taken), unitarity and $|X| \le (2r+1)^2$ give $\|S_{Y'X}\|_2 \le 2r+1$, hence $\|S_{Y'X}\|_2^{1/4} \le (2r+1)^{1/4} \le 100 r^{1/4} e^{-|x-y|_\infty/(8r)}$.
4. **Identity in Lemma 14 Step $\langle1\rangle1$:**
   - For $2\times 2$ symmetric $g = \left(\begin{smallmatrix}a & b\\ b & d\end{smallmatrix}\right)$, $(I - i\lambda g)^{-1} g = \det(I-i\lambda g)^{-1} \left(\begin{smallmatrix}a - i\lambda(ad-b^2) & b\\ b & d - i\lambda(ad-b^2)\end{smallmatrix}\right)$, so $S_{xy} = 2i\lambda ((I-i\lambda g)^{-1} g)_{xy} = 2i\lambda G^0_{xy}/\det(I-i\lambda g)$, giving $G^0_{xy} = S_{xy}\det(I-i\lambda g)/(2i\lambda)$ identically (also verified in exact Gaussian rationals).
   - Conditioning on $q_x - q_y$ and the rest, $\bar q = (q_x+q_y)/2$ has density $\le 1/(\sqrt\pi w) < 1$ and shifts $g^{-1}$ by $\bar q I_2$, giving $\mathbb E\|g\|^{1/2} \le 10$ and $\mathbb E|\det(I-i\lambda g)|^{1/4} \le 11$ (since $\lambda \le 1$). Cauchy–Schwarz with Lemma 13 gives (28) uniformly in $|E| \le 4096$, using only $r \le r_*$ with no measurable selection needed.
5. **Spectral averaging in Lemma 15:**
   - Schur elimination gives $G^0_{xx}(E) = 1/(w v_x - b(E))$ and $R_{y|x}(E) = (G^{(x)}(E) p)_y$, independent of $v_x$, with $b'(E) = 1 + \sum_k c_k/(e_k - E)^2 \ge 1$.
   - Inequality (30) ($\rho_w(b) \le 10 \mathbb E_{v_x}|w v_x - b|^{-1/8}$) holds with wide margin ($\max (6+|b|)^{1/8}\rho_w(b) < 0.28 < 7.5$).
   - Change of variables $t = b(E)$ on each branch between genuine poles proves (31); canceled poles occur only on a finite (null) set of $v_x$, and a.s. simplicity of the finite spectrum follows from the non-identically-zero discriminant polynomial. Bounding $|u_j(x)u_j(y)| \le |u_j(x)|^2 |R_{y|x}(e_j)|^{1/8} + |u_j(y)|^2 |R_{x|y}(e_j)|^{1/8}$, applying (31) and (30), and integrating (28) over $[-4096, 4096]$ gives $2 \cdot 10 \cdot 8192 \cdot 10^3 r_*^{1/4} < 10^9 r_*^{1/4}$.
6. **Spectral tails in Lemma 16:**
   - Step $\langle1\rangle1$ proves the uniform $1/2$-mass decoupling bound for $|a|\le |E|/2$ at $|E|\ge 4096$ ($I_{\rm tail}/I_{\rm total} \le \frac43 \sqrt 2 \cdot 100 e^{-4096^2/144} \ll 1/2$).
   - Step $\langle1\rangle2$ obtains $\mathbb E|G^0_{xy}|^{1/2} \le (12/\sqrt{|E|}) \max_{j\sim x}\mathbb E|G^0_{jy}|^{1/2}$ ($x\neq y$) and $\le 5$ ($x=y$, hence globally by contraction). Inducting on $n\ge 0$ that $\mathbb E|G^0_{xy}|^{1/2} \le 5(12/\sqrt{|E|})^n$ whenever $|x-y|_1 \ge n$ (since every neighbor $j\sim x$ has $|j-y|_1 \ge n-1$) makes the iteration in Step $\langle1\rangle2$ completely explicit.
   - Step $\langle1\rangle3$ checks (30) for exponent $1/2$ ($\max(6+|b|)^{1/2}\rho_w(b) < 0.7 < 7.5$) and integrates over $|E|\ge 4096$ for $|x-y|_1 \ge 4$ (verified numerically for all $a'\ge 4$), using $\|\mu_{xy}\|_{\rm TV} \le 1$ for $a' < 4$.
7. **Infinite-volume limit in Theorem 17:**
   - Combining (29) and (32) yields $\mathbb E\|\mu_{xy}\|_{\rm TV} \le \min(1, A_* e^{-k_*|x-y|_1}) \le 2 e^{-\kappa |x-y|_1}$ via $\min(1,z) \le z^{\log 2/\log A_*}$ ($z > 0$).
   - Extending open squares $\Lambda_n = [-n,n]^2$ by $\sigma\operatorname{diag}(v|_{\Lambda_n^c})$ gives $\|H - \widetilde H_n\| \le 4J \le 8J$ and strong convergence to $0$ on the core $\ell_c^2$, hence on $\ell^2$, hence strong resolvent convergence. Convolution with the Poisson kernel $P_\epsilon$ proves vague convergence $\mu_{xy}^{(n)} \to \mu_{xy}$. Taking the supremum over a countable dense subset of $\{f\in C_c(\mathbb R): \|f\|_\infty \le 1\}$ gives measurability and pathwise $\|\mu_{xy}\|_{\rm TV} \le \liminf_n \|\mu_{xy}^{(n)}\|_{\rm TV}$, and Fatou concludes the $\mathbb Z^2$ bound.

---

### Question 6: Corollaries 18 and 19 against the cited node files

Checked directly against `dag.md` and `nodes/f-cut.tex`, `nodes/p-window.tex`, `nodes/h-spatial.tex`, `nodes/f-target.tex`, `nodes/z-table.tex`:

- **`nodes/f-cut.tex` (status: `accepted`):** Corollary 18 uses only `f-cut` (d), display (4), which gives $(N-1)m^{3/4}/(\sqrt{2\pi}\sigma T) = (N-1)m^{3/4}(M/w)/(JT)$ on any $N$-site patch, for any $m$-site observation set $B$ (and its complement by conservation) and any $T > 0$, at every $\sigma > 0$ (no strong-disorder restriction). All hypotheses match verbatim. Since $w \ge 2$, $M/w = 1/(w\sqrt{2\pi}) < 0.1995 < 1/5 < 1$, matching both uses in Steps $\langle1\rangle2$ and $\langle1\rangle3$.
- **`nodes/p-window.tex` (status: `accepted`):** Proved there only for $\sigma/J \ge 11.85$. Corollary 18 does **not** cite `p-window` as an input; it adapts the dyadic telescoping and triangular-kernel argument directly in $J$-units using Theorem 17 (Duhamel cut error $2Jt(8l+4)e^{-\kappa l}$) and `f-cut` (d), (4). Every constant was recomputed:
  - $2l+1 \le 3 + (4/\kappa)\log(2s) \le (3+4/\kappa)b(s) = \sqrt{D_{\rm win}} b(s)$;
  - cut comparison for windows $s, 2s$: $\le 2(8l+4)/s$ each; two `f-cut` errors: $\le 2(2l+1)^2 m^{3/4}/s$; combined $\le 18 D_{\rm win} m^{3/4} b(s)^2/s$;
  - dyadic sum $\sum_{j\ge 0} (j+1)^2 2^{-j} = 12$ gives $216 m^{3/4} D_{\rm win} b(s)^2/s \le W_m b(s)^2/s$ ($W_m = 256 m^{3/4} D_{\rm win}$);
  - plateau difference (34): $[(2l+1)^2 + (4l+3)^2](M/w) \le 4(l+1)^2$ for all $l \ge 0$; optimizing $s = \frac12 m^{3/8}\sqrt{l+1} e^{\kappa l/2}$ gives $16 m^{3/8}(l+1)^{3/2} e^{-\kappa l/2}$ per doubling $l \mapsto 2l+1$; ratio $2^{3/2} e^{-\kappa(l+1)/2} \le 2^{3/2} e^{-2} \approx 0.3828 < 1/2$ for $\kappa(l+1)\ge 4$, summing to (34); for $\kappa(l+1) < 4$, RHS $\ge 32 e^{-2} \approx 4.33 > 1$;
  - triangular return average + Cauchy–Schwarz + $\max_{s\ge 1} b(s)^2/\sqrt s = 16\sqrt 2 e^{-3/2} \approx 5.049 < 16$ gives (35).
- **`nodes/f-target.tex` (status: `open`):** Target (1) asks for $0 < \alpha < 1$ and volume-independent $C_B$ such that $\mathbb E\sum_{0<|E_i-E_j|\le\delta} |u_i(o)u_j(o)\langle u_i, \mathbf 1_B u_j\rangle| \le C_B (\delta/J)^\alpha$ for $0 < \delta < J$, $\sigma = 2.309 J$, $B = \{|x-o|_\infty \le 10\}$ ($m = 441$), and all open squares $\Lambda \supseteq B$. Equation (35) of Corollary 18 proves this inequality (for all finite open rectangles containing $o$, all $2 \le \sigma/J \le 3$, and $0 < \delta \le J$) with $\alpha = 1/2$ and $C_B = 16 m (2 + 4 W_1)$.
- **`nodes/h-spatial.tex` (status: `accepted`) & `nodes/z-table.tex` (status: `accepted`):** Cited only for comparison in the additional spatial check (pure point spectrum argument matches `h-spatial` (c) Step $\langle2\rangle3$, and the report accurately states that the new shell bound is vacuous at $R=10$ and does not beat the ceiling $0.999944565749$ of `z-table`).
- **Corollary 19:** Checked for every $r \ge 10^6$: $\lambda = 10^6/r \le 1$, $l' = \lceil 8 r / 10^6\rceil \le 9 r / 10^6$, $r_{10000} \ge 3.91 r > 2r$, Lemma 12 steps 3–5 give contraction multiplier $< 10^{-5}$ (so $100 \cdot 10^{-5} < 1/2$ in Lemma 13), and Lemma 14 holds with $(2\lambda)^{-1} \le r$. For the original list (24), if $\mathcal C \cap R \neq \emptyset$ then the longer side of $R$ is $\ge 2r+1$, satisfying Lemma 8(a),(c) at radius $2r$ (even for narrow $R$ down to width $1$); if $\mathcal C \cap R = \emptyset$ then $U = 0$. The finite rational-interval verification in Step $\langle1\rangle2$ is sound: $\mathbb E U^2$ is Lipschitz in $E$ with constant $(n')^2$ (since $\mathbb E|v|/w = \sqrt{2/\pi}/w < 1$), tail cutoff error is $\le 2(n')^2 e^{-k^2/18}$, and the cube-upper-bound densities are dominated uniformly in $|E|\le 4096$ by the integrable product $\prod_x \exp(-((|q_x|-4097)_+)^2/18)$.

---

### Question 7: Independent exact rational and high-precision checks on small 2D patches

Two deterministic verification scripts were written and run in `theory/large_t/review56_gemini_scratch/` (zero sampling, single core at `nice -n 10`):

1. **`review56_gemini_scratch/verify_identities.py`**
   Command: `nice -n 10 python3 -B /home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/review56_gemini_scratch/verify_identities.py`
   - **Lemma 1 (exact Gaussian rationals $\mathbb Q(i)$ on a $3\times 3$ 2D patch with 5 ports including 2 coincident ports at site 4):** verified $S = S^{\mathsf t}$ and $S^* S = I$ identically; verified formula (1) identically when removing 2 ports including 1 of the 2 coincident ports; verified Step $\langle1\rangle3$ before-closure trace identity and single-removal energy change formula identically for 2-component site data.
   - **Averaging convention (60-digit `mpmath` on a $3\times 3$ 2D patch):** verified $\partial_r \arg\det\mathcal L(r) = \operatorname{tr}(D'(r)\operatorname{Im} G(r))$ with both positive ($+1$) and negative ($-1/(2+r)^2$) diagonal derivatives to error $7.04 \times 10^{-37}$.
   - **Section 2 & Lemma 3 (exact `sympy`):** verified triple singular values $\{1, \sqrt 3\}$, Jacobian $3\sqrt 3$, matrix of $Q_{\rm triple}$ in basis $(b_1, b_2, n)$, Step $\langle1\rangle2$ block elimination formula, Step $\langle1\rangle5$ Schur identity $b^{\mathsf t} G_\eta b = b^{\mathsf t} G_r b + (b^{\mathsf t} u_r)^2/(s-e_r)$, and $\partial_s e_r = -(P_{\rm plane} G_r p)^{\mathsf t}(P_{\rm plane} G_r p)$ identically.
   - **Section 3 / Lemma 4 (60-digit `mpmath` on a miniature 2D square tile $V = [-3,3]^2\setminus\{\text{4 corners}\}$ + 24 boundary sites $B$ with 4 corner triples + 8 exterior sites $E$, with coincident artificial ports $\lambda > 0$ on root, $I, O, B$):** verified $k_* = (\widehat D - i I)^{-1}\widehat k = P(D-iP)^{-1}k$ ($<10^{-50}$), $|S_{j'a}| = 2|\widehat k^{\mathsf t} u_P|$ ($<10^{-50}$), $c'(r) = -\|(A_0^{-1}p_0)_{Z^+}\|^2$ and $g'(r) = -u_{Z^+}^{\mathsf t} u_{Z^+} - (c'/a_0) g^2$ ($<10^{-30}$), formula (7) ($<10^{-48}$), and exact tridiagonal structure / $|\det| = 1$ cofactor on paths $P_y$ for both corner and side sites $y\in Z$ ($<10^{-55}$).
   - **Section 7 / Proposition 10 (exact `sympy` on $3\times 3$ and $4\times 2$ patches):** verified Step $\langle1\rangle7$ Substep $\langle2\rangle1$ internal trace identity, $h_c(z) = \det(S(z)) H_c(z)$ and $|\det S(z)| = 1$ on $|z|=1$, and commutator identity (21) identically.
   - **Section 9 / Lemmas 14–15 (exact `sympy` and 60-digit `mpmath` on a $3\times 3$ 2D patch):** verified $G^0_{xy} = S_{xy}\det(I - i\lambda g)/(2i\lambda)$ identically in $\mathbb Q(i)$ for 4 distinct site pairs; verified $G^0_{xx} = 1/(w v_x - b(E))$, $R_{y|x}(E) = (G^{(x)}(E) p)_y$, and at all 9 eigenvalues $b(e_j) = w v_x$, $|u_j(x)|^2 = 1/b'(e_j)$, and $u_j(y)/u_j(x) = R_{y|x}(e_j)$ to $< 10^{-45}$.
   - **Elementary constants (exact `sympy`/`mpmath`):** verified Legendre $L^\infty/L^2$ constant $9$, Gram $\lambda_{\min} = 0.065741\ldots > 1/16$, dyadic sum $\sum_{j\ge 0}(j+1)^2 2^{-j} = 12$, $\max_{y\ge 0}(1+\log 2+y)^2 e^{-y/2} = 5.04886\ldots < 16$, $2^{3/2} e^{-2} = 0.382786\ldots < 1/2$, $32\sqrt{1/2} e^{-2} > 1$, and $M/w < 1/5$ for $w \ge 2$.

2. **`review56_gemini_scratch/verify_extra.py`**
   Command: `nice -n 10 python3 -B /home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/review56_gemini_scratch/verify_extra.py`
   - **Lemma 4 Step $\langle1\rangle5$ full multivariate polynomial expansion (exact `sympy` on a $2\times 3$ outer patch with symbolic shifts $r$, artificial absorptions $\lambda$, and general Schur matrices $S_I, S_B$):** verified that in the full expanded 6-variable polynomial $(b_\lambda/e_*)^{\mathsf t}\operatorname{adj}(D_O) l_b$, the coefficient of $\prod_{x\in O\setminus P_y} t_x$ equals $\pm (b_\lambda/e_*)_{\rm start}(l_b)_y$ identically, with zero dependence on $r$ or on $t|_{P_y}$.
   - **Proposition 10 Step $\langle1\rangle2$ first-variation cross-term identity (exact `sympy`):** verified $\mathcal E_{S'}(f + t'\psi) = \mathcal E_{S'}(f) + (t')^2\mathcal E_{S'}(\psi) - 2 t' r^2 \sum_D \mathbf 1_{\mathcal P_D} |H_{c,D}^0|$ identically.
   - **Lemma 1 (2) cutoff-Cauchy mean (50-digit `mpmath` quadrature at $a_0 = 10^{-6}$):** verified $|\mu| \le 0.5 \ll 10^5$ for $|g|\ll \sqrt{a_0}$ and $|\mu| \le 2.21\times 10^{-4} \ll 100 = 10^5\sqrt{a_0}$ for $|g| = 2\sqrt{a_0}$.
   - **Parameter hierarchy & threshold inequalities:** verified all explicit scale inequalities across Lemmas 4, 5, 12, 16, Corollaries 18–19 (Lemma 12 multiplier $4.47\times 10^{-224} < 10^{-10}$; Corollary 19 multiplier $2.38\times 10^{-6} < 10^{-5}$; Lemma 16 tail ratio $1.5\times 10^{-50597} < 3/8$; Lemma 16 (32) for $a' \ge 4$; Corollary 18 (34) quadratic numerator bound for $l \ge 0$).

All checks passed without a single discrepancy.

---

## 3. Assessment of novelty and improvement claims

The report's claims of novelty and improvement over earlier nodes are **accurate and appropriately qualified**:
- Previous accepted localisation results in the project record (`h-certificate`, `h-spatial`, `p-window`) required strong disorder $\sigma/J \ge 11.85$ (later $11.249903$), and energy-resolved bounds at $\sigma/J = 2.309$ (`s-energy`, `h-bands`) left a central energy band open. Theorem 17 establishes full-spectrum exponential dynamical localisation with explicit constants across the entire window $2 \le \sigma/J \le 3$ (including $\sigma/J = 2.309$), uniformly over finite open rectangles and on $\mathbb Z^2$.
- Corollary 18 extends the volume-uniform $O(\log^2(JT)/(JT))$ window rate and exponential finite-cut plateau error to $2 \le \sigma/J \le 3$ and resolves the open small-gap target `f-target` (1) with $\alpha = 1/2$ and explicit $C_B$.
- The report candidly documents (Obstruction O2 and §11–§13) that the resulting $\kappa$ is astronomically small, does not meet the practical computational target ($\kappa \ge 1/30, C \le 100$) needed to compute the radius-10 plateau to $0.01$, and does not improve the practical all-time escape ceiling of `z-table`.
- Its comparison with previous obstructions (`z-obstruction`, `zb-obstruction`, `zb-fits`) and its attribution of ideas to the unrefereed 2026 manuscripts (used strictly as inspiration, with every required step proved from scratch) are accurate.

---

## 4. Statements that may enter the record as `accepted`

No repairs are required. The following statements from `REPORT56.md` may be recorded as `accepted` (each with the exact hypotheses, explicit constants, and dependencies below):

### Statement 1 (Theorem 17: Full-spectrum effective dynamical localisation on $2 \le \sigma/J \le 3$)
- **Dependencies:** `dictionary` only (self-contained; uses no earlier localisation nodes).
- **Statement:** Let $H = -JA + \sigma\operatorname{diag}(v)$ with independent standard Gaussian $v_x$, on $\mathbb Z^2$ or on any finite open rectangle (induced subgraph), with $2 \le \sigma/J \le 3$. Define the integer recursion
  $$\begin{gathered}
  L_j = 2^j 10^{10^{13}},\qquad Q(j) = 2^{100 L_j^3},\qquad \mathscr B_j = 2^{Q(j)^{1000}},\qquad S_j^\circ = 2^{Q(j)^{10000}},\\
  D_* = \mathscr B_0^{100},\qquad M_0 = 2^{D_*^{20}},\qquad n_0 = 2^{4 M_0^{1000}},\qquad j_* = 2 D_* n_0,\\
  n_{a+1} = S_{n_a}^\circ M_0^{1000}\quad(0 \le a < j_*),\qquad r_* = L_{n_{j_*}}^{100},
  \end{gathered}$$
  and set
  $$A_* = 10^{10} r_*^{1/4},\qquad k_* = \frac{1}{32 r_*},\qquad C = 2,\qquad \kappa = k_*\frac{\log 2}{\log A_*}.$$
  Then for all sites $x, y$ in the ambient volume,
  $$\mathbb E\sup_{t\in\mathbb R}\lvert\langle x\rvert e^{-itH}\lvert y\rangle\rvert \le \mathbb E\|\mu_{xy}\|_{\rm TV} \le \min\!\big(1,\, A_* e^{-k_*|x-y|_1}\big) \le 2 e^{-\kappa |x-y|_1}.$$
  In particular, on $\mathbb Z^2$, for every integer $a_d \ge 1$ the expected supremum over $t\in\mathbb R$ of the probability at Manhattan distance at least $a_d$ from a site launch is at most
  $$8 e^{-\kappa a_d}\!\left(\frac{a_d}{1 - e^{-\kappa}} + \frac{e^{-\kappa}}{(1 - e^{-\kappa})^2}\right),$$
  and $H$ has almost surely pure point spectrum throughout $2 \le \sigma/J \le 3$.

### Statement 2 (Corollary 18: Benchmark window rate, finite-cut plateau error, and resolution of `f-target`)
- **Dependencies:** Statement 1 (Theorem 17), `f-cut` (specifically `f-cut` (d), display (4)), `dictionary`.
- **Statement:** Under the hypotheses and with $\kappa$ of Statement 1, put
  $$D_{\rm win} = (3 + 4/\kappa)^2,\qquad W_m = 256 m^{3/4} D_{\rm win},\qquad b(s) = 1 + \log(2s),\qquad D_{\rm gap} = 2 + 4 W_1.$$
  For a site launch $o$ and the projection $Q = \mathbf 1_{\mathcal F}$ onto any $m \ge 1$ sites, or its complement $Q = 1 - \mathbf 1_{\mathcal F}$:
  1. *(Window rate)* On $\mathbb Z^2$ and on every finite open rectangle containing $o$, the ordinary time average $\bar p_T(Q)$ differs from the plateau $\Pi(Q)$ of the same ambient volume by at most $W_m b(JT)^2/(JT)$ for all $JT \ge 1$.
  2. *(Finite-cut plateau error)* Restricting the ambient volume to its intersection with the square $\{x : |x-o|_\infty \le l\}$, the two plateaux differ by at most $32 m^{3/8}(l+1)^{3/2} e^{-\kappa l/2}$ for every integer $l \ge 0$. (More generally, any uniform correlator bound $C' e^{-\nu|x-y|_1}$ with $C' \ge 1, \nu > 0$ gives $32\sqrt{C'/2}\, m^{3/8}(l+1)^{3/2} e^{-\nu l/2}$.)
  3. *(Small-gap weight, resolving `f-target` (1))* On every finite open rectangle containing $o$, for all $0 < \delta \le J$,
     $$\mathbb E\sum_{0 < |E_i - E_j| \le \delta} \lvert u_i(o) u_j(o) \langle u_i, Q u_j\rangle\rvert \le m D_{\rm gap} (\delta/J) b(J/\delta)^2 \le 16 m D_{\rm gap} \sqrt{\delta/J}.$$
     In particular, at $\sigma = 2.309 J$ and $B = \{|x-o|_\infty \le 10\}$ ($m = 441$), target (1) of `f-target` holds with $\alpha = 1/2$ and $C_B = 16 \cdot 441 \cdot (2 + 4 W_1)$.

### Statement 3 (Corollary 19: Finite-box replacement test at the benchmark)
- **Dependencies:** Statement 1 (Theorem 17, specifically §§8–10 and Corollary 11 for the original list passing), `dictionary`.
- **Statement:** Fix $w = \sigma/J = 2309/1000$, and let a nonempty finite list of integers $r \ge 10^6$ be given. For each listed $r$ and $E \in [-4096, 4096]$, test all subrectangles $R \subset [-4r, 4r]^2$ containing $0$ with the true Gaussian field, arbitrary masks of strength $\lambda = 10^6/r$ inside $\{|i|_\infty < 2r\}$, filled on $\mathcal C = \{i\in R: 2r \le |i|_\infty \le 4r\}$, and $X$ equal to all present ports in $\{|i|_\infty \le r\}$. Let $\mathsf F_{\rm test}(r, E)$ be the maximum of $\mathbb E\|S_{\mathcal C X}\|_2^2$ over these finitely many choices. If
  $$\max_{|E|\le 4096}\ \min_{r\text{ listed}} \mathsf F_{\rm test}(r, E) < 10^{-160},$$
  then Statement 1 (Theorem 17) holds at $w = 2309/1000$ with $r_*$ replaced by the largest listed $r$. The strict inequality is verifiable by a finite rational-interval computation whenever it holds, and the list $\{L_{n_1}^{100}, \dots, L_{n_{j_*}}^{100}\}$ from (24) satisfies it analytically with bound $10^{-1900}$.

### Statement 4 (Obstructions O1 and O2, §12)
- **Dependencies:** `dictionary` (and Statement 1 / §§3, 7 for O2).
- **Statement:**
  - *(O1)* No positive-probability conditional branch selected from a Gaussian site variable (with other sites exposed and fixed reference and port strength) can achieve exact single-site phase averaging $\mathbb E[z/(1-bz)] = 0$ for all $|b| < 1$.
  - *(O2)* At the cell densities $p(L_j) = 2^{-L_j^3}$ of §3, the probability of any stage-$n$ root within radius $l$ is at most $2(2l+1)^2 2^{-L_n^3}$, requiring $2l+1 \ge 2^{L_n^3/2}/2$ for probability $1/2$; single-site barrier probability for $q_i \ge L$ ($w \le 3, |E|\le 4096$) is at most $\exp(-(L-4096)^2/18)$; and the rate (33) satisfies $\kappa < 1/(32 L_0^{100})$.
