# x-pl-planb

## Verdict

ACCEPT AFTER REPAIR (`theory/large_t/REVIEW_D2.md`, table row `x-pl-planb`, and section `x-pl-planb`): "Parts (a)-(d) for a finite detector and the connected Gaussian square lattice where specified, with the fixed-point and plateau arguments completed." The referee checked Register section 6a PL-2, PL-3, PL-5, PL-6 against Plan B D4, D7, D10, D6, its definition of F_B and `d4_check.py`. The status column is not changed by this record.

## Repairs

All applied in `nodes/x-pl-planb.tex`:

1. Specify J, sigma > 0 (at J = 0 all diagonal Hilbert-Schmidt kernels are common fixed points); finite detector B containing o for the infinite-lattice part of (a); the connected square lattice for (b). In the setting and in the statements of (a) and (b).
2. Part (a): the plan's sketch replaced by the referee's proof: the identity (2) (steps <1>1 to <1>4 of the first proof), the regulated formula (3) (Plancherel; F_B(s) = int e^{-st} E S_B(t) dt, the right-hand side includes the cavity average), and the zero-regulator claim in the exact form "for a finite detector the infinite-volume Abel and Cesaro plateaux coincide and are given by (2) with the cavity Green column defined by the spectral calculus on int |lambda - E|^{-2} <b, P_D(d lambda) b> < infinity, and with the integrand set to zero on the complement", with the tail bound 4(sigma^2 + ||b||^2)/M^2 + 4/(pi M). The argument supplies no finite-regulator rate and does not prove ordinary dephasing in infinite volume. In the statement of (a) and in two proofs.
3. Part (b): the proof that the common fixed space is zero, the map C = V* 1_{0}(L) V a positive contraction with 1-eigenspace the common fixed space, and the proof that C is nonzero (hence not a projection) on the square lattice, citing the accepted energy-tail statement s-energy (c), with I = [5 + 12h, 6 + 20h] and Chebyshev. The node's dependency list now includes s-energy, as the referee asks. The composition claim. In the proof of (b).
4. Part (c): ||psi|| = 1, mesh covering the interval including its endpoints, the commutator and derivative, the norms of Gamma, and the concavity of sqrt(s(1 - s)) for the mean. In the statement and proof of (c).
5. Part (d): the proof by resultants and Weyl's bound, the countable chart cover, Riemann-Lebesgue; "there is no uniformity in the volume" replaced by "this proof supplies no volume-uniform rate or total-variation convergence in increasing volume". In the statement and proof of (d).

## Gaps

- D4 includes only a qualitative argument on the divergent cavity set; the quantitative estimate is a task left open in the plan. The proof above gives no rate.
- No ordinary dephasing in infinite volume, no volume-uniform rate and no total-variation convergence in increasing volume.

## Checked

- The referee reran `d4_check.py` with its fixed seed (sampled): the two dimer comparisons gave 0.72577(151) versus 0.72718 at sigma = 2 and 0.75067(149) versus 0.74988 at sigma = 2.309 (exact reference 1 - sqrt(pi) h e^{h^2} erfc(h)/2); at sigma = 2.309 the trimer, five-site chain and square (R = 1, 0) conditioned means were 0.87463, 0.81807, 0.55103, 0.19371 versus direct means 0.87761, 0.81601, 0.55050, 0.19464; the largest difference from the direct mean was about 1.15 combined standard errors; per-sample standard deviations give a reduction of about 2.4 to 5.3. The cavity expectation is sampled and the energy integral uses a finite mesh without a certified quadrature error. The two- and three-site runs are formula and code checks.
- The by-hand norm computation of Gamma was confirmed in the proof of (c).

## Scope of this record

The referee read the node file and its source; the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
