# Rename table for prefix fb (REPORT53, referee REVIEW53)

All nodes of this prefix concern the static Gaussian channel of the square lattice, `H=-JA+\sigma\operatorname{diag}(v)`, in Fourier
space: the fibres `B_t(q)` of the Hilbert-Schmidt channel, the multiplier `g_t(k)` of the mean unitary `M_t=\E U_t`, and the momentum
kernel `P_t(dk|p)`. REPORT53 and REVIEW53 use `z=J|t|`, `w=\sigma/J`, `h=J/\sigma=1/w` (REVIEW53), `\epsilon(k)=-2J(\cos k_1+\cos k_2)`,
the Haar **probability** measure `dk` on `\mathbb T^2=[-\pi,\pi)^2`, and `\hat u(k)=\sum_x e^{-ik\cdot x}u(x)`. These are kept. `z`, `w`, `h`
have their dictionary meanings (the dictionary has `h=J/\sigma`; `z=J|t|` and `w=\sigma/J` are the project's benchmark letters, defined in each
node). The new objects `g_t(k)`, `B_t(q)`, `\mathsf D(q,f)`, `Z(q)`, `P_t(dk|p)`, `\epsilon(k)` are defined in the first node that uses them
(`fb-fibres` for the fibre objects and `g_t`, `\mathcal C_u`; `fb-coherent` for `P_t`; `fb-enclosure` for the anchored spectral measure) and
are repeated in each statement that uses them, so that no node of this prefix needs another for a definition.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `T_a` (lattice shift `T_a\delta_x=\delta_{x+a}`) | `\mathsf T_a` | translation by `a\in\Z^2` | `T` without subscript and `T_f` are reserved (window, resolvent map); the sans-serif letter is local to the prefix |
| `D` (orthogonal square symmetries) | `\mathsf O` | the eight symmetries of the square lattice acting on `k,p,q` | `D(q,f)` is the fibre operator; `d` and `D(h)` (of `d-plateau`) are used elsewhere |
| `D(q,f)` | `\mathsf D(q,f)` | `(\mathsf D(q,f)u)^\wedge(k)=f(k)\hat u(k-q)` | kept, in sans-serif; the letter `D` also denotes a cutoff degree in `fb-enclosure` and `fb-bridge` (italic there) and the function `D(h)` of `d-plateau` |
| `D_0` | `\mathsf D_0` | `\mathsf D_0f=(\int f\,dk)\mathbf 1`, the fibre of the site pinching | kept, sans-serif |
| `C_u(k,l)` (covariance kernel) | `\mathcal C_u(k,l)` | `\sum_{a,b,s}c_{ab}(s)e^{-ik\cdot a+il\cdot b-iu\cdot s}` | `C_d` is reserved; bare `C` is the constant of the beam envelope (`fb-beam`) |
| `b=(\pi,\pi)` | `\mathbf c=(\pi,\pi)` | checkerboard vector | `b_\ast` is reserved and `b` is the shift parameter in `fb-beam` and the Laplace abscissa in `fb-strong`, `fb-majorant` |
| `p_a`, `c_a`, `b_a` (Bessel coefficients of the bond expansion) | `\mathfrak p(a)`, `\mathfrak c(a)`, `\mathfrak g(a)` | `\sqrt\pi\int_0^a\mathcal J_0(2s)ds`, `-\sqrt\pi\mathcal J_1(2a)/2`, `\sqrt\pi\mathcal J_0(2a)/2` | `p_t` is reserved; `\mathfrak p,\mathfrak c,\mathfrak g` are the letters of `d-hopping` for the same functions |
| `J_0,J_1` (Bessel functions) | `\mathcal J_0,\mathcal J_1` | Bessel functions of the first kind | `J` is reserved (the hopping), as in `d-hopping` |
| `s_j(k,p)`, matrices `S=I,\operatorname{diag}(1,-1),\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)`, `i_j,d_j,x_j` | `\mathsf s^{\mathrm I}_j,\mathsf s^{\mathrm Z}_j,\mathsf s^{\mathrm X}_j` and `\mathsf s\odot\mathsf r` | the three symbols of an oriented bond, `(1,e^{-ik_j})\Sigma(1,e^{ip_j})^{\mathsf T}` with `\Sigma=I`, `\operatorname{diag}(1,-1)`, the swap | `d` and `S` are used with other meanings in the node; the superscripts are the labels `I_e,Z_e,X_e` of `d-hopping` |
| `w_a=\operatorname{erfc}(a/h)` | `\operatorname{erfc}(a/h)` written out | | `w=\sigma/J` is the disorder ratio |
| `S_e F=F\circ\theta_e` (shifts of the field space) | `\mathsf S_e` | unitary shifts of `L^2(\Omega)` | `S` is the sum of squared residence fractions and `\mathfrak S_p` a Schatten class |
| `F` (function on field space, `e^{ikx}F(\theta_xv)`) | `\Psi` | a function of the shifted field | `F` is reserved; `\Psi` is local to `fb-enclosure` (it is not the plateau map `\Psi` of `d-structure`, which does not occur in this node) |
| `D_\lambda=(4iz)^{-1}\partial_\lambda` | `\Theta=(4\mathrm iz)^{-1}\partial_\lambda` | differential operator of the frequency reconstruction | `D` is the cutoff degree |
| `A_k`, `A_{k,L}` (spectral probabilities) | `\mu_k`, `\mu_{k,L}` | probability measure on energies with characteristic function `g`, and its torus version | `A` is the adjacency |
| `A_L=2L(L+1)` | `\mathfrak A_L` | constant of the instantaneous ceiling | `A` is the adjacency |
| `d_*`, `d` (standard deviation `sw/L`), `d_b` | `\varpi_\ast`, `\varpi`, `\varpi_{\mathrm b}` | `\varpi_\ast=w/17`; `\varpi=sw/L`; `\varpi_{\mathrm b}=\min\{1/4,(w/4-\sqrt{\pi/2})/6\}` | `d` is reserved (distance) |
| `P=10^{36}` | `\mathfrak P=10^{36}` | denominator of the rounded coefficients | `P` is the escape `P_R` and `\Sp`; the letter `P_t(dk|p)` of the momentum kernel is kept (it carries two momenta) |
| `S_0=10^8`, `S_c=10^7` (integer scales) | `\mathfrak s_0=10^8`, `\mathfrak s_{\mathrm c}=10^7` | scale of the stored matrices, scale of the cosine table | `S` is the residence sum and `\mathfrak S_p` a Schatten class |
| `V` (sum of absolute integer entries) | `\mathfrak V` | | `V_d` is reserved and `V=\sigma\operatorname{diag}(v)` is the disorder term |
| `e` (total analytic error) | `e_{\mathrm{an}}` | | `\ee` is the exponential |
| `Z_x(s)` (Brownian bridges) | `\beta_x(s)` | independent unit Brownian bridges on `[0,1]` | `Z(q)` is the multiplication operator |
| `I` (embedding of multipliers, `If=D(0,f)`) | `\iota` | `\iota f=\mathsf D(0,f)`; `\iota^\ast` its adjoint | `I` is the identity |
| `Q` (projection on invariants) | `\mathsf Q` | orthogonal projection onto the invariant vectors of the conjugation group | `Q_d` is reserved; the sans-serif letter is local to `fb-plateau` |
| `D` (momentum bin) | `\Omega` | measurable subset of `\mathbb T^2` of positive Haar measure | `D` is the operator `\mathsf D(q,f)` |
| `\mathcal U_t` (conjugation by the sample unitary on the tracial space) | `\mathcal W_t` | `X\mapsto U_t X U_t^\ast` on `\mathcal H_{\mathbb T}` | `\mathcal U` is a constant in `d-structure` |
| `\mathbb T` (trace per site) | `\tps` | the project's trace per site | dictionary macro; `\mathbb T^2` is the momentum torus |
| `N` (frequency cutoff, `N=19`) | `N` | kept (local) | `N` is also the number of sites of a torus and the power of two in `fb-diamond`; each node says which |
| `U_t=e^{-itH}`, `M_t=\E U_t` | `U_t`, `M_t` | sample unitary, mean unitary | kept; `U_d` is reserved only with the subscript `d`; bare `M` is the dictionary's `(2\pi)^{-1/2}`, `M_t` carries its subscript |
| `\widehat p_t(q)` | `\widehat p_t(q)` | `\sum_xe^{-iq\cdot x}p_t(x)` | kept; `p_t` is the dictionary's population |
| `P_t(dk|p)`, `P_\infty(k|p)` | `P_t(\dd k\mid p)`, `P_\infty(k\mid p)` | momentum kernel of the zero fibre and its plateau density | kept (two momentum arguments, distinct from the escape `P_R` and from `\Sp`) |
| `b,\gamma,\eta,C` of the radial shift | `b,\gamma,\eta,C` | local to `fb-beam` (stated there) | `b` is not reserved (only `b_\ast`); `\eta` has the meaning of the report here, not the Abel width of the dictionary; `C` bare is not reserved |
| `B=w^2z^2/2`, `B_\ast=(49/8)w^2` | `B`, `B_\ast` | exponent of the Gaussian phase average | kept, local to `fb-enclosure` and `fb-bridge`; `B_t(q)` carries its two arguments |
| `D=150` (Taylor degree), `D` (pair-order cutoff) | `D` | kept, local; stated in the node | |
| `d_a`, `d_J` (differences / constants of the fibre bounds, `fb-fibres`, `fb-enclosure`) | `\mathfrak d_a`, `\mathfrak d_J` | as in the report | `d` is reserved (distance) |
| `R_j,S_j` (random translations, `fb-diamond`) | `\mathcal R_j,\mathcal S_j` | as in the report | `R` is reserved (radius/escape), `\mathsf S_e` is the field shift |
| `R` (real part of the vertical side and truncation level, `fb-beam`) | `\Lambda` | scalar | `R` is reserved |
| `h_m` (`fb-enclosure`) | `\chi_m` | as in the report | `h=J/\sigma` is reserved |
| `\theta` (angle in `fb-enclosure`) | `\vartheta` | as in the report | `\theta_e` denotes shifts of the field space |
| `v` (contour variable, `fb-temporal`) | `\vartheta` | as in the report | `v` is the disorder field |
| `I_n(\omega)` | `\mathcal I_n(\omega)` | the simplex integral of `e^{-BS}` | not in the report as a symbol; introduced to name the quantity |

