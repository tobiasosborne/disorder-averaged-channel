# BRIEF 32: the chain profile at large distances: a deterministic test, and the first correction

Read `COMMON3.md` first. Report: `theory/large_t/REPORT32.md`; scratch: `theory/large_t/scratch32/`.

## State (refereed twice: REVIEW27, REVIEW27b)
On the Gaussian chain at every fixed h > 0 (REPORT27; rows ch-* of `dag.md`; node files `nodes/ch-*.tex` if
present, otherwise the report and the two reviews are the source):
- Q_d(∞) ∼ 𝔠_h β^{d−1} d^{−2} (ch-plateau);
- the Abel fraction at the width η = u h e^{−ξ s_h √d}/2 tends to F(ξ), and the ordinary fraction at
  JT = e^{ξ s_h √d} tends to F(ξ), F the distribution function of the range of a standard Brownian bridge,
  s_h = 2√v_h (ch-profile).
No rate of convergence is proved (ch-open). The second referee's floating-point quadrature of the exact Riccati
representation at h = 1000/2309 (REVIEW27b section (f); scripts in `review27b_scratch/`) gives, at d = 12, 24, 48,
Abel fractions .477, .371, .272 at ξ = .8 (limit .0217) and .820, .798, .770 at the median ξ (limit .5): "the
observed approach falls far short of a quantitative validation of the limit". It also found and corrected a
defect of the zero-width grid of the earlier evaluator.

So a theorem accepted by two referees is, at the distances computed so far, numerically far from its limit. That
is not a contradiction (the proof has polynomial factors in d against e^{c√d}), but it is the situation in which
a wrong theorem would look exactly the same. This brief asks for the test that can tell.

## Targets
A. **The size of the corrections, from the proof.** Go through REPORT27 sections 5 to 7 and say what the proof
   itself predicts for the finite-distance correction to the Abel fraction: is the leading correction a shift of
   the threshold of the form ξ → ξ − (a log d + b)/(s_h√d) (from the polynomial prefactors of the shallow and
   deep comparisons), or of order d^{−1/2} in the fraction, or something else? Derive the leading correction if
   it can be derived (heuristically is acceptable here if labelled; a proved bound is better), with its
   constants as far as they can be had. Then: at which d does the theory predict the fractions at ξ = .8 and
   at the median to be within .05 of the limit?
B. **A deterministic computation at large distance.** Design and run a deterministic evaluation of the Abel
   fraction (and of Q_d(∞) β^{−(d−1)} d² / 𝔠_h) at h = 1000/2309 and at one strong disorder (h = 1/16 or
   smaller, where the corrections should be smaller in units of ℓ) for distances up to at least d = 10^3 and, if
   the cost allows, 10^4: the transfer representation is a product of d identical positive operators, so the
   cost is linear in d; use logarithmic rescaling against underflow. Control the discretisation: two grids and
   two energy quadratures at every reported number, with the difference reported; the zero-width evaluation
   with the split grid of REVIEW27b or a better one (say why it is right). Tabulate the fraction at ξ = .4, .8,
   median, 1.6, 2.4 against d, next to F(ξ) and next to the prediction of A. If the direct quadrature cannot
   reach these distances, find the reduction that can (for instance the spectral data of the critical transfer
   and the killed walk with its boundary functionals, which is what the proof uses) and say what is computed.
   This is a deterministic floating-point computation: label it so; it certifies nothing; but it can falsify.
C. **Verdict.** Do the computed fractions approach F(ξ), at the rate predicted in A, or do they approach
   something else (for instance the same law on a different scale s′ ≠ s_h, or a different limit law)? If they
   contradict the theorem, find the step of REPORT27 that fails, and say so plainly: that would be the most
   valuable outcome of this brief. If they agree, give the fitted corrections.
D. **𝔠_h.** A value of 𝔠_h at h = 1000/2309 with a stated numerical uncertainty from two independent
   discretisations (not a certificate), compared with Q_d(∞) β^{−(d−1)} d² at the largest d.

## Rules specific to this brief
- At most 3 cores and 6 GB while other jobs run on the machine; `nice -n 10`. Save every script and the
  command lines; every table says which grid produced it.
- Nothing here is sampled; nothing here is a proof unless written as one in numbered steps.
