# BRIEF 38: the benchmark at finite times: a certified curve beyond Jt = 4.63

Read `COMMON4.md` first. Report: `theory/large_t/REPORT38.md`; scratch: `theory/large_t/scratch38/`.
You may use up to 5 cores and 10 GB.

## State (nodes `ft-*`, `z-finite-time`, `z-table`, `o-*`, `in-ko`; reports 14, 24, 30 and their referee reports;
## scripts and certificate lists in `theory/large_t/scratch30/`, `review30_scratch/`)
At σ/J = 2.309 the escape P_10(t) from the square of radius 10 on the infinite lattice is enclosed to within
0.01 for Jt ≤ 4.629085, to 0.0302 at Jt = 5 and 0.2445 at Jt = 6 (`ft-enclosure`), by a certificate in exact
arithmetic (`ft-certificate`: a variational upper function on a list of orbit keys in a Hermite/site-multiset
representation). Since P_10 ≥ 0 and P_10(t) ≤ 4(Jt)^{22}/(11!)^2 the first figure is mostly the light cone.
`ft-costs` records why the obvious algorithms are out of reach (Dyson order 132 at T = 6, a cubature with
249372^{1849} terms, a mode cutoff of 9·10^6). `ft-positivity`: P_10 is not a cosine transform of a positive
measure. `ft-open`: width 0.01 through Jt = 6 (O1), through 16 (O2), at all times (O3) are open.
The sampled reference (not a certificate) is in `bench/` and `theory/large_t/exp1/`, `exp2/`: at this disorder
the escape is of order 10^{−2} to 10^{−1} only for Jt in the tens.

## Target
A certified two-sided enclosure of P_10(t) of width ≤ 0.01 on a time interval as long as you can make it:
Jt ≤ 6 first (O1), then as far as the method goes; say how the cost grows and where it stops.

Lines to consider:
1. **Push the existing certificate.** Read `ft-certificate` and the scripts. What limits the list: memory,
   the growth of the orbit keys, or the quality of the upper function? The disorder average of the hopping
   expansion is exact term by term (Gaussian characteristic functions); the certificate bounds the tail. With 5
   cores and 10 GB, how far does a larger list go? Is there a better variational family (for instance
   exploiting that the potential enters through e^{−σ²(…)²/2} factors that damp long excursions: at σ/J = 2.309
   the dephasing rate σ is larger than the hopping, so the amplitude of a path that stays long on a site pair
   is small)?
2. **A rigorous upper bound from a positive (Lindblad-like or classical) majorant.** P_10(t) is the probability
   of being outside B_10. Find a classical Markov chain or a positive linear recursion on a finite state space
   whose solution provably dominates the averaged population outside growing boxes: for example from the
   exact first-order averaged equation for the density matrix with the Gaussian memory kernel (the
   stochastic-integral representation `in-ko`, the truncations of `o-truncation`, `o-walk`), bounding the
   memory terms in norm. A majorant that is finite-dimensional and solved in interval arithmetic gives an
   upper bound for all Jt ≤ T at polynomial cost in T; it need not be sharp, it needs to stay below 0.01
   longer than 4.63 and below 0.1 as long as possible.
3. **Lower bounds.** The enclosure so far uses P ≥ 0. Beyond the time where the upper bound exceeds 0.01 a
   positive lower bound is needed: a certified lower bound for P_10(t) from the same expansion (the two
   positive lower functions of `ft-enclosure` are the start).
4. **Exact Taylor coefficients.** `ft-costs` (e) notes that the Taylor coefficients of P_10 in t were not
   evaluated. The moments E⟨δ_0, H^k 1_{B^c} H^m δ_0⟩ are finite sums over pairs of walks with Gaussian moments
   of the local-time differences: exact rationals in σ²/J². How many can be computed (a transfer-matrix or
   dynamic programme over walk pairs with the multiset of visited-site multiplicities as state)? With the
   coefficients through order k and the Gevrey-type bound of `ft-costs` (3), or a better remainder (Padé with a
   certified error? the function is entire of order ≤ 2), what interval results?

## Rules specific to this brief
- A certificate is deterministic: exact rational or interval arithmetic, script and output saved, command
  lines in the report. Sampled or floating-point values may guide and are labelled.
- State each enclosure as: for all t with Jt in [a, b], L ≤ P_10(t) ≤ U, with L, U decimal numbers that are
  true bounds.
