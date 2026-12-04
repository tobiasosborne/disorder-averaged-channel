# BRIEF 12: existence of the spatial rate at fixed disorder

Read `COMMON3.md` in this directory first. Report: `theory/large_t/REPORT12.md`; scratch: `theory/large_t/scratch12/`.

## State of the record
`b-bracket` (accepted): for h ≤ exp(−e^10000), with r_− = liminf, r_+ = limsup of −d^{-1} log Q_d(∞),
  −log(4Mhℓ) − 20 log ℓ/(m+2) ≤ r_− ≤ r_+ ≤ −log(4Mhℓ) + 10 ℓ^{-1/4},  m = ⌊ℓ^{1/8}⌋.
`t-rate` (accepted) is the analogue in a time window. That r_− = r_+ is not proved. The record names sufficient
estimates and leaves them unverified: `b-criteria` (c): 𝓛_{i+j} ≤ 𝓛_i + 𝓛_j + C(h)√(i+j); `t-next` (a):
l_{i+j} ≤ l_i + l_j + C(h,η)√(i+j) for the Abel version; `w-gluing`; conjectures in `w-conjectures`, `b-conjectures`.
Read REPORT9, REPORT10, REPORT11 with REVIEW9, REVIEW10, REVIEW10b, REVIEW11 and those nodes.

## Target
Prove that the limit r(h) = lim_{d→∞} −d^{-1} log Q_d(∞) exists, for all sufficiently small h with an explicit
threshold; if possible for every h in a range reaching simulable disorder (the certified confinement range
σ/J ≥ 11.85 of `h-spatial`, or h ≤ e^{-6}), and identify r(h) as far as possible (expansion in h and ℓ, variational
formula, Lyapunov-type characterisation).

## Routes to weigh (choose; you are not bound to them)
1. Near-sub- or super-multiplicativity of a comparison quantity: fractional moments E|G_Λ(o,x;E)|^s over
   half-plane or strip geometries are sub-multiplicative by the resolvent identity and the a priori bound
   (`in-am`, `s-rate`); the plateau is an s → 1 or eigenfunction-correlator object (`s-remainder`, `k-plateau`).
   Is there a quantity Z_d with Z_{i+j} ≤ C Z_i Z_j (or ≥) and d^{-1} log Z_d ~ d^{-1} log Q_d(∞)?
2. A transfer-operator (strip or column) formulation in which Q_d(∞), or a two-sided comparison of it, is
   ⟨a, 𝒯^d b⟩ for a positive operator with a spectral gap or a Hilbert-metric contraction; r = −log of its
   spectral radius. The window kernel of `t-kernel` is a finite-rank model of this.
3. Decoupling with a marked row: the missing "marked-row limit law" of `g-open`.
4. Fekete with an error term from the surgery estimates already in REPORT9–11.
If existence in the plateau sense is out of reach, prove it for the best available proxy (Abel-averaged, or the
fractional moment, or the eigenfunction correlator Σ over the boundary) and prove exactly how the proxy brackets
Q_d(∞); or prove a sharpened bracket whose width is o(1/ℓ^k) for an explicit k larger than the present one.

## Not acceptable
A proof that silently uses h → 0 with d fixed where d → ∞ at fixed h is needed; subadditivity asserted without
the boundary terms; a rate "defined" by a limit not shown to exist.