Notes. `\mathcal W` (`fb-fibres`) is a different object from `\mathcal W_t` (`fb-plateau`); `\Delta_j` (`fb-diamond`) is not the site pinching `\Delta`; each is defined in its node.

Letters not listed are the report's and local to the node that uses them: `a,b,c,k,l,m,n,p,q,r,s,u,x,y`, `\epsilon`, `\delta`, `\lambda`, `\nu`, `\varphi`, `L` (side of a torus), `G=256` (grid).

## Displays

| report display or section | node id | node display number |
|---|---|---|
| §1 Theorem, (1) | fb-fibres | (1) |
| §1 step 2, (2) | fb-fibres | (2) |
| §1 step 4, (3) | fb-coherent | (1) |
| §1 steps 1 to 5 (all but the order-preservation paragraph and the cubic coefficient) | fb-fibres | proof steps 1 to 6 |
| §1 step 5, second paragraph (failure of order preservation) | fb-fibres | part (e)(ii), proof step 7 |
| §1 step 6 (coherent operation) | fb-coherent | part (a), proof step 1 |
| §1 step 7, first part (norm comparisons) | fb-fibres | part (f), proof step 8 |
| §1 step 7, last part (random translations, `R_j,S_j`) | fb-diamond | statement and proof |
| §2 steps 1, 2 (symmetries, clean and `J=0` fibres) | fb-coherent | parts (c), (d) |
| §2 step 3, (4), (5) | fb-coherent | (2), (3) |
| §2 step 4 (errors, windows, plateau) | fb-coherent | part (f), proof steps 6, 7 |
| §2 step 5 (not a semigroup) | fb-coherent | part (g) |
| §3 steps 1 to 5, (6), (7), (8) | fb-enclosure | (1), (2), (3), (4) |
| §4 steps 1 to 5; "Certified benchmark values" | fb-enclosure | parts (b), (c) |
| §5.1, (9) | fb-beam | (1) |
| §5.2, (10) | fb-temporal | (1) |
| §5.3 step 1 | fb-temporal | part (c) |
| §5.3 step 4 (root marginal) | fb-temporal | part (d) |
| §5.3 step 2, (11) | fb-strong | (1) |
| §5.3 step 3, (12) | fb-majorant | (1) |
| §6, (13) | fb-plateau | (1) |
| §6 step 3, (14), (15) | fb-plateau | (2), (3) |
| §6 plane statement (REVIEW53 replacement for the plane) | fb-plateau | (4), part (d), proof step 4 |
| §6 ranges (REVIEW53 statement 6) | fb-plateau | part (e), proof step 5 |
| §7 steps 1 to 3 (REVIEW53 Item 8 form) | fb-bridge | (1), (2), proof steps 1 to 6 |
| "Sampled illustration", Figure 1 | fb-numerics | table |
| "What failed", "What to do next" | fb-open | statement |
