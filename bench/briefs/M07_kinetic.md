# M07_kinetic — kinetic (weak-coupling / van Hove) limit: linear Boltzmann equation and diffusion

Rigorous background: for the lattice Anderson model with coupling lambda, the disorder-averaged Wigner
function converges on the kinetic scale t ~ lambda^-2, x ~ lambda^-2 to the solution of a linear
Boltzmann equation (Spohn 1977; Erdős–Yau 2000; lattice: Chen 2005), and on longer scales
t ~ lambda^{-2-kappa} to a heat equation (Erdős–Salmhofer–Yau 2007/08). These are asymptotic theorems
without explicit error constants.

Do:
1. Write down the linear Boltzmann equation for THIS model (dispersion e(k) = -2 cos kx - 2 cos ky,
   group velocity 2 (sin kx, sin ky), on-shell isotropic scattering with rate 2 pi (W^2/12) nu(e(k)),
   post-collision momentum distributed on the energy shell with weight 1/|grad e|). Initial condition for
   init A: Wigner function = delta at x = 0, uniform in k over the Brillouin zone (all energies!).
2. Solve it by a classical Monte-Carlo random flight (exact for the Boltzmann equation, cheap) and get
   P_esc^{Boltz}(t) = Prob(|x(t)|_inf > R) on the grid. Decide how to treat the lattice discreteness of
   the box for small R (R = 0 makes little sense kinetically — show this). Also the diffusion
   approximation (energy-resolved D(e), heat kernel, averaged over the initial energy distribution =
   DOS) and the ballistic limit.
3. Quantify the error vs the reference as a function of (W, R, t). Test the theorem's scaling:
   at fixed kinetic time T = W^2 t / 12 and fixed x W^2, does the error go to zero as W -> 0, and at
   what rate? (Use the reference/`anderson.py` at W in {0.5, 1, 2, 4} for a matched family of cells.)
   Where does localisation (W >= 4) make the kinetic prediction qualitatively wrong?
4. Quantum corrections to kinetic theory: is there a known first correction (e.g. O(lambda^2)
   corrections to the Boltzmann collision operator, memory/off-shell effects, weak localisation) that
   could be used as an error *estimate*? State what is available.
5. Error status: precisely which statements are theorems, in which scaling limit, and why they do not
   give a bound at fixed W, t. What would an explicit-constant version require?
