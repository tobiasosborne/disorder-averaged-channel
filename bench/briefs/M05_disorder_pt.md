# M05_disorder_pt — bare real-time perturbation theory in the disorder strength (Dyson series in V)

Expand e^{-itH} around the free lattice evolution (exactly known: <x|e^{-itT}|y> is a product of Bessel
functions, SPEC §1) in powers of V, and average term by term using the exact cumulants of the uniform
distribution (kappa_2 = W^2/12, kappa_4 = -W^4/120, …; odd ones vanish). The n-th order term of the
amplitude is bounded in norm by (W t/2)^n/n!, so truncation at any order has a RIGOROUS remainder.

Do:
1. Order W^2 for P_in(t) (three contributions: two "self-energy" insertions on one branch, one
   "vertex" term connecting the two branches), implemented exactly on the lattice in the time domain
   (nested time integrals of Bessel products; sum over the intermediate site). Then order W^4
   (including the non-Gaussian kappa_4 single-site term and crossing diagrams) if feasible within
   the compute rules; if not, give the cost.
2. Certified enclosure: P_esc in [PT_n - rem_n, PT_n + rem_n] with rem_n from the norm bound.
   Trust window t*(W, eps, n). Compare the worst-case bound with the true error (vs reference):
   how pessimistic is it? Does the true series behave like an expansion in W^2 t (secular growth,
   kinetic time scale 1/W^2) rather than W t?
3. Secular terms: the bare series is not uniform in time. Show explicitly at which t the 2nd-order
   result leaves [0,1] or deviates by 10% for each W. Compare with the simplest resummations
   (exponentiating the self-energy term = Fermi-golden-rule decay; cumulant resummation) — flag these
   as uncontrolled.
4. Can one prove a better remainder bound that reflects W^2 t scaling instead of W t (this is the
   content of the Erdős–Yau / Erdős–Salmhofer–Yau machinery: Duhamel expansion with stopping rules,
   unitarity for the remainder)? Explain what is known and whether explicit constants are available.

Headline deliverable: rigorous weak-disorder window, quality of low-order PT inside and outside it,
cost per order.
