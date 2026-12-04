# BRIEF 22: existence of the plateau spatial rate at fixed disorder: the compensated pole and zero estimate

Read `COMMON3.md` first. Report: `theory/large_t/REPORT22.md`; scratch: `theory/large_t/scratch22/`.

## State (all refereed: REVIEW12, REVIEW19)
For the Gaussian square lattice and the half-plane at distance d: the Abel rate r^A(h,η) exists for every
h, η > 0, is nondecreasing and concave in η, with zero-width limit r^A_0(h) (nodes `a-abel-rate`, `a-width`).
The plateau envelopes r_− ≤ r_+ ≤ r^A_0. REPORT19: the comparison
(*)  Q_d(∞) ≤ e^{εd} Q^A_d(η)  for d ≥ d_0
holds at strong disorder for ε > E(h) = O((log ℓ)²/ℓ), and in the certified range 0 < h ≤ 20/237 for a coarse
range of ε; in the certified range (*) for every ε > 0 is EQUIVALENT to r_− = r_+ = r^A_0 and to an
ordinary-window statement with horizon linear in d (display (12)); REPORT19 section 7 reduces (*) to a
lower-tail estimate (17) for a scalar sum of logarithms of distances from the marked eigenvalue to the
poles and numerator zeros of the real rational Green entry (positive quadrature identity (16)); section 6
shows that isolating the mark from the whole spectrum cannot work (superexponential loss). The referee
accepted (16) and the reduction; (17) is NOT PROVED. Read REPORT19 and REVIEW19 in full, REPORT12 sections 3
to 7, and REPORT16 sections 3, 4 (on the chain the analogous equality IS proved at every h, by a transfer
operator Γ with a simple top eigenvalue: say exactly which step of that proof has no analogue on the
lattice).

## Targets, in order of value
A. Prove r_− = r_+ (existence of the plateau spatial rate) for the half-plane at every fixed h in a stated
   range (the certified range 0 < h ≤ 20/237, or h below any explicit threshold), by (17) or by any other
   route. A route worth testing first: subadditivity of the PLATEAU itself in slab form. `a-slab` has
   Z_{i+j} ≤ D Z_i Z_j for the Abel slab norms; is there an almost-supermultiplicative lower bound for the
   plateau, Q_{i+j}(∞) ≥ c(i,j) Q_i(∞) Q_j(∞) with log c = o(i+j), obtained by planting a resonant site on the
   seam (a rank-one resampling of one potential value on the line at distance i, at entropy cost O(log d))?
   Together with the upper bound r_+ ≤ r^A_0 this would give existence of the limit r_− = r_+ even if not
   its equality with r^A_0. State the lemma exactly and prove or refute it.
B. Failing A: prove (*) for ε > E'(h) with E'(h) → 0 as h → 0 at an explicit rate better than (log ℓ)²/ℓ
   (REPORT19 section 11 item 2 proposes log ℓ/ℓ), and extend the strong-disorder threshold downward from
   exp(−e^{10000}) as far as the proof allows, with the threshold explicit.
C. Decide whether r_+ = r^A_0 can fail: either a proof of equality under A, or an honest candidate mechanism
   for strict inequality at fixed h (a marked-law large deviation that the Abel average does not see), with
   the exact variational expression for each side.
If a hoped-for inequality is false, exhibit the counterexample and say what structure is there instead.
