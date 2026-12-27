# Campaign 6 — Can a local channel count Hall transitions?

Started 27 December 2026 on the record at 8bd291e. This is a working research plan and conjecture. No entry here changes the paper, its ledger, the dictionary or the status of any node. The original magnetic goal remains in [NORTH_STAR.md](../../../NORTH_STAR.md).

## The bet

Take the infinite square lattice, hopping units, nearest-neighbour Landau-gauge magnetic adjacency, independent standard real Gaussian site variables, no boundary and no force. Put
\[
 K=-A_\phi+\lambda V,\qquad \phi=2\pi/3,\quad \lambda=\sigma/J=1/5,\qquad u=Jt,\qquad
 \mathcal U_u(A)=\mathbb E[e^{-iuK}Ae^{iuK}]=\Phi_{u/J}(A).
\]
Let \(T_x|y\rangle=e^{i\phi x_1y_2}|x+y\rangle\), \(B_x=T_xBT_x^*\), \(P_o=|o\rangle\langle o|\), and \(\mathcal U_\infty=\Psi\) the averaged atomic pinching of mt-channel. Local means a deterministic matrix supported on a fixed finite set of sites, extended by zero. Use Hermitian matrices and real bilinear rank, or the complex bilinear extension. Define
\[
 K_{R,u}(B,A)=\sum_{\|x\|_\infty>R}\operatorname{Tr}(B_x\mathcal U_u(A)).
\]
At finite times this gives the escape for two site probes. At the plateau, add the continuous mass to the site-probe sum to obtain escape. This distinction is essential before full mass. Take infinite volume first. A time window, Abel mean, diagonal limit and an instantaneous limit are different claims.

1. **Spectral geometry.** The bulk is pure point almost surely. There are exactly four exceptional energies \(-E_2<-E_1<0<E_1<E_2\), exponential dynamical localisation locally off them, and four unit Hall jumps with signs \((+,-,-,+)\) up to orientation. An exceptional deterministic energy need carry no spectral mass. No mobility-gap assumption is made at the exceptional energies.
2. **Scaling of the whole local response.** For a common \(0<a=1/\nu<2\), all fixed local probes and every \(s>0\),
\[
 \lim_{R\to\infty}R^a K_{R,sR^2}(B,A)
   = \sum_{j=1}^4 w_j f_j(B)f_j(A)\, F(D_j s).
\]
The same law holds for \(K_{R,\infty}\) with \(F(\infty)=1\), and \(F(s)\to1\) as \(s\to\infty\). All \(D_j,w_j>0\), and the profile is common up to the time scales. No monotonicity of the instantaneous profile is assumed. The strongest version identifies the four independent positive linear functionals, normalised by \(f_j(P_o)=1\), with
\[
 f_j(A)=\lim_{\epsilon\downarrow0}
 \frac{\mathbb E\operatorname{Tr}(A\,\mathbf1_{[e_j-\epsilon,e_j+\epsilon]}(K))}
 {\mathbb E\langle o|\mathbf1_{[e_j-\epsilon,e_j+\epsilon]}(K)|o\rangle}.
\]
Existence at these specific energies is part of the bet. The rank is that of the limiting bilinear form over all local probes, i.e. the supremum of finite response ranks. The prediction is **four**, equal here to the total variation of the Hall staircase. No claim concerns the Kraus rank of the channel. The broader conjecture concerns isolated simple transitions with a common universality class, and must be tested separately.
3. **Transport.** The site escape at the plateau is asymptotic to \(A_*R^{-a}\) with \(A_*>0\). For \(q>0\) the Euclidean displacement moment is of order one for \(q<a\), logarithmic for \(q=a\), and of order \(u^{(q-a)/2}\) for \(q>a\). In particular conjecture a true asymptotic with positive coefficient for the second moment. Uniform integrability in the joint limit is a separate target. The physics estimate \(\nu\simeq2.6\) is a guide only.

## Plan of attack

Each letter has two independent proof attempts. The strongest goal of each pair is a complete proof or refutation at the fixed Gaussian benchmark. Supply hard intermediate estimates even if the primary target resists. Every candidate proof must identify its precise dependencies.

| Pair | Deliverable | Independent approaches |
|---|---|---|
| A | Full bulk mass and quantitative tail ceiling | rank-one spectral averaging and square-summability / periodic response and changing energy cover |
| B | Number and signs of Hall jumps | index flow and symmetry / quantitative separation of exceptional energies |
| C | A spatial exponent below two on the lower-bound side | finite-distance marker with spectral concentration / locality, Gaussian shifts and current |
| D | One local functional per critical energy | energy-conditioned eigenfunction marks / invariant projection and long-wavelength density modes |
| E | Resolve the critical energies by local probes | analytic spectral density and Krylov probes / uniqueness or obstructions for the local spectral fingerprints |
| F | Space–time relation and the moment hierarchy | gap measures and bounds on very fast mass / real-space propagation and scale-dependent windows |
| G | Precise rank law and ways it can fail | symmetry, positivity and channel tomography / search for exact counterexamples or alternative ranks |
| H | Critical dynamics at the benchmark | current contraction and resampling / energy-resolved transport and conductivity |
| I | Pass from topology and localisation to the joint scaling limit | comparison across scales for magnetic resolvents / positive measures on eigenstate and transport scales |

First compare the two attempts in each pair on unconditional content, rigour, and how much of the remaining obstruction they isolate. Choose winning authors to write common proofs with explicit hypotheses, quantifiers and constants. Challenge the assembled results adversarially and leave a precise status and dependency map. A same-model challenge is internal. It cannot confer a referee status under [the project rules](../../../CLAUDE.md). No unsupported upgrade. Keep the hard statements even if they fail, and record exactly how they fail. No broad numerical runs.

## Working files

The common proof contract is [briefs/COMMON.md](briefs/COMMON.md). Each pair has a brief there. Independent attempts are in proofs/, small exact checks in checks/, selected arguments in synthesis/ and reviews in reviews/. See the [campaign log and restart notes](LOG.md). Files are written as the work progresses so each step can be recovered independently of a provider session.
