# BRIEF 20: the chain at fixed disorder: the scale √d without logarithms, and the limit profile

Read `COMMON3.md` first. Report: `theory/large_t/REPORT20.md`; scratch: `theory/large_t/scratch20/`.

## State
`theory/large_t/REPORT16.md` (campaign 3; being refereed now: treat its statements as claims and re-derive what
you use) proves for the Gaussian chain on ℤ at every fixed h > 0: the half-line plateau rate
r = −log[2Mh λ_max(Γ)], Γ_ij = (h²)^{i+j} K_{i−j}(h²)/√((2i)!(2j)!); and for every fixed fraction f the
time T_f(d) at which the window average reaches the fraction f of the plateau obeys
c'_h √(d/log(d+1)) ≤ log(JT_f(d)) ≤ log h + 30 K_h √(d log(d+1)). Its section 7 reduces the profile to iterates of
a positive integral operator on one complex Riccati variable (displays (20) to (22)); its section 10 item 2
says where the two logarithms come from; section 11 items 1, 2 propose the next steps.

## Targets
A. Remove both logarithms: for every fixed h > 0 (or every h below an explicit threshold) and every fixed
   0 < f < 1, 0 < c_h(f) ≤ log(JT_f(d))/√d ≤ C_h(f) < ∞ for all d ≥ d_0(h,f), constants explicit.
B. The limit profile: prove that f_d(exp(ξ s_h √d)) converges as d → ∞ at fixed h, identify the limit (the
   Brownian-bridge range distribution F(√3 ξ/2) of `g-joint` with a disorder-dependent scale s_h? or another
   law: under the plateau-tilted measure the log-ratio walk has increments with a variance v_h computable from
   the top eigenfunction of the tilted transfer operator; say what s_h is), and prove it; or prove it modulo
   the single estimate (22), stated exactly, with a deterministic numerical evaluation of the operator in (20)
   (quadrature of a positive kernel, not sampling) as a check at σ/J = 2.309, 6, 12.
C. The variance constant: an explicit formula for s_h (derivatives of the top eigenvalue of the tilted
   operator; a generalised Lyapunov exponent), its small-h asymptotics (to be compared with 2ℓ/√3 of
   `b-conjectures` and ℓ of `g-joint`), and a deterministic numerical table.
If the bridge-range law is false at fixed h, say what the law is.
