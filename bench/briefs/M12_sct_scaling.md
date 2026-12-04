# M12_sct_scaling — self-consistent theory of localisation (Vollhardt–Wölfle), one-parameter scaling, and transfer-matrix localisation lengths

The standard semi-quantitative theory of the diffusion-to-localisation crossover in the time domain.

Do:
1. Self-consistent theory (Vollhardt & Wölfle 1980, 1992 review): frequency-dependent diffusion
   coefficient D(omega; E) from the self-consistent equation
   D0/D(omega) = 1 + (1/(pi nu)) int_q 1/(-i omega + D(omega) q^2)  (lattice version with proper cutoff),
   energy-resolved, with D0(E), nu(E), l(E) from Born/SCBA (compute them yourself; if
   `ROOT/bench/methods/M06_cpa_ladder/transport_inputs.csv` exists you may compare). In 2D it gives
   localisation at all W with xi(E) ~ l exp(pi k l / 2)-type behaviour.
2. Time domain: P(r, t) = int dE (weight of delta_0 at energy E = nu(E)) int d omega/(2 pi) e^{-i omega t}
   int_q e^{iqr} / (-i omega + D(omega;E) q^2), then P_esc(t) for the grid, including t = inf
   (where the profile becomes ~ K_0(r/xi)-like per energy). This is how expansion experiments in
   disordered optical potentials were modelled (Skipetrov, Minguzzi, van Tiggelen, Shapiro 2008;
   Kuhn et al. 2007; reviews by Müller–Delande and Shapiro) — verify references.
3. Independent localisation lengths: quasi-1D transfer-matrix method (MacKinnon–Kramer 1981/83) on
   strips of width M <= 32 at E = 0 (and a couple of other energies) for W in the grid, finite-size
   scaling to xi_2D(W) where it is reachable (W >= 4 or so). Keep it cheap (strip lengths 1e4–1e5).
   Compare xi_SCT with xi_TM. Use xi_TM to make a "calibrated" prediction of P_esc(inf).
4. One-parameter scaling picture (Abrahams–Anderson–Licciardello–Ramakrishnan 1979): scale-dependent
   D(L) with L -> sqrt(D t): the weak-localisation log correction in the time domain
   D(t) ≈ D0 [1 - (1/(pi k l)) ln(t/tau)]; when does it become O(1)?
5. Compare all of this with the reference on the grid: where is SCT quantitatively good (it is
   uncontrolled!), and what is its failure pattern (strong disorder / lattice-scale boxes / short t)?
6. Error status: none of this has an error bound. State what is known rigorously about 2D
   (nothing about localisation at weak disorder!) and what an error *estimate* could be built from.
