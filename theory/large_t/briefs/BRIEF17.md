# BRIEF 17: the channel itself. Norm expansions and the structure of the limit channel

Read `COMMON3.md` first. Report: `theory/large_t/REPORT17.md`; scratch: `theory/large_t/scratch17/`.

## Why
The record's theorems are about one observable (the population outside a region, from one starting site). The
object of the project is the channel Φ_t, its window average Φ̄_T and the limit Φ_∞ = lim Φ̄_T (the averaged
pinching in the eigenbasis of H). The owner of the project works in quantum information; statements about the
channel as a channel (in diamond or completely bounded norm, about its Choi operator, its fixed points, its
entanglement-breaking or degradability properties, its composition law) are wanted. The drafts `x-ch-series`,
`x-ch-dilation`, `x-ch-laplace`, `x-ch-anylaw` hold formulas for the kernel of Φ_t; `x-pl-planb` and
`e-obstructions` record that Φ_t has no non-trivial fixed point on the lattice and is not a semigroup;
`k-entropy` bounds the entropy of Φ_t(|o⟩⟨o|).

## Setting
One particle on ℤ² (state space ℓ²(ℤ²)); Φ_t is covariant under lattice translations and under the point group.
Let Δ be the completely dephasing channel in the site basis.

## Targets
A. Strong disorder, leading order in norm. Compute ‖Φ_∞ − Δ‖_◇ and ‖Φ̄_T − Δ‖_◇ as h → 0 to leading order with
   the constant (the population laws suggest order h for the plateau, since one resonant bond has probability of
   order h and an effect of order one; and a log-time law in the window), with explicit error; identify the
   extremal inputs (do entangled inputs with a reference help?). Give the explicit leading correction: a channel
   𝒦_T with Φ̄_T = Δ + h·𝒦_T + (error in ◇ norm), 𝒦_T described in closed form (a mixture over resonant bonds of
   two-site pinchings?).
B. Structure theorems for Φ_∞ at every disorder: it is a mixture of pinchings; is it entanglement breaking? For
   which disorder? (At h → 0 it tends to Δ, which is; at σ = 0 it is the pinching in momentum space degeneracies.)
   Its Choi operator per site, its Kraus rank, the decay of its kernel K(x,y;x',y') in terms of the record's
   bounds (`h-spatial` in the certified range). A proof or disproof that Φ_∞ is entanglement breaking for
   σ/J above an explicit threshold, or that it never is, would be a clean result.
C. Composition: Φ_s ∘ Φ_t ≠ Φ_{s+t}. Quantify: ‖Φ_s∘Φ_t − Φ_{s+t}‖_◇ at strong disorder to leading order, and
   the exact memory structure (Φ_t = partial trace of a unitary group on a dilation; what is the minimal
   dilation, and what is the "environment" state?). Is there a time-nonlocal master equation with an explicit
   kernel at leading order in h?
D. Coherences: the action of Φ̄_T on |x⟩⟨y|, x ≠ y, at strong disorder (what survives of off-diagonal terms at
   infinite time, to leading order), with constants.

## Rules particular to this brief
The norms are on an infinite-dimensional space: say exactly which norm, on which domain, and why suprema are
attained or bounded (translation covariance). A statement for finite patches must be uniform in the patch.
