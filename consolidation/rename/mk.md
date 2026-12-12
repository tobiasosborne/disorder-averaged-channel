# Rename table for prefix mk (REPORT58 sections 4A to 6B, referee REVIEW58)

Rows: `mk-marker` (A5, 4A), `mk-clean` (A6, 4B), `mk-small` (A7, 4C), `mk-test` (A8, 5A and 5B), `mk-escape` (A9, 6A),
`mk-third` (A10, 6B). All nodes are in **hopping units** as REPORT58 section 1: `K=H_\phi/J=-A_\phi+\lambda V` on
`\ell^2(\Z^2)`, `\phi=2\pi\alpha`, `\lambda=\sigma/J` (without argument, as the dictionary allows in the nodes `me`, `mk`, `mt`, `mw`),
`V=\operatorname{diag}(v)`, energies in units of `J`, `u=Jt`. The index of `K` is dropped after saying so in the statements
(`K_{\phi,0}=-A_\phi` is the clean operator, written `K_0` in the report and in the nodes). The report writes `P` without
subscript for a projection; `P_R` is always the escape probability. Letters not listed are the report's and local to the node
that uses them. The report's section 1 table has no departure that concerns these sections beyond the ones below.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\mathfrak c(P)` | `\mathfrak c(P)` | marker of a covariant projection, `2\pi\ii\,\mathcal T(P[\partial_1P,\partial_2P])` | as the dictionary |
| `\mathsf P_I`, `P_I` (spectral projection) | `\Sp_I` (macro) | spectral projection of `K` on `I`; `\Sp_\gamma=\Sp_{(-\infty,\gamma)}` | the dictionary's `\mathsf P_I`; in `mk-escape` the covariant projection `P` of the hypothesis is `\Sp_I`, and `P_j=\Sp_{I_j}` as in the report |
| `U_a(x)=(x-a)/\abs{x-a}_2`, `a\notin\Z^2` (4A) | `\varpi_a(x)` | unit complex number (the plane identified with `\C`); multiplication operator `\varpi_a` | `U_a` is the magnetic translation of the dictionary; referee's A5 writes `U_a`, the meaning is the report's phase function |
| `D_a=P-U_aPU_a^*` (4A) | `\mathsf D_a=P-\varpi_aP\varpi_a^*` | self-adjoint difference, Schatten class three | `D_R(I)` is a reserved object; a sans-serif letter is local |
| `u_j=U_a(x_j)` (4A step 3) | `\varpi_j=\varpi_a(x_j)` | the phase at the vertex `x_j` | follows `\varpi_a`; `u` is `Jt` in the dictionary |
| `Q=U_aPU_a^*` (4A step 2) | `\varpi_aP\varpi_a^*` written out | | `Q` is a diagonal projection on labels in `mk-test` |
| `S_j(b)` (4A step 1) | `S_j(b)` | `\sum_{n\ge0}(4n+1)(1+n)^j\ee^{-bn}` | kept, local |
| `U(k_1)` (smooth periodic unitary, 4B step 2) | `\Upsilon(k_1)` | periodic unitary of the frame mismatch | `U` is the evolution and the magnetic translation |
| `S` (forward cyclic shift, 4B) | `S` | kept, local to `mk-clean` | |
| `W` (frame, 4B step 2) | `W` | smooth orthonormal frame | kept; in `mk-test` `W` is a contraction from labels to sites, a different node |
| `p_q`, `c_1`, `c_2`, `b`, `b'`, `m` (4B) | same | characteristic polynomial, its coefficients, half-width of the spectrum, inverse of `p` modulo `q`, number of bands below | kept (local) |
| `U,V'` (two forward magnetic hops, 4C) | `\Lambda_1,\Lambda_2`; `U_j=\Lambda_j` | `\Lambda_1\Lambda_2` relation `\Lambda_1\Lambda_2=\ee^{-\ii\theta}\Lambda_2\Lambda_1` (report: `UV'=\ee^{-\ii\theta}V'U`) | `U` is the evolution and the magnetic translation |
| `D=B_1+\ii B_2` (4C) | `\mathsf D=B_1+\ii B_2` | | `D_R(I)` reserved |
| `C_j,B_j,L_j,\mathcal L,e,f,g,\theta` (4C) | same | kept (local to `mk-small`) | `\theta` is the small-field angle `2\pi\operatorname{dist}(\alpha,\Z)` |
| `A'=S_mW` (5A) | `\mathcal A=S_mW` | finite-range approximation of `W` | `A` is reserved |
| `H'=3\pi m\varepsilon+.01` (5A) | `\mathsf h=3\pi m\varepsilon+.01` | bound on the products of `D` with derivatives | `H` is reserved |
| `G'=2P-1` (5A) | `\mathsf G=2P-1` | reflection of `P` | `G` is the resolvent |
| `D=P-Q'`, `\varepsilon=\norm D_2` (5A) | `\mathsf D=P-Q'`, `\varepsilon=\norm{\mathsf D}_2` | | `D_R(I)` reserved; `\varepsilon` is local to `mk-test` (in `mk-third` `\epsilon` is the strip half-width of `me-certificate`) |
| `A_1,A_2` (derivatives of `P,Q'` in 5A step 3) | `\Xi_1,\Xi_2` | | `A` is reserved |
| `U(B)=\exp((\pi/2)(B-B^*))` (5A) | `\mathsf U(B)` | unitary rotation of the labels | `U` is the evolution |
| `Q'=U(A')QU(A')^*`, `B'=U(A')Q`, `\Omega`, `\nabla_j=\ii\partial_j`, `S_m`, `m`, `R` | same up to the above | | kept; in `mk-test` `R` and `m` are integers `m\ge R\ge R_0`, declared local in the statement (`R` is `d-1` in the dictionary) |
| `N,M',H'` (unions of tiles at index distance at most one, two, four), `C'` (a tile) (6A) | `\mathcal N,\mathcal M,\mathcal H`; `\mathsf Y` (a tile) | | `M` and `H` are reserved; `C` is the envelope constant |
| `A''=\chi_SP_j\chi_S` (6A step 3) | `\mathcal A_S=\chi_S\Sp_j\chi_S` | | `A` is reserved |
| `a_j(S),l_j(S),\beta,f,\chi_S,L',a(f)` (6A) | same | kept (local) | |
| `R_*` (6B) | `R_*` | onset radius `55000`, `3000000`, or `R_0(C,w)` | kept; not the base `b_*` |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT58 4A, display (4.1) | mk-marker | (1) |
| REPORT58 4B, display (4.2) | mk-clean | (1) |
| REPORT58 4C | mk-small | no numbered display |
| REPORT58 5A, display (5.1) | mk-test | (1) |
| REPORT58 5B | mk-test | part (b) of the statement; step 5 of the proof |
| REPORT58 6A, display (6.3) | mk-escape | (1) |
| REPORT58 6A, display (6.1) | mk-escape | (2) |
| REPORT58 6A, display (6.2) | mk-escape | (3) |
| REPORT58 6B, display (6.4) | mk-third | (1) |
| REPORT58 6B, display (6.5) | mk-third | (2) |
| REPORT58 summary item 1 | mk-third | statement |
| (2.1), (2.5) of REPORT58 | `me-gap`, `me-moments` | cited as `\nref{me-gap}` (A2 of REVIEW58) and `\nref{me-moments}` (A3), their displays being those of the owner of prefix `me` |
