# M06_cpa_ladder — self-consistent diagrammatics: Born / SCBA / CPA self-energy + ladder (diffuson) + maximally-crossed (Cooperon)

The standard condensed-matter toolbox, done seriously on the lattice in the (E, omega, q) domain and
Fourier-transformed to the time domain.

Do:
1. One-particle level: Born, SCBA and full single-site CPA self-energy Sigma(E) for the uniform
   distribution on the square lattice (lattice Green's function via elliptic integrals or k-sums).
   Check against the sampled DOS / averaged return amplitude E<0|e^{-itH}|0>.
2. Two-particle level with the conserving (Ward-identity) vertex. In CPA the irreducible vertex is
   local, Lambda(z1,z2) = (Sigma(z1) - Sigma(z2)) / (G_loc(z1) - G_loc(z2)) (Velický 1969), so
   Phi(q; z1, z2) = chi0(q) / (1 - Lambda chi0(q)), chi0(q; z1,z2) = int_k G(k+q,z1) G(k,z2), and
   P(x,t) = int dE1 dE2/(2 pi)^2 e^{-i(E1-E2)t} int_q e^{iqx} Phi(q; E1+i0, E2-i0).
   This is a complete, probability-conserving approximation to the averaged channel acting on delta_0
   ("CPA channel"); note all FOUR analytic sectors (RA, AR, RR, AA) contribute at finite time /
   on the lattice scale — do not only keep the diffusion pole. Compute P_esc(t) on the grid.
   Mind the eta -> 0 / grid resolution vs maximum time trade-off, and keep the cost within the rules
   (FFT-based chi0; coarse-but-converged grids; report convergence).
3. Add the maximally crossed (Cooperon) contribution — weak localisation — to the density response
   and quantify its effect on P_esc(t) (it should enhance the return probability). Is the sum still
   probability conserving? (Known problem: need Hikami boxes.)
4. Error status: what is exact (which orders in W, which orders in t, N-orbital limit N -> inf)?
   Is any error bound available? Where does it fail quantitatively (W, t, R), and how: e.g. no
   localisation => P_esc(t) -> 1 as t -> inf for every W, wrong long-time limit for W >= 8.
5. Also extract the Boltzmann/CPA diffusion constant D(E), mean free path l(E), density of states
   nu(E) and tabulate them for W in the grid — other workers (kinetic, SCT, SUSY) need them. Write
   them to `transport_inputs.csv` in your directory as early as you can.
