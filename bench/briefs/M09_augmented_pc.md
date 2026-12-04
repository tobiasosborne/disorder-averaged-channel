# M09_augmented_pc — augmented-space / ancilla purification of the disorder + polynomial-chaos (stochastic Galerkin) truncation

Exact reformulation: attach to every site x an ancilla Hilbert space L^2(mu) (mu = on-site
distribution) prepared in the constant function |0_x>. The random number v_x becomes the multiplication
operator M_x on the ancilla, and

    E[ <a| f(H_v) |b> ] = <a, vac| f(H~) |b, vac>,   H~ = T (x) 1 + sum_x |x><x| (x) M_x,

(Mookerjee's augmented-space formalism, 1973; the same idea is "disorder average by quantum
parallelism", Paredes–Verstraete–Cirac 2005). In the orthonormal-polynomial basis of L^2(mu)
(Legendre for uniform), M_x is a tridiagonal Jacobi matrix: the particle creates/destroys one
"disorder excitation" on the site it sits on. For the averaged CHANNEL one needs
P_in(t) = sum_{x in box} sum_{ancilla states n} |<x, n| e^{-itH~} |0, vac>|^2 — unitary dynamics in
the augmented space followed by a partial trace over the ancillas. This is exactly generalised
polynomial chaos / stochastic Galerkin (Ghanem–Spanos; Xiu–Karniadakis) for the random Schrödinger
equation.

Do:
1. Implement the augmented-space dynamics with a truncation: total number of ancilla excitations
   <= p (and/or max per site, and/or spatial radius). Sparse dynamic basis (hash map of
   configurations); Chebyshev or Krylov time stepping in the truncated space. Compute P_esc(t).
2. Error control: derive a RIGOROUS truncation bound. (The off-diagonal part of M_x has norm
   <= W/4·c; a Dyson expansion in it shows the weight above p excitations is bounded by a
   Poisson-type tail in (W t) — work this out carefully, and/or use the a-posteriori Duhamel bound:
   the error is bounded by the time-integrated norm of the flux out of the truncated space, which is
   computable.) Compare the certified error with the true error.
3. How does the required basis size grow with t and W for fixed accuracy? (Expect combinatorial
   growth: the ancillas record which sites were visited — the "entanglement with the disorder
   environment" is what makes long times hard. Quantify: e.g. the entropy / effective number of
   ancilla configurations as a function of t.) Is there a compressible structure (tensor network over
   ancillas, low rank) — try a cheap experiment if possible.
4. Compare with non-intrusive polynomial chaos / sparse-grid collocation in the same polynomial space
   (optional), and with the recursion method in augmented space (augmented-space recursion) for the
   averaged return AMPLITUDE (one-particle quantity), noting why the probability is harder.
5. Bernoulli disorder variant: ancilla = one qubit per site, M_x = (W/(2 sqrt 3)) sigma^x-like
   two-level operator; exactness and cost.
