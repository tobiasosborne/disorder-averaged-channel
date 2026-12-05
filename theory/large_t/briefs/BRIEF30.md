# BRIEF 30: the north star at finite times: a certified enclosure of the escape curve beyond Jt = 4.44

Read `COMMON3.md` first, then `NORTH_STAR.md`. Report: `theory/large_t/REPORT30.md`; scratch: `theory/large_t/scratch30/`.

## State (refereed: REVIEW14)
At the benchmark σ/J = 2.309, R = 10, on the infinite square lattice, P_10(t) = E‖1_{outside B_10} e^{−itH} δ_o‖²:
- certified enclosure of width < .01 for 0 ≤ Jt ≤ 4.25 and < .02 for Jt ≤ 4.44; upper bounds .104198642 through
  Jt = 5, .972088 through Jt = 9; all-time ceiling .999944565749 (REPORT14, REVIEW14; nodes `z-finite-time`,
  `z-retention`, `z-table`);
- `z-finite-time` (d): NO enclosure valid for every deterministic diagonal field can have width .01 at Jt = 4.4
  or .02 at Jt = 5 (the clean lattice escapes, a linear field does not). So any further progress must use the
  Gaussian law of the field. The upper endpoints beyond Jt = 4 already use it (the Gaussian current moment of
  `k-moment`), but weakly.
- Sampled reference values of the curve (not certificates) are in `n-exp1`, `n-exp2`, `x-td-numerics` and
  `bench/`: read the node files for the numbers and their labels before choosing a method.
The north star asks for the whole curve to within .01, all t. This brief asks for the next piece: finite times.

## The question
Produce a deterministic (analytic or computer-assisted with interval or exact arithmetic, script saved), two-sided
enclosure of P_10(t) at the benchmark, valid on the infinite lattice, of width ≤ .01, on the longest time interval
0 ≤ Jt ≤ T_* you can reach, with T_* stated. T_* = 6 would be a result; T_* = 10 a strong one. Sampling is
allowed only to discover and to test, never inside the certificate.

## Targets and candidate methods (use any; say which work and which fail, with the reason)
A. **The averaged series with a certified remainder.** `x-ch-series`: the averaged population is a sum over
   pairs of paths with weight (Jt)^{k+k'}/(k! k'!)-type simplex integrals of exp[−σ² Σ_x (l_x − l'_x)²/2] in the
   dwell times. The Gaussian factor kills pairs of paths with different local dwell: the sum is dominated by
   near-diagonal pairs. Find a resummation (by sites visited, by the "bond walk" of REPORT24/`o-walk`, or by a
   transfer in time) that is computable to certified precision at Jt ≈ 6 to 10, with the tail bounded
   rigorously. The compensated-bridge-mode truncation `o-truncation` has an explicit error
   min{2, 4b(L+2L²)/(π²N)}: is it usable (how many modes at Jt = 6?) or can its N^{−1} be improved by
   Richardson/compensation of the next order, with proof?
B. **Finite propagation plus a certified Gaussian integral.** Lieb–Robinson-type truncation to a patch has an
   explicit error (`h-floor`, the Duhamel bounds in REVIEW14 section 5). On the patch the average is a Gaussian
   integral in N variables of an entire function of the potentials. Options: (i) a certified sparse-grid or
   quasi-Monte-Carlo rule is NOT a certificate unless its error bound is rigorous: is there one for this
   integrand (entire, with explicit bounds on mixed derivatives in the dwell-time representation; weighted
   Korobov or Hermite spaces with explicit worst-case error)? (ii) hierarchical dimension reduction: the
   dependence on far potentials is exponentially small in the distance at fixed time (prove with constants),
   so the effective dimension at Jt ≤ 6 may be a few dozen; an ANOVA truncation with rigorous remainder plus
   low-dimensional certified quadrature of the leading terms.
C. **Moment / positivity bounds.** Upper and lower bounds on P_10(t) from finitely many exactly computable
   averaged quantities (Taylor coefficients in t of the averaged density, which are polynomials in σ², computed
   exactly by walk enumeration; the Gaussian current moments of `k-moment`) by a certified extrapolation: the
   function t ↦ P_10(t) is entire of explicit exponential type, and E‖…‖² has positivity structure (a
   Laplace-type or Fourier-type representation in the gaps, `p-gap-measure`). Is there a Stieltjes/Hamburger
   moment bracket (Padé with certified two-sided bounds) for the averaged return or escape that is valid on
   the infinite lattice? The number of Taylor coefficients computable exactly on ℤ² by enumeration is perhaps
   30 to 40: say what interval in Jt that buys with a proof.
D. Report honestly the scaling of each method's cost with T_* and where it stops, so that the gap to Jt = 16
   and to the plateau is quantified. If the width .01 cannot be reached beyond 4.44 by any of these, say what
   width can be reached on [4.44, 6] and prove that.

Compute: this brief may use up to 6 cores and 10 GB for deterministic computations (nice -n 10); other jobs
share the machine. Every number in a statement must say which arithmetic produced it.
