# BRIEF 52: the diagonal transfer operator: the half-plane Möbius map, the corners of the diamond, and the boundary matrix as a compressed operator

Read `COMMON4.md` first, then `REPORT51.md` (the nested operator balls and the exact sampler; its referee
report `REVIEW51.md` is being written: read it if it exists when you start, and until then prove what you use
from REPORT51 or mark it as resting on an unrefereed report), `REPORT46.md` with `REVIEW46.md` (statement 6;
`nodes/mm-spatial.tex`), `ADDENDUM48_49.md` (the diamond shells), `REPORT48.md` with `REVIEW48.md` (the diamond
cut), and the literature notes `LIT_cftp.md` and `LIT_moebius.md` (the second may appear while you work; cite
only what you have read). Report: `theory/large_t/REPORT52.md`; scratch: `theory/large_t/scratch52/`. Resources: up
to 3 cores at `nice -n 10`, under 3 GB of memory (the machine is busy; check `free -g`).

## From the project's owner (verbatim)
"about the diamond shells. You know about susanne richter and reinhard werner's early work on peps (before they
were called that). The key unlock about diamonds: look at each edge at large r: if we contract along a diagonal
we have a full regular transfer operator. this I presume, is what other authors looked at for anderson? I assume
the moebius interp still holds for the diagonal transfer operator acting from down-left to up-right?"

Earlier, on the same subject: "build a PEPS with bond dimension varying as a function of distance from the
initial particle location ... Contraction scheme is radial (diamond) outward from initial particle location, so
boundary MPO gets bigger and bigger, but bond dim drops", and, of the Möbius structure of REPORT51: "This seems
really deep to me."

## The owner model's sketch (NOT in the record; check it, do not trust it)
(D1) **The layers.** Layer the half-plane {x₁ + x₂ ≥ r₀} by the diagonals D_r = {x₁ + x₂ = r}, indexed by j ∈ ℤ
     along the diagonal. Every site of D_r has two neighbours in D_{r+1} and two in D_{r−1}; no bond lies inside a
     layer. The hopping between consecutive layers is the same operator at every step, T = −J(1 + S), S the shift
     along the diagonal. With z = E + ib, b > 0, the boundary Green operator of the exterior obeys
     G_r = (σV_r − z − J²(1 + S)G_{r+1}(1 + S)*)^{-1} on the FIXED space ℓ²(ℤ), with V_r a diagonal of fresh
     independent Gaussians, independent of G_{r+1}: conjugate by a fixed operator, add an independent diagonal,
     invert. The same holds outward for the interior with 1 + S and its adjoint exchanged.
(D2) **No transfer matrix, but a Möbius map.** The symbol of 1 + S is 1 + e^{iq}, which vanishes at q = π (the
     staggered mode along a diagonal does not hop across; clean dispersion −4J cos(Q/2) cos(q/2)). So T is not
     boundedly invertible and the symplectic transfer matrix of the row strips does not exist; the map on Green
     operators never needs T^{-1}. In the clean case the map is diagonal in q and the fixed point is a closed form
     (a scalar quadratic for each q).
(D3) **Stationarity.** On the half-plane this is an iterated random map on one space, stationary in r and
     covariant under the shift along the diagonal. At b > 0 it contracts (REPORT51 uses only ‖T‖ ≤ 2J), so the
     stationary law exists, is unique and is the law of the half-plane boundary operator.
(D4) **The diamond is four edges and four corners.** Each edge of the diamond S_r = {|x − o|₁ = r} is a stretch
     of a diagonal with the regular operator of (D1); a corner site has three outward neighbours and one inward,
     and the growth from 4r to 4(r+1) sites happens only at the corners. At height b the exterior of the diamond
     seen from the middle of an edge differs from a half-plane only far away, so the boundary matrix of the
     diamond restricted to the part of an edge at distance ≥ m from the corners should agree with the half-plane
     operator with the same fields up to an error exponentially small in m at a rate of order b/J
     (Combes–Thomas). The boundary of the diamond is then four stretches of one stationary process and four
     corner defects: the shape of a corner transfer matrix.
