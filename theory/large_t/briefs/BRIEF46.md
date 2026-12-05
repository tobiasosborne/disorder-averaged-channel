# BRIEF 46: the minimal memory of the averaged pair walk

Read `COMMON4.md` first, then `BRIEF43.md`, `ADDENDUM43_44.md`, `BRIEF45.md` and `REPORT43.md` (its sections on
the dilation, the local basis and the Schur data across a cut; REPORT43 is with its referee, so cite it as
unrefereed and prove what you use). Report: `theory/large_t/REPORT46.md`; scratch: `theory/large_t/scratch46/`.

## The question (from the project's owner)
"Back to the pair walk. If we think of this as a straight up online learning problem. Each walk has to
remember its history? But I presume it doesn't have to remember exactly all its history, to go to future
times? What sort of data structure captures exactly what we need to remember and nothing more?"

After the Gaussian average the channel is a sum over pairs of walks (ket γ, bra γ') with weight
(iJ)^n (−iJ)^{n'} exp(−(σ²/2) Σ_x (τ_x(γ) − τ_x(γ'))²), τ_x the dwell times. The owner asks for the minimal
sufficient statistic of the past, as a theorem, and for the data structure it implies.

## The owner model's sketch (derived in conversation; NOT in the record; check it, do not trust it)
(S1) Cut the pair of histories at time s. Put D_x = τ_x(γ_{<s}) − τ_x(γ'_{<s}) (the dwell imbalance) and d_x
     the same for the future part. The weight is (past phases)·(future phases)·exp(−(σ²/2)‖D + d‖²). So the
     future sees the past only through (x_s, x'_s, D) and one scalar. Claim: this is minimal in the
     Myhill–Nerode sense (two pasts with different (x, x', D) are separated by some future), given enough
     remaining time; with a finite horizon only D on the reachable sites, modulo constants there (Σ d = 0).
     Picture: two heads on one tape; the ket head adds to the cell under it at unit rate, the bra head
     subtracts; the final weight is exp(−(σ²/2)‖tape‖²).
(S2) Bayesian reading: given the potential v the pair process is Markov; the average over v is a mixture;
     the memory is the (complex) posterior g(v) e^{−iσ v·D} = g(v + iσD) e^{−σ²‖D‖²/2}, a Gaussian displaced
     by an imaginary amount; D is the natural sufficient statistic of an exponential family. The non-Gaussian
     content is entirely in the superposition over histories.
(S3) Linear level (the amplitude as a function on the statistic). The past–future (Hankel) operator across a
     time cut has, per site, the kernel exp(−σ²(D + d)²/2) = ∫ g(v) e^{−iσvD} e^{−iσvd} dv restricted to
     |D| ≤ T_1, |d| ≤ T_2: a time–band-limited operator. Claim: its ε-rank is (2/π) σ min(T_1,T_2) √(2 log(1/ε))
     to leading order (prolate/Slepian count), i.e. about σ × (dwell available at the site) memory states
     per site, in agreement with the linear bound of REPORT43 for adapted bases. State the correct theorem
     with constants (Landau–Widom or a direct bound) and the correct joint statement over sites under
     Σ_x τ_x = s (the count log₂ C(σt + N, N) bits that the owner model quoted to the owner: derive it or
     correct it).
(S4) Closing registers. If neither head can return to x after time s, the factor exp(−σ² D_x²/2) may be
     applied and the cell dropped. Returns are never exactly impossible on a lattice: give the theorem with
     an explicit error, from a Lieb–Robinson bound at short remaining time and from localisation
     (eigenfunction-correlator bounds; say for which σ/J the record has them: `z-threshold`, `x-am-strong`,
     `zb-threshold` (new, 11.135)) at long remaining time. How many cells are live at the benchmark for the
     escape from B_10?
(S5) The cut in space instead of time. At fixed complex energy the whole disorder of a half enters the
     other half only through its boundary Green matrix (W×W complex symmetric) and the source vector
     (REPORT43 item 5; `q-abel`). In the Abel average the energies decouple (Plancherel). There the law of
     the statistic is a genuine probability measure pushed forward by random Möbius (Riccati) maps: no
     signs. Is the boundary matrix minimal (is every entry needed)? What is the minimal statistic for the
     AVERAGED pair (E + iη and its conjugate at the same E), for the escape observable alone?

## Targets
1. **The Nerode theorem in time.** State and prove (S1) precisely on a finite graph and on ℤ²: sufficiency,
   minimality, the finite-horizon quotient, the conservation law. Then the same for the Abel-averaged
   process (exponential clock of rate η): is the statistic smaller? Is there a version in which the Gaussian
   factor is applied incrementally (a normalised "belief" recursion), and what is its generator?
2. **The linear memory and its singular values.** The Hankel operator across a time cut on a finite patch:
   its singular-value decay, per site and jointly, with explicit two-sided bounds. Which basis of the cell
   variable diagonalises it (prolate functions; compare the four candidates of the addendum)? Is the true
   state (the amplitudes actually reached from one launch site) lower-dimensional than the uniform bound:
   prove a bound or exhibit that it is not (a 2D patch, deterministic computation, labelled).
3. **What may be forgotten, with an error bound.** (S4) as a theorem. Also: a resolution theorem (cells
   coarse-grained to a grid of spacing δ: error in the escape probability as a function of σδ, t, N); and a
   depth theorem (an imbalance beyond |D_x| > Λ: when may it be discarded before the final time? give the
   counterexample if never).
4. **The statistic in space.** (S5): minimality of the boundary matrix; the minimal statistic of the pair;
   whether the pair statistic at one energy is a positive kernel (so that its law is a probability measure
   and sampling it is unbiased), and what a certificate for a measure on that space would have to bound.
   Relate to the Riccati transfer of `q-abel`, `q-rate` and to the chain (`ch-*`, where the statistic is one
   angle and one radius).
5. **The data structure.** From 1 to 4, say which object should be stored and updated to compute the
   benchmark escape curve: its type (a sparse map site → real, with two positions; a measure on boundary
   matrices; a tensor train of one of them along a cut), its size at JT = 7, 70, 700 for the patch needed,
   and the update rule. Estimates are labelled as estimates. If two structures are dual (time cut and
   space cut), say which is smaller at the benchmark and why.

## Rules specific to this brief
- The literature has names for these notions (Myhill–Nerode classes, minimal weighted automata and Hankel
  rank, predictive state representations, process tensors and influence functionals, time–band limiting).
  Use them where they are exactly what is meant; the owner knows the tensor-network literature. Cite only
  what you have read.
- Theorems with explicit constants; numerics only on 2D patches, labelled; no two-site or three-site systems
  as evidence.
- Say plainly where the sketch above is wrong.
