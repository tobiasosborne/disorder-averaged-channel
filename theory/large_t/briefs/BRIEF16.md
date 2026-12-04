# BRIEF 16: the chain. The time law at fixed disorder in one dimension

Read `COMMON3.md` first. Report: `theory/large_t/REPORT16.md`; scratch: `theory/large_t/scratch16/`.

## Why
The question the project most wants answered is the time law at fixed disorder: at fixed σ/J, as the distance d
grows, on what scale of log T is the plateau reached (√d, d^{1/3}, d)? On the square lattice it is proved only
for h ≤ exp(−e^10000) and d ≤ ℓ^{1/1000} (`w-window`, `g-joint`: scale ℓ√d with the Brownian-bridge range), and
there the mechanism is effectively one-dimensional (a chain of resonances along the straight path). On the chain
ℤ the full machinery of transfer matrices, Furstenberg theory, large deviations of products of random matrices and
exact Green-function recursions is available. So: settle the question on ℤ, at fixed disorder.

## Setting
H = −J A_ℤ + σ diag(v) on ℓ²(ℤ), v i.i.d. standard Gaussian; particle starts at 0. Q_d(t) = averaged probability
of being at sites ≥ d (half-line), P_R(t) = outside [−R, R]; window averages and plateaux as in the dictionary.
The project's rule against tiny systems does not forbid the chain: the chain is an infinite system; but a
statement about ℤ is a statement about ℤ and must not be presented as evidence about ℤ².

## Targets
A. Plateau: prove that r(h) = lim −d^{-1} log Q_d(∞) exists for every h > 0 (or every h below an explicit
   threshold) and characterise it (it is expected to be a large-deviation or s = 1 fractional-moment quantity,
   not the Lyapunov exponent itself: say which, and prove it). Small-h expansion with explicit error; compare
   with the base 4Mhℓ of the lattice (`b-bracket`) and the chain analogue (2Mhℓ?).
B. Time law at fixed h: for the fraction f_d(T) = Q̄_d(T)/Q_d(∞), find the scaling of log T and the limit
   profile as d → ∞ at FIXED h. Prove it. If the full law is out of reach, prove the scale (two-sided: at
   log(JT) ≤ c_1 s(d) the fraction is ≤ ε, at log(JT) ≥ c_2 s(d) it is ≥ 1 − ε), with explicit dependence on h.
   Say whether the Brownian-bridge range survives, and if not what replaces it (the event that carries the
   plateau is a large deviation; under the tilted law the relevant walk may have a drift).
C. The same for the strong-disorder window as a check of the chain against the lattice results, with the chain's
   constants.
D. Transfer of the mechanism to ℤ²: state exactly which steps of the chain proof have no analogue on the
   lattice, and what estimate on ℤ² would be needed.

## Checks
Sampled tests on long chains (10^3 to 10^5 sites are cheap) at σ/J = 2.309, 6, 12, labelled as sampled, to test
the proved or conjectured scale before proving it. Up to 4 cores.
