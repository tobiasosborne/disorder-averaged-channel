# Rename table for prefix mp (REPORT57 sections 5F and 5H, referee REVIEW57)

Both nodes concern `H_\phi=-JA_\phi+\sigma\operatorname{diag}(v)` on the plane `\mathbb Z^2` (the Landau gauge of the dictionary section
"The lattice in a magnetic field"), `v_x` independent standard Gaussians, `h=J/\sigma`, `\ell=\log(1/h)`, `M=1/\sqrt{2\pi}`, `\rho` the standard
Gaussian density. `mp-hopping` is at a fixed hopping time `a=Jt`; `mp-axial` is at the plateau (and the late ordinary window), with the
interior matrices of its proof divided by `h`, that is energies in `\sigma`-units. The report writes `\Delta` for "value at flux `\phi` minus value at
zero flux"; the node declares it local (it is not the site pinching of the nodes of prefix `d`). Letters not listed are the report's and local to the node
that uses them.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `A_x(a,\phi)`, `A_{\rm out}(a,\phi)` (5F) | `\Xi_x(a,\phi)`, `\Xi_{\mathrm{out}}(a,\phi)` | the coefficient of `h^b` in `\Delta p_t(x)`, in `\Delta P_R(t)`: the sum (1) of `mp-hopping` | `A` is the adjacency |
| `A=B^2` (constants convention of 5A item 4, used in 5H) | `\mathsf A=B^2` | the constant in `\ell\ge\exp[(10\mathsf A)^{10}]` | `A` is the adjacency; sans-serif |
| `A(E)=\mathrm{PV}\int\rho(E+u)\,du/u` (5H) | `\varpi(E)` | principal-value integral of the Gaussian density | `A` is the adjacency |
| `p=uv` (5H) | `\mathsf q=uv` | product of the two scaled near detunings | `p_t` is reserved; the letter `p` is also `p_\pm(k)` in `mp-hopping` |
| `J_c` (5H) | `\mathsf J_{\mathrm c}` | symmetric box limit of `\int(f_c-f_1)\,du\,dv` | `J` is the hopping; sans-serif (`\mathcal J_0` is the Bessel function of `mf-launch`) |
| `\kappa=h^{.001}` (5H) | `\varkappa=h^{.001}` | cutoff of the near sites | `\kappa` is reserved as `\kappa(\tau)`; `\varkappa` is the local symbol of other nodes |
| `R=1/\kappa` and the box radius `R` in `J_c` (5H) | `\mathsf R=1/\varkappa`, box `[-\mathsf R,\mathsf R]^2` | near-site cutoff and box radius | `R` is reserved (`d=R+1`); sans-serif |
| `T_0=100(N+2)^2` (5H) | `\mathsf T_0` | the cutoff `\lvert t\rvert\le\mathsf T_0` for one near site | `T` is reserved; sans-serif |
| `U=t-k` (5H, steps 4 and 5) | `\upsilon=t-k` | Schur pivot of the near site `y` | `U_d`, `U_h` are reserved (`U_h` also occurs in `mp-axial` as the window constant) |
| `F`, `F^0`, `F_{\rm bond}` (5H) | `\mathsf F`, `\mathsf F^0`, `\mathsf F_{\mathrm{bond}}` | the scaled population integrand and its variants | `F` is reserved; sans-serif |
| `W=(w_o,w_x)`, `G=I+W^*W` (5H) | `\mathsf W=(w_o,w_x)`, `G=I+\mathsf W^*\mathsf W` | the matrix of the two response columns | `W_1` is the window constant of `p-window` in the same node |
| `Q(r)`, `Q_{\rm bare}` (5H) | `\mathsf Q(r)`, `\mathsf Q_{\mathrm{bare}}` | the quadratic form `1+r^2+\lVert w_o+erw_x\rVert^2` | `Q_d` is reserved |
| `p_\pm(k)` (5F, display (5.11)) | `p_\pm(k)` | `\frac14\pm\arcsin(1/(k-1))/(2\pi)`, the orthant probabilities | kept; declared local in the statement (it is not `p_t`) |
| `\Delta` (5A, 5F, 5H) | `\Delta` | value at flux `\phi` minus value at zero flux | kept; declared local in the statement of each node |
| `P`, `P'` (walks, 5F) | `P`, `P'` | the ket walk and the bra walk | kept (local); `a(P)` is the dictionary's product of phases along a path |
| `i^{m_1}(-i)^{m_2}` (5F, (5.10)) | `\ii^{m_1}(-\ii)^{m_2}` | the factor of the interaction expansion | `\ii` is the imaginary unit (macro) |
| `\mathrm{Pr}` (5F) | `\Prob` | the sign probability | macro |
| `a=Jt` (5F) | `a` | hopping time | kept (local) |
| `b(x)`, `b({\rm out})`, `k=b+1`, `c`, `m`, `m_1`, `m_2`, `p_i`, `q_i`, `z_i`, `l_i`, `G_k` (5F) | same | exponent, number of sites of the union, number of common sites, total and separate lengths, visit counts, differences of dwell sums, dwell sums, the Gaussian normalisation `(2\pi)^{(k-1)/2}/\sqrt k` | kept (local) |
| `\mathcal T_x` (5A item 2, used in (5.11)) | `\mathcal T_x` | the collection of ordered lists of the report's 5A item 2, restated in `mp-hopping` | kept; `\mathcal T` is the spanning-tree polynomial, local here (the dictionary lists it among known local uses) |
| `b_d` (5A item 3, used in (5.11)) | `b_d` | `b_1=4`, `b_d=8` for `d>1` | kept (local; `\base=b_\ast` is the base) |
| `B`, `L`, `N`, `j`, `a_0` (5A item 4, used in 5H) | same | the constants of 5A item 4 at `j=2`, `a_0=0`, restated in `mp-axial` | kept (local); `L` is an integer here and `N=(2L+1)^2` |
| `c=\cos\phi`, `\delta_c=1-c`, `B_0`, `L_c`, `f_c`, `f_1` (5H) | same | the notation of 5H; `f_1` is `f_c` at `c=1` | kept (local); `f_1` is the report's symbol, read as `f_c` at `c=1` (a reading of the transcriber, marked in the node) |
| `D`, `D_*`, `\beta_i`, `w_i`, `a_i'`, `g`, `e`, `b`, `\omega_i`, `\eta`, `t_i`, `k`, `d_i`, `L` (far inverse), `l`, `\zeta`, `m_t`, `l_0` (5H) | same | local objects of the proof of 5H | kept (local); the letter `L` is used both for the integer of the convention and, in steps 4 and 5, for the far inverse; the node writes the latter `L_{\mathrm{far}}` |
| `A_{\rm sea}` (5H, step 2) | `A_{\mathrm{sea}}` | the hopping matrix of the sea sites | kept (it is a restriction of the adjacency) |
| `U_h`, `\nu`, `\theta`, `D_h`, `\mathfrak b(s)`, `W_m`, `c_s` (window constants of 4B, used in 5H step 7) | same | constants of `p-window` (1), (2) at `m=1`, restated in `mp-axial` | kept as in `p-window` |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (5.10) (5F) | mp-hopping | (1) |
| (5.11) (5F) | mp-hopping | (2) |
| bound for larger supports (5F step ⟨2⟩1) | mp-hopping | (3) |
| definition of `f_c`, `B_0`, `L_c` (5H opening) | mp-axial | (1) |
| (5.15) (5H) | mp-axial | (3) |
| window constants (4B step ⟨1⟩2, with `p-window` (1), (2)) | mp-axial | (2) |
| (5.16) | mp-axial | (4) |
| (5.17) | mp-axial | (5) |
| (5.18) | mp-axial | (6) |
| (5.19) | mp-axial | (7) |
