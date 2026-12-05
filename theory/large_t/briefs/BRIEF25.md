# BRIEF 25: the cubic lattice and general dimension: which theorems hold on ℤ^D, with which constants

Read `COMMON3.md` first. Report: `theory/large_t/REPORT25.md`; scratch: `theory/large_t/scratch25/`.

## State
Every result in `dag.md` is stated for the square lattice ℤ² (a few for the chain ℤ, group K, and for
finite graphs). The project's film shows the averaged dynamics in dimensions one, two and three, and the
record has no theorem for ℤ³. Nothing in the record says which proofs use the dimension and which do not.

## The question
For the hypercubic lattice ℤ^D with nearest-neighbour hopping, D ≥ 1 fixed (D = 3 first), Gaussian disorder,
state and prove the analogues of the following results, each with explicit constants in D, or prove that the
analogue fails and say what is there instead. A statement "the proof carries over" is not a proof: for every
step that is reused, name the node and the step, and say why it does not use the dimension (or the degree 4,
or the connective constant of ℤ², or planarity, or the count of sites in a box); every step that changes is
written out in full with its new constant.

## Targets (in order of priority)
A. **Convergence in time without averaging** (`p-gap-measure`, `p-pointwise`; REPORT15, REVIEW15): for every
   J, σ > 0 and every D, does P_R(t) (escape from the cube of radius R) converge as t → ∞, with limit
   1 − Σ_{x in the cube} Π_xo, with no assumption on the spectral type? This matters most for D ≥ 3, where
   absolutely continuous spectrum is expected at weak disorder: say exactly what the theorem asserts there
   (the limit is the atomic part; nothing is claimed about whether it is smaller than one) and what it does
   not. Give the most general graph for which the proof works (bounded degree? countable? any graph with a
   self-adjoint adjacency?).
B. **The channel in diamond norm** (`d-structure`, `d-four-site`, `d-plateau`; REPORT17, REVIEW17): on ℤ^D,
   and on any graph of maximal degree Δ_max, the plateau map against the site dephasing: is
   ‖Φ_∞ − Δ‖_◇ = √π h · Δ_max + o(h) (so 2D√π h on ℤ^D), with which explicit error D_D(h) and which range of
   h? The decomposition into bond pinchings over perfect matchings (2D matchings on ℤ^D). Which structural
   statements (entanglement-breaking at every σ; channel, antidegradable, not degradable, infinite Kraus
   rank in the certified range of target C) hold on ℤ^D.
C. **A certified range of exponential localisation on ℤ³** (`h-criterion`, `h-certificate`, `h-spatial`;
   REPORT4, REVIEW4): the criterion at fractional exponent s with the count of self-avoiding walks of ℤ³
   (state the bound on the connective constant that is used and prove it or cite it with the level of
   reading; a deterministic computation with a saved script is allowed) gives an explicit threshold
   σ/J ≥ X₃ above which sup_t P_R(t) ≤ U e^{−θ d/2} with explicit U, θ. Compute X₃ as small as the method
   gives with an honest proof (the two-dimensional value is 11.85); a formula valid for every D is welcome
   but D = 3 with a number is the requirement. Then the rate of convergence in time of target A in that
   range (`p-rate`).
D. **The laws at strong disorder** (`s-coefficient`, `l-*`, `w-window`, `b-bracket`, `a-*`): at fixed
   distance d from a half-space of ℤ^D, as h → 0, is Q_d(∞)/(h^d ℓ^{d−1}) → k_d V_d(∞) with the same constants
   as in two dimensions (the axial chain mechanism), and what replaces the factor for the cube (2D faces)?
   What is the first correction in which D appears? Does the enclosure of the spatial rate
   r_± = ℓ − log ℓ − log(4M) + o(1) hold with the same leading terms in every D? Prove what can be proved in
   full; where the two-dimensional proof is long (hundreds of steps), it is acceptable to prove the
   fixed-d statement only and to state the rest as PROVED MODULO with the exact list of steps not rechecked.
E. **What is different in three dimensions.** One result that is false or unknown on ℤ³ and true on ℤ²,
   stated as an obstruction with its proof or its reference (for example: what the record's statements at
   "every disorder" become when the spectrum is not known to be pure point).

Evidence from numerics, if any, comes from three-dimensional patches and is labelled as sampled; the film's
data are in `film/data/` (sampled, see `film/sim.py`), usable as a check of a formula, never as a certificate.
