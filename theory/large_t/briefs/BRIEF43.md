# BRIEF 43: the averaged dynamics as a tensor network

Read `COMMON4.md` first. Report: `theory/large_t/REPORT43.md`; scratch: `theory/large_t/scratch43/`.

## Why
At the benchmark σ/J = 2.309, R = 10 the record has no sampling-free computation of the escape probability
beyond Jt ≈ 4.6 (`ft-enclosure`, `ft-costs`, `ft-open`). The owner's diagnosis: this is a problem of data
structure. For Gaussian disorder a path enters the average only through its dwell-time profile (τ_x), resolved
to about 1/σ per site; an exact step-by-step method carries of order log₂ C(σt + N, N) bits (hundreds at
Jt = 64, thousands at Jt = 1000), where N is the number of sites the particle occupies (hundreds at this
disorder). The project's owner expects a tensor-network structure (PEPS, or a tree/MERA in scale). This brief
asks for that structure, exactly, and for what controls its size.

## Structural facts to prove or correct (the owner's reading; check each)
(F1) **The dilation is a local lattice model with a conserved field.** With one field mode per site in the
     Gaussian state and the coupling σ n_x v̂_x, the joint state is Ψ_t = Σ_x |x⟩ ⊗ χ_x(t),
     χ_x(t; v) = ⟨x|e^{−itH_v}|0⟩ √μ(v); in second quantisation the Hamiltonian is nearest-neighbour on ℤ², the
     initial state is a product, and every v̂_x commutes with it. The particle is entangled with the field by at
     most log₂ N bits; the escape is Σ_{x∉B} ‖χ_x(t)‖².
(F2) **At a fixed complex energy the average is a two-dimensional network with on-site disorder weights.**
     In a Gaussian-integral (boson plus Grassmann, or local-time: `in-bhk`, `LIT_susy.md`, `LIT_local_times.md`,
     the nodes `e-tree`, `f-measure`, `s-cofactor`) representation of E[G(x,0;z) \overline{G(x,0;z')}], the
     integrand is a product of site factors and nearest-neighbour bond factors; the disorder average is a
     site factor, exp(−σ²(τ_x − τ'_x)²/2) in local-time variables. The bond factor in angular variables has an
     index that counts net crossings of the bond.
(F3) **Across a cut the dependence is through boundary data.** For x on one side and 0 on the other,
     G(x,0;z) depends on the potentials of each side only through that side's boundary Green matrix on the cut
     and one boundary vector (Schur complement). On the chain this is one number, and the chain results
     (`ch-*`, `u-transfer`) are the transfer operator on its law. On a cut of width W the exact object is a law on
     W × W matrices (`q-rate`: group dimension W(2W+1)), which is why strips cost exponentially in W.
The hope: at a finite localisation length ξ the boundary law has finite correlation length ALONG the cut, so
it is compressible as a matrix-product state along the cut with bond dimension χ(ξ) independent of W, and the
half-plane is contracted row by row (boundary-MPS contraction of a 2D network), at polynomial cost.

## Targets
1. **The exact networks.** Write (a) the time-domain network of (F1) and (b) the fixed-energy network of (F2)
   with every tensor explicit for Gaussian disorder, on a finite patch and on ℤ², for the quantity
   A_R(η) = η∫_0^∞ e^{−ηt} P_R(t) dt (the Abel average at width η; the plateau is η → 0) and for P_R(t). Prove the
   identities, including convergence of the non-compact integrals at η > 0 and the cancellation of the
   normalising determinant. Say which symmetry survives (the hyperbolic symmetry at η → 0 and what the
   Gaussian site weight does to it; REPORT3/`LIT_susy.md` found that at strong disorder the target is a cone
   with a tip, not a sigma model: use what is there).
2. **A truncation theorem.** Bounds, with explicit constants, for the error in A_R(η) (and in P_R(t), t ≤ T)
   from (i) restricting to a patch of radius L, (ii) truncating each site variable to a basis of dimension
   d_loc (which basis? Laguerre/Hermite in the local time, a cut at τ_max, the crossing index |m| ≤ m_max),
   (iii) truncating the boundary state of the row-by-row contraction to bond dimension χ with discarded
   weight ε_k at row k (in a canonical form the 2-norm error of each truncation is exact; say how the errors
   add and what norm controls the observable). The theorem should say: if the discarded weights are ≤ ε_k then
   |A_R(η) − computed| ≤ explicit. This is what would make a contraction a certificate and not only a
   computation.
3. **What controls χ.** Identify the entanglement quantity (the Schmidt spectrum, across a cut of the boundary
   row, of the leading eigenvector of the row transfer operator; or the operator-Schmidt spectrum of
   v ↦ G(x,0;z;v) between half-planes in L²(μ)). Prove what can be proved: χ = 1 at h = 0; an explicit bound at
   strong disorder from the confinement results (`h-spatial`, `z-threshold`, `s-remainder`); on the chain the
   network is the transfer operator of `ch-local`/`u-transfer`. State the conjecture for general h precisely
   (area law along the cut with a constant depending on ξ and η).
4. **From η to t.** How P_R(t) for all t (the north star) or for t ≤ T follows from A_R(η) or from the
   two-energy network with certified error; what the cheapest certified statement about the benchmark is
   (for instance A_10(η) for η J^{-1} ∈ {1, 10^{-1}, 10^{-2}, 10^{-3}} to ±0.01, which no method in the record gives).
5. **Cost at the benchmark** (labelled as an estimate): d_loc, χ, L and the operation count for
   σ/J = 2.309, R = 10 at those four widths.
6. **Precedent.** Say precisely what exists, with the level at which you read it: exact disorder average by
   ancilla superposition with matrix-product states (Paredes, Verstraete, Cirac 2005; Andraschko, Enss, Sirker
   2014); disorder-averaged influence matrices (Sonner, Lerose, Abanin); density-matrix renormalisation on the
   supersymmetric spin chain of a network model (Marston, Tsai 1999); disorder-free localisation with conserved
   gauge fields (Smith, Knolle, Kovrizhin, Moessner 2017); tensor-network contraction of lattice field theories
   with non-compact site variables. These names are from the owner's memory and may be wrong in detail. A
   separate literature note `theory/large_t/LIT4_tensor.md` is being written; read it if it exists.

## Rules specific to this brief
- The identities are theorems: structured proofs. The cost and the bond dimension at the benchmark are
  estimates unless proved; label them.
- A small exact check of the network identity (a patch of a few sites, exact or high-precision quadrature
  against direct averaging) is a check of a formula and is allowed as that.
- Do not run large contractions: BRIEF44 measures the bond dimension numerically.
