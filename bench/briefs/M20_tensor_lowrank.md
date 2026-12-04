# M20_tensor_lowrank — tensor-network / low-rank compression of the disorder-enlarged state

Idea. The averaged channel is the reduced dynamics of a PURE state on an enlarged space:
|Psi(t)> = int dv sqrt(p(v)) |v> (x) |psi_v(t)>  with one "ancilla" (the disorder variable) per site
(Paredes, Verstraete & Cirac, PRL 95, 140501 (2005), "Exploiting quantum parallelism to simulate
quantum random many-body systems"; Mookerjee's augmented space). M09 expanded this state in a product
polynomial basis and truncated by total degree and distance (see its REPORT: certified to t ~ 1, the
number of significant configurations explodes: ~279 at t = 2, ~3000 at t = 4 at W = 4). The open
question for this worker: does a TENSOR-NETWORK / low-rank format compress it much better than a
sparse polynomial truncation, and can the truncation error be CERTIFIED?

Representation: the particle is single, so the state is a function Psi(x; v_1, …, v_N). Options:
(a) tensor train / MPS over the disorder variables in a snake or spiral order around the origin, with
    the particle position as an extra index (or as occupation qubits: one hard-core boson + a d-level
    ancilla per site, 2D system mapped to 1D);
(b) tree tensor network / hierarchical Tucker adapted to the 2D geometry;
(c) low-rank factorisation Psi = sum_k a_k(x, v_near) b_k(v_far) (reduced basis / POD in the disorder
    variables), or dynamical low-rank approximation;
(d) direct MPO representation of the averaged channel on a narrow strip, to expose scaling.

Tasks
1. Entanglement diagnostics first (cheap, decisive): from the M09-type exact expansion or from samples,
   compute the Schmidt spectrum of |Psi(t)> across cuts {origin + near disorder variables} | {far ones}
   and across spatial bipartitions, for W in {1, 4, 16} and t up to where you can. How do the entropy
   and the rank needed for 1e-3 grow with t (linear, log, saturating at strong W)? Localisation
   suggests saturation at strong disorder — test it. This tells us whether TN methods have a chance
   at long times and is the main physics output.
2. Implement one working time evolution in a TN / low-rank format (apply-and-truncate with a
   Chebyshev/Taylor/Krylov step is preferred over TDVP, because then every truncation discards a KNOWN
   norm and the accumulated error is rigorously bounded by the triangle inequality; local dimension
   truncation of the disorder variable must be bounded too — see M09 section 3 for how). Compute
   P_esc for R = 0 and 3 on the grid as far in t as the budget allows.
3. Certificate: report deterministic intervals [lo, hi] where you can justify them; state where they
   become vacuous. Compare the certified time window with M09's at equal cost.
4. Scaling: bond dimension / rank and CPU time vs t at fixed accuracy for weak, mid and strong W;
   extrapolate the cost of t = 8, 32 at W = 4 and W = 16.
5. Verdict: is the disorder-enlarged state compressible in the localised regime? What is the
   obstruction in the weak-disorder regime (ballistic/diffusive spreading over ~ t^2 or D t sites,
   each with its own ancilla)?

Read first: M09 (essential), M10 (effective-dimension / Sobol indices section), M04.