(D5) **The boundary operator is compressible.** G_r(j, j′) decays in |j − j′| at height b; more usefully, the
     off-diagonal blocks G_r[j ≤ k, j′ > k] may have small numerical rank, uniformly in the length (a
     hierarchically semi-separable matrix; this is the analogue of a fast multipole structure that the owner
     asked for earlier, and the precise sense in which "the boundary MPO gets bigger but the bond dimension
     drops"). If so, one Möbius step costs O(length · k³) instead of O(length³), and the nested-ball enclosure
     of REPORT51 tolerates the compression error with an explicit charge, since the map is a contraction.
(D6) **A cylinder at 45 degrees.** Periodic diagonals of length L give a fixed L × L random Möbius map with no
     corners: a controlled approximation to the half-plane, and a clean object on which to watch b → 0.

## Targets
1. **The half-plane map (theorem).** (D1) to (D3) with proofs and explicit constants: the recursion and its
   domain; the nested balls and the contraction per layer at height b; existence, uniqueness and shift
   covariance of the stationary law; the clean fixed point in closed form, checked against the known free
   Green function of the half-plane; what replaces the transfer matrix when T is not invertible (compare with
   what the literature note reports about transfer matrices for non-invertible connections).
2. **Corners (theorem).** The exact decomposition of the diamond shell map into the four edge operators and the
   four corner couplings; an explicit bound, at height b, for the difference between the diamond's boundary
   matrix on the stretch of an edge at distance ≥ m from the corners and the half-plane operator with the same
   fields (constants; say which fields are coupled).
3. **Compressibility.** The decay of G_r(j, j′) with explicit constants; then the ε-rank of the off-diagonal
   blocks: a theorem if you can prove one (how does the rank depend on ε, b/J and the length?), otherwise
   measured (floating point, labelled) for the stationary half-plane operator and for the diamond at the
   benchmark σ/J = 2.309 at heights b/J ∈ {0.5, 0.15, 0.05, 0.015} (clock rates λ = 2b), with the dependence on
   the position along the edge and on the distance from a corner. Is the rank bounded as the length grows? Does
   it fall with r for the diamond launched at o (the owner's expectation)? Report what is found either way.
4. **A fast certified sweep.** Implement the Möbius step in the compressed format with an a posteriori error
   charge that keeps REPORT51's enclosure valid (state the lemma: an error of norm w in the stored operator
   costs at most what, after how many further layers), and rerun REPORT51's per-field enclosure of the Abel
   escape from B_10 at the benchmark at λ/J = 0.1 and 0.03, and at 0.01 if it is within reach: stopping radii,
   time per field against REPORT51's dense implementation (18.5 s and 207 s per field), number of fields.
   Sampled means are labelled as sampled; a per-field enclosure is a statement about that field, and say
   whether your arithmetic deserves the word certified.
5. **The cylinder.** (D6): the error of the periodic-diagonal approximation at height b (explicit), and, sampled
   and labelled, with L ≥ 64, how the stationary operator behaves as b decreases at the benchmark (for instance
   the law of the diagonal of Im G and the decay length along the diagonal). This is evidence about a method,
   not about localisation.
6. **The same in time (optional).** Whether the time-domain network of the dilated state (REPORT48, and
   REPORT49 if it exists) has a formulation in which a diagonal layer is a regular transfer operator, and what
   the corner structure is there.
7. **Verdict.** What the diagonal form buys (as a theorem, as an algorithm), down to which clock rate the
   certified sweep is practical at the benchmark with it (estimate, with your odds), and what it does not
   change (the plateau obstruction of REPORT51).

## Rules specific to this brief
- Two-dimensional objects only; nothing smaller than a diagonal of 64 sites as evidence; small cases only as
  labelled checks of code.
- Sampled and floating-point numbers are labelled. Theorems with explicit constants.
- The owner knows finitely correlated states, the work of Richter and Werner, corner transfer matrices and
  quantum cellular automata; do not explain or survey them. If you use one of them, say exactly what.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
