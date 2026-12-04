# BRIEF 23: the averaged channel as a communication channel: capacities, their time laws and their death

Read `COMMON3.md` first. Report: `theory/large_t/REPORT23.md`; scratch: `theory/large_t/scratch23/`.

## State (refereed: REVIEW17)
REPORT17 treats Φ_t and its window averages and plateau Φ_∞ as maps on trace-class operators, in diamond
norm: for 0 < h ≤ 2^{−64} the plateau is within D(h) = o(h) of an explicit mixture of site dephasing and four
bond pinchings, ‖Φ_∞ − Δ‖_◇ = 4√π h + o(h) (Δ the site dephasing); the same along every growing hopping
window; explicit expansions at fixed hopping time a = J|t| with coherences; for every σ > 0 the atomic
plateau is entanglement-breaking; for σ/J ≥ 11.85 it is a channel, antidegradable, not degradable, of
countably infinite Kraus rank. Read REPORT17 and REVIEW17 in full, and `nodes/x-ch-dilation.tex`,
`nodes/x-ch-series.tex` (exact series and Kraus form; both now refereed).

## The question
At t = 0 the channel is the identity; at the plateau it is entanglement-breaking. Quantify, with theorems
and explicit constants, how its ability to carry information dies. Inputs are restricted to a finite set S
of sites (a code space ℓ²(S), |S| = n fixed; the output is the whole lattice), so every capacity is finite.
Gaussian disorder only.

## Targets
A. The exact case J = 0 (a Schur multiplier with entries e^{−σ²t²} off the diagonal): quantum capacity,
   private capacity, classical and entanglement-assisted capacities in closed form in n and b = σ²t², with
   proofs (degradability, additivity). This is the reference; keep it to a page.
B. Fixed time, small hopping: first-order corrections in h (or in a = Jt at fixed b) to the coherent
   information and to the Holevo quantity for inputs on S, from the expansions of REPORT17 section 6. Is the
   channel degradable to this order? Give two-sided bounds on the quantum capacity Q(Φ_t|_S) with explicit
   errors (use continuity of capacities in diamond norm with the explicit constants of the literature: cite
   the exact statements used and the level at which each was read).
C. The death of quantum capacity. For each of: the instantaneous channel Φ_t, the window average over
   [0,T], the plateau: is Q zero or positive? For the plateau in the certified range it is zero
   (antidegradable). Is there a FINITE time (or window) after which Φ_t|_S (or its window average) is
   antidegradable or entanglement-breaking, at fixed h? Prove an explicit upper bound on Q(Φ_t|_S) that tends
   to zero and identify its rate in t (Gaussian in σt at J = 0; what does hopping do: does a returning
   amplitude keep Q positive at late times, at order h², and with what law in log t?). Lower bounds by
   explicit codes (two sites on one bond are the natural test).
D. What survives: the classical capacity and the entanglement-assisted capacity of the plateau restricted to
   S, to leading orders in h: C = log n − (loss) with the loss explicit (it is governed by the bond
   pinchings: a site is confused with its neighbours with probability of order h); the optimal ensemble.
E. The one-bit question behind the project's observable: the best probability with which an observer of the
   whole lattice at the plateau distinguishes "started at o" from "started at a neighbour of o", and from
   "started at distance d", in terms of the plateau populations (trace distance of the two averaged output
   states); its strong-disorder law with constants, and its relation to the escape probability P_R.
State clearly which statements hold on the infinite lattice and which on finite patches, and for which h.
