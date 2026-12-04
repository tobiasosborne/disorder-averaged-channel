# BRIEF 19: from the Abel rate to the plateau rate

Read `COMMON3.md` first. Report: `theory/large_t/REPORT19.md`; scratch: `theory/large_t/scratch19/`.

## State
`theory/large_t/REPORT12.md` (campaign 3; being refereed now, so treat its statements as claims and re-derive
what you use) proves: for every h > 0 and every Abel width η > 0 the rate
r_A(h,η) = lim −d^{-1} log Q_d^A(η) exists, is nondecreasing and concave in η, with a variational formula
sup_n −(2/n) log(D Z_n) through a submultiplicative slab norm; r_−(h) ≤ r_+(h) ≤ r_{A,0}(h) = inf_η r_A(h,η) for
σ/J ≥ 11.85; and a bracket of width O((log ℓ)²/√ℓ) for log ℓ ≥ 10000. It shows by an abstract counterexample
that the limit η → 0 cannot be exchanged with d → ∞ on soft grounds. Its section 8 names the missing estimate:

> (*) for fixed h and every ε > 0 there are η(h,ε) > 0 and d_0(h,ε) with Q_d(∞) ≤ e^{εd} Q_d^A(η(h,ε)) for d ≥ d_0.

(*) gives r_− ≥ r_{A,0} − ε, hence r_− = r_+ = r_{A,0}: existence of the plateau rate at fixed disorder, with the
variational formula. `t-rate`, `t-kernel` (accepted) show, in a window and for astronomically small h, that the
rate excess κ(τ) of a time window decreases as the window grows; (*) is the statement that it decreases to zero
at fixed h.

## Target
Prove (*) for all h below an explicit threshold (ideally throughout σ/J ≥ 11.85), with explicit η(h,ε), d_0.
The physical content: the part of the plateau mass at distance d that is carried by eigenfunction pairs or
resonance chains with some energy gap below η is at most a fraction 1 − e^{−εd} of the whole. Equivalently a
lower bound: configurations in which every relevant gap along the way is ≥ η still carry e^{−εd} of the plateau.
Routes: (i) a direct lower bound on Q_d^A(η) by a constructed family of resonant configurations (as in the
lower bounds of `b-soft`, `b-bracket`, REPORT10) whose gaps are all ≥ η, compared with an upper bound on Q_d(∞)
of the same exponential order: by REPORT12 (3) the two already agree to O((log ℓ)²/√ℓ) per step at tiny h, so
what is needed is the comparison at fixed h without the ℓ → ∞ asymptotics; (ii) a deletion or resampling
argument: resample one potential per column to open every small gap at bounded cost per column (a Wegner or
Minami type estimate gives the cost; the Gaussian density makes resampling explicit); (iii) a second
submultiplicative structure directly for the plateau (the eigenfunction correlator
E Σ_i |u_i(o)|² |u_i(x)|² summed over a column, for which the slab decomposition of REPORT12 (7) may have an
analogue via rank-one or interface perturbation theory); (iv) monotonicity or convexity in η of η ↦ Q_d^A(η)
at fixed d, combined with the fixed-d time laws.
If (*) fails, show what is true: is r_{A,0}(h) > r_+(h) possible on the lattice? Give the mechanism.
State also what (*) implies for the time law: the plateau is reached, at exponential precision e^{−εd}, by times
of order 1/(ησ) per step, to be reconciled with the bridge-range scale ℓ√d of `g-joint`.
