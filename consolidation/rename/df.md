# Rename table for prefix df (REPORT54, referee REVIEW54)

All nodes of this prefix concern the infinite square lattice `\Z^2`, `H=-JA+\sigma\operatorname{diag}(v)` with `v_x` independent standard
Gaussians, `J,\sigma>0`, and the averaged population `p_t(x)=\E|\langle x,e^{-itH}o\rangle|^2`. Time is physical (`z=J|t|`, `w=\sigma/J`,
`h=J/\sigma` as in the dictionary) unless a node says otherwise; each node states its units. REPORT54 and REVIEW54 write `q` for the
momentum transfer (a point of the torus `[-\pi,\pi]^2`, `dm=dq/(2\pi)^2`); `q` is not reserved and is kept. The notions below are new
here and each is defined in the first node that uses it (they are listed for the dictionary in the final message of the
transcription): `F(q,t)=\sum_xe^{-iq\cdot x}p_t(x)` (density transfer function; the letter `F` is the dictionary's bridge-range law,
which is not used in this prefix), `F^\lambda(q)` and `\bar F(q,T)` (Abel and Cesaro averages in time), `K(q)=\mu_q(\{0\})`, `\mu_q` (the
positive gap probability of the density wave), `\widehat\Pi(q)=\sum_xe^{-iq\cdot x}\Pi_{xo}`, `M_\Pi=\sum_x\Pi_{xo}`, `m_0=1-M_\Pi`,
`C_t=\sum_xp_t(x)^2`, `C_\Pi=\sum_x\Pi_{xo}^2`, `C(p)` (collision of a law), `C^\lambda`, `c_q(x)`, `D_R` (the diamond `\{|x|_1\le R\}`),
`P^\diamond_R` (its escape). REPORT54 writes `M_\Pi`, `m_0` as the dictionary's; the dictionary has no entry `M_\Pi`: it is defined in
`df-gap`. Letters not listed are the report's and are local to the node that uses them (for example `a`, `b`, `r`, `s`, `u`, `x`, `y`,
`\epsilon`, `\delta`, `\alpha`, `\eta`).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\mathfrak M_2` (REVIEW54: `M_2`) | `\mathfrak M_2` | `\sum_xx_1^2p(x)` (equal to the same sum in `x_2`) | kept; the unsubscripted `M` is reserved (`1/\sqrt{2\pi}`), the fraktur letter is not |
| `b(q)=d_q/2` (3.1), `b_1,b_2` (3.5 step 6) | `\beta(q)=2-\cos q_1-\cos q_2`; `\beta_i=1-\cos q_i` (so `\beta(q)=\beta_1+\beta_2`) | coefficient of the moment bound; summands of `m_2,m_4^+` | the report uses `b` for two different things; `b` is also the resolvent height in the cp nodes |
| `d_q=4-2\cos q_1-2\cos q_2` | `\phi_q` | `4-2\cos q_1-2\cos q_2=2\beta(q)` | `d` is reserved (`d=R+1`) and the report uses both in 3.1 and 3.7 |
| `A_R(t)`, `A_R` (escape from the diamond) | `P^\diamond_R(t)`, `P^\diamond_R(p)=p(\Z^2\setminus D_R)` | diamond escape of `p_t` (of a law `p`) | `A` is the adjacency matrix, `\mathcal A_R` the Abel escape; `P_R` is the square escape |
| `D_R` | `D_R` | `\{x:\abs x_1\le R\}` | kept, local; the phase operator `D` of 3.2 is renamed |
| `a_{\rm in}^\pm`, `a_{\rm out}^\pm` | `a^-_{\rm in}`, `a^+_{\rm in}`, `a^-_{\rm out}`, `a^+_{\rm out}` | inf and sup of `1-c_q` inside and outside `D_R` | kept (local) |
| `Q=(\theta+\phi,\theta-\phi)` (random frequency; `\theta,\phi` independent) | `\mathbf u=(\theta_1+\theta_2,\theta_1-\theta_2)` mod `2\pi`, `\theta_1,\theta_2` independent | the triangle-product frequency law of `df-transfer` (d) | `Q_d` is reserved; `\phi` is used for `\phi_q`; REVIEW54 uses `s,t` for the two triangle draws and `t` is time |
| `B(x)=\operatorname{sinc}^2(\cdot)\operatorname{sinc}^2(\cdot)` | `\mathsf T_d(x)` | the spatial transform of the law of `\mathbf u` | `B_R` is the square; `B` is a matrix in other nodes |
| `I=\E_Q(1-F(Q))` (REVIEW54) and `\E_Q[1-F(Q,t)]` | `\mathsf Y_d(p)=\E_{\mathbf u}[1-F_p(\mathbf u)]` | weighted frequency average of `1-F` | `I` is an interval/identity elsewhere |
| `D` (diagonal operator with entries `e^{iq\cdot x}`, 3.2) | `\mathsf W_q` | the phase operator `\operatorname{diag}(e^{iq\cdot x})` on an open square | `D` is the diamond (3.1) and the clock matrix (3.6) |
| `B(z)=\min(2z^2,\mathsf f_{216}(z^2))` (3.5 statement) | `\mathsf V(z)` | moment budget | `B` is the square and `\mathsf B` the trading-pair constant of `fc-budget` |
| `W_a(x)=(1-\abs x_2^2/a)_+` (3.4 step 4) | `\varpi_a(x)` | hat weight | `W_a` is the window map of `d-hopping`; `w` is `\sigma/J` |
| `E_k`, `E` (3.4 step 2; 3.6 step 3) | `\mathfrak E_k`, `\mathfrak E` | full-space error charge of the grid; coefficient error of the clock stack | `\E` is the expectation, `E` also an energy |
| `G` (cut norm bound, 3.6) | `\mathfrak G` | bound for the clock-space cut norm | `G` is the resolvent |
| `C_F` (cut, 3.6) | `\mathsf C_F` | hopping map from the patch `F` to its one-step exterior (`=C^*` of `cp-certificate`) | `C_t` is the collision |
| `D=a+b+iH_F`, `K_F=I-2aD^{-1}`, `h_j=K_F^je_o`, `H_F` | `\Omega=a+b+\ii\mathcal H_F`, `\mathsf K=I-2a\Omega^{-1}`, `h_j=\mathsf K^je_o`, `\mathcal H_F` | Cayley data of `cp-certificate` | the notation of `cp-certificate`, which `df-clock` cites; the letter `h` is local in `df-clock` (not `J/\sigma`) |
| `d_j,r_j` (defects, 4.4) | `\mathsf d_j`, `r_j` | update defect and solve residual | `d` is reserved |
| `M_a=4(1+4a)^4e^{8a}` (3.7 step 3) | `\mathfrak n_a` | product-density bound | `M` is reserved |
| `G_a=10+80a+256a^2` (3.7 step 3) | `\mathfrak g_a` | Taylor constant | `G` is the resolvent, `g` a gap |
| `w_a=\operatorname{erfc}(a/h)` (3.7) | `e_a=\operatorname{erfc}(a/h)` | complementary error function at `a/h` | `w=\sigma/J` has its dictionary meaning |
| `\tau=\min(0.1,1/(1+|V_o-V_{(1,0)}|))` (3.6 step 4) | `\vartheta` | time threshold of the short-time upper bound | `\tau` is reserved (dictionary) |
| `p^\lambda(v,x,y)` (3.6 step 5) | `P^\lambda_V(x,y)` | Abel landing matrix of a real field `V` | the report writes the field as `v`, which is the Gaussian variable; `P^\lambda_V(\cdot,o)=\pi^\lambda_V` of `cp-plateau` |
| `C(p^\lambda(v))` and its limit (3.6 step 5) | `\mathcal C^\lambda(V)`, `\mathcal C^0(V)` | collision of the quenched Abel law, and its zero-rate limit | `C^\lambda` is the annealed Abel mean of `C_t` |
| (none) | `\mathcal L`, `\nu_{\mathsf D}` | generator of the Hilbert--Schmidt conjugation group and the spectral measure of the test `\mathsf D=\operatorname{diag}(g)` | the transcriber's names for the referee's "Hilbert--Schmidt spectral measure of the commutator" (`df-queries`, remark `Reading`) |
| `\mathcal R` (remainder in (12)) | `\mathcal R` | remainder | kept |
| `\mathcal B_1,\mathcal A_2` (3.7) | `\mathcal B_1(a,x),\mathcal A_2(a,x)` | the face integrals of `f-expansion` (c) | kept |
| `\Gamma_k` (3.7) | `\Gamma_k` | `(2\pi)^{(k-1)/2}/\sqrt k` | kept (local) |
| `\hat\Pi` | `\widehat\Pi(q)=\sum_xe^{-iq\cdot x}\Pi_{xo}` | transform of the plateau | the report does not define it; the definition is the transcriber's reading (remark `Reading` of `df-gap`) |
| `C_t`, `C_\Pi`, `C^\lambda`, `C(p^\lambda)` | `C_t`, `C_\Pi`, `C^\lambda`, `C(p^\lambda)` | collisions | kept; the dictionary's `C_d` has an index `d`, these have `t`, `\Pi`, `\lambda`, an argument; each defining node says so |
| `F(q,t)`, `F^\lambda(q)`, `\bar F(q,T)` | same | transfer function and its time means | kept; the dictionary's `F(z)` is the bridge-range law; each defining node says the letter is the multiplier here |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| 3.1 statement, first line of (1) | df-transfer | (1) |
| 3.1 statement, second line of (1), and REVIEW54 section 1 step 3 | df-transfer | (2) |
| 3.1 step 4, display (2) | df-transfer | (3) |
| 3.3 statement, display (5), orbit bound of 3.3 step 2 | df-transfer | (4), (5) |
| 3.2 statement, display (3) | df-gap | (3) |
| 3.2 statement, display (4) | df-gap | (1), (2) |
| 3.3 statement, displays (6), (7) | df-gap | (4), (5) |
| 3.2 step 4, 5 (counterexamples), "What failed" first item | df-existence | (1), (2) |
| 4.1 tables, `scratch54/finite.csv`, 3.4 display (8) | df-grid | (1) for (8); the tables are not numbered |
| 3.5 statement, display (9) | df-floors | (1) |
| 3.5 step 6, display (9a) | df-floors | (2) |
| 3.6, 4.3, 4.4 | df-clock | (1) for `\delta` |
| 3.6 step 5 | df-queries | (1) |
| 3.7 statement, displays (10), (11), (12) | df-strong | (1), (3), (4) (the Cesaro version of (10) is (2)) |
| 3.7 steps 3 and 4, displays (13), (14) | df-strong | (5), (6) |
| 4.2, 4.5 | df-numerics | tables |
| 5, 6 | df-open | (none) |
