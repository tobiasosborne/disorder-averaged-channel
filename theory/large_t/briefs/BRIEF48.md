# BRIEF 48: a tensor-train evolution of the dilated state in time, with an a posteriori error

Read `COMMON4.md` first, then `REPORT43.md` with `REVIEW43.md`, `EXP3.md`, `REPORT46.md` with `REVIEW46.md`,
`REPORT45.md` with `REVIEW45.md` (the frame of its item on site occupations), and `REPORT38.md` (unrefereed; its
referee report may appear as `REVIEW38.md` while you work: read it if it does) together with the nodes
`nodes/ft-certificate.tex`, `nodes/ft-enclosure.tex`, `nodes/ft-costs.tex`. Report: `theory/large_t/REPORT48.md`;
scratch: `theory/large_t/scratch48/`. Resources: up to 8 cores at `nice -n 10`, and stay under 8 GB of memory
(the machine has 30 GB and other jobs are running; check `free -g` before a large run).

## Why this brief
Everything the fourth campaign tried in the energy domain pays an amplification: a truncation error made in
one row of the two-energy network is multiplied by the norms of the rows that follow (REVIEW43 statement 3), and
recovering time from Abel widths amplifies geometrically (statement 7). In the time domain the dilation is
unitary, so a truncation error made at one time is carried forward with norm one and errors add. Two reports
proposed to exploit this and nobody has run it: REPORT43 ("measure the one-site discarded mass against an
interval bound on the propagated residual") and REPORT46 ("a finite patch calculation with adaptive Gaussian
site bases and explicit L² truncation residuals … the missing input is the measured and certified joint bond
tail of the reached state after each local unitary update"). The project's certified curve is itself a
time-domain residual calculation, on a sparse basis of Hermite orbits: width 0.01 through Jt = 4.629085
(`ft-enclosure`, accepted), through 4.700 with 13,681,815 orbits (REPORT38, unrefereed). The question of this
brief: does a tensor-train (matrix-product) representation of the same vector grow more slowly in time than
the orbit basis, and can it carry the enclosure further?

## The owner model's sketch (NOT in the record; check it, do not trust it)
(T1) The dilated state is Ψ_t(x, v) = ⟨x|e^{−itH(v)}|o⟩ in ℓ²(Λ) ⊗ L²(μ^{⊗Λ}), with generator
     𝓗 = −JA ⊗ 1 + σ Σ_x n_x ⊗ q_x (q_x multiplication by v_x), and P_R(t) = ‖(1_{B_R^c} ⊗ 1)Ψ_t‖². It is one
     particle coupled to one oscillator per site with zero oscillator frequency, started from the oscillator
     vacuum; in the Hermite basis q = a + a†. As a chain of sites each carrying (occupied or empty) ⊗ (oscillator
     levels), in the one-particle sector, it is a state of a lattice model to which matrix-product time
     evolution applies, and matrix-product methods with a local basis adapted in time exist for particles
     coupled to oscillators. The owner knows that literature; cite only what you have read and do not survey it.
(T2) Certificate without trusting any decomposition. For a stored trial trajectory Ψ̃ that is piecewise a
     polynomial in time, ‖Ψ̃_t − Ψ_t‖ ≤ ‖Ψ̃_0 − Ψ_0‖ + ∫_0^t ‖(i∂_s − 𝓗)Ψ̃_s‖ ds + Σ (norms of the jumps), and
     |‖QΨ̃_t‖² − P_R(t)| ≤ (1 + ‖Ψ̃_t‖)‖Ψ̃_t − Ψ_t‖ for a projection Q. For a Taylor step of order m from a stored
     vector φ the residual integral is δ^{m+1}‖𝓗^{m+1}φ‖/(m+1)!, and 𝓗 applied to a vector of finite Hermite
     degree is a vector of finite Hermite degree, so nothing is truncated silently: the local cutoff, the patch
     and the compression each appear as the norm of an explicit difference of stored vectors. A compression
     step replaces a vector by a tensor train and costs ‖φ − φ̃‖, which is a contraction of stored tensors and
     can be evaluated with rounding control (or exactly, if the cores are rounded to dyadic rationals); the
     singular value decomposition that produced φ̃ need not be trusted. In a tensor-train format 𝓗 is an
     operator of small bond dimension (for a snake ordering of a patch of width W, about W + 2).
(T3) What decides the cost is the Schmidt spectrum of Ψ_t across the cuts of the chosen ordering, including
     its tail at the level the error budget needs (if the budget for the sum of compression errors over K
     steps is ε, each step may discard a norm of about ε/K, not ε). EXP3 sampled the spectrum for resolvent
     amplitudes: entropy 3.5 bits at Jt = 4 and 6.1 at Jt = 64, flat in the cut length, but the ranks at 10^{-3}
     sat at the cap set by the number of samples. A deterministic evolution has no such cap.
(T4) Freedoms to use: the ordering of the sites (snake, spiral outward from the launch site, a space-filling
     curve); the symmetry of the square (the launch state is invariant under the dihedral group; REPORT38
     works with orbits); the local frame (displaced by the mean dwell and squeezed: REVIEW43 statement 4 and
     REVIEW45 give a local dimension linear in σt for the evolved state, against (σt)² for the fixed Hermite
     basis); the grid of the conserved coordinate instead of Hermite levels (REVIEW43: 45 levels per site
     through JT = 7), in which 𝓗 is diagonal in the oscillators; compressing less often with a larger step.

## Targets
1. **The certificate.** State and prove (T2) in the form the computation uses, with every term explicit: the
   patch (cite `ft-costs` or REVIEW46 statement on patch radii, whichever is the right one, and say which
   radius is needed for Jt ≤ 6, 7, 8 at total patch error 10^{-3}), the time step, the compression, the
   arithmetic. Say precisely what in this is already `ft-certificate` and what is new. If part of (T2) is
   wrong (domains: 𝓗 is unbounded; the trial vectors have finite Hermite degree), say so and repair it.
2. **The measurement** (floating point, labelled). Implement the evolution at σ/J = 2.309 from the launch
   site on a patch adequate for the times reached. Report, as functions of Jt (in steps of at most 0.5, as
   far as the resources allow; at least to Jt = 6): the largest bond dimension and the total number of stored
   parameters needed so that the SUM over steps of the compression errors (the quantity in the certificate)
   stays below 10^{-2}, and below 10^{-3}; for at least two orderings; for the fixed Hermite basis and for at
   least one adapted local basis. Put next to it the number of orbits that REPORT38's calculation needs at
   the same time (its tables) so that the two growth laws can be compared on one plot (save the data as CSV
   and a figure as PNG and PDF). Fit nothing that the data do not determine; say whether the growth of the
   bond dimension in time looks polynomial or exponential over the range, and what that range can and cannot
   show.
3. **The Schmidt spectrum without a sample cap.** For the central cut and the cut next to the launch site:
   the number of terms needed for discarded weight 10^{-3}, 10^{-6}, 10^{-9} against Jt and against the patch
   size; the entropy; comparison with EXP3's sampled values at Jt = 4 (they need not agree in definition:
   say exactly what each is).
4. **The curve.** P_10(t) from the evolution, with its floating-point a posteriori error (labelled: not a
   certificate), against (i) the enclosure of `ft-enclosure` and of REPORT38 where they exist, (ii) sampled
   diagonalisation on the same patch with its standard error. How far in Jt does the a posteriori error stay
   below 0.005 within the resources? If it passes 4.700, say exactly what would turn that run into a
   certificate (which quantities must be recomputed exactly or with directed rounding, and at what cost), and
   if that is affordable within the resources, do it for one horizon and keep the checker separate from the
   program that produced the trajectory.
5. **Verdict.** Is the time-domain tensor train a route to the benchmark curve beyond Jt = 4.7, and to which
   horizon at which cost (estimates labelled, with your odds)? If the bond grows too fast, say what structure
   the spectrum has instead (for instance: a few large terms and a flat tail of many small ones), because
   that is what the next representation would have to exploit.

## Rules specific to this brief
- Two-dimensional patches only; a chain or a 3 × 3 patch only as a check of code against direct
  diagonalisation, labelled as such.
- Every floating-point number is labelled; an agreement with sampling is not a certificate; a certificate is a
  bound whose every term was evaluated exactly or with directed rounding by a checker.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
