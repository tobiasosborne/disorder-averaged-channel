# M16_cavity_tmt — local / tree-like self-consistent theories that can see localisation: Bethe-lattice (cavity) exact solution as an approximation to Z^2, typical-medium theory, statistical DMFT

CPA (handled by another worker) averages arithmetically and can never localise. Theories built on the
full distribution of local Green's functions can.

Do:
1. Bethe-lattice approximation of the square lattice (coordination z = 4, branching K = 3,
   Abou-Chacra–Thouless–Anderson 1973). On a tree the cavity Green's functions obey the exact
   recursion G_i(z) = 1 / (z - v_i - sum_{j in children} G_j(z)), and
   G_00(z) = 1/(z - v_0 - sum_{j=1..4} G_j(z)).
   For the TIME domain one needs G_00 at ALL energies for the SAME disorder realisation, so run
   *functional* population dynamics: each population member is a whole function E -> G(E + i eta) on an
   energy grid. Then the return amplitude is A(t) = int dE/(2 pi) e^{-iEt} (-2 Im G_00(E+i0))·… (fix
   conventions), and the R = 0 escape probability is 1 - E|A(t)|^2. Control: eta -> 0 vs energy grid
   vs maximum time (the regulator multiplies A(t) by e^{-eta t}); population size; pool correlations.
   Cross-check against direct simulation on a finite random tree (depth d is exact up to t ~ d/const
   by locality) — keep it small.
   Compare the tree result with the Z^2 reference at R = 0 for all W: short times agree to which order
   in t (the tree has no loops: first discrepancy at order t^8 in P? work it out); long times: the
   z = 4 Bethe lattice has a mobility edge (W_c ≈ 30-ish for K = 3? compute/quote), so it is
   delocalised for all grid W whereas Z^2 is localised — show the consequence. Can "escape from a
   box" (R > 0) be defined sensibly on the tree (graph ball)?
2. Loop corrections: Bethe–Peierls/cluster-cavity ideas for the square lattice (e.g. plaquette
   clusters with cavity boundary conditions), or the Husimi-type cactus — does a first loop correction
   improve intermediate times? Cheap experiment if feasible.
3. Typical-medium theory (Dobrosavljević–Pastor–Nikolić 2003) and its cluster extension TMDCA
   (Ekuma, Terletska, Jarrell et al. 2014): what time-domain quantity can it deliver? It gives a
   typical (geometric-mean) local DOS as an order parameter, not a two-particle propagator. Implement
   single-site TMT, compare its "typical" return amplitude with the true averaged return probability,
   and assess honestly whether TMT is of any use for P_esc(t).
4. Statistical DMFT / self-consistent local-distribution theories on the actual square lattice
   (Dobrosavljević–Kotliar 1997): relation to (1).
5. Error status: exact on the tree (up to numerical population-dynamics error — give error
   indicators); as an approximation to Z^2 it is uncontrolled except for the short-time order to
   which the graphs agree (that part can be made a rigorous statement — do so).
