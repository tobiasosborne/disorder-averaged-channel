# BRIEF 49: the two-dimensional network contracted, and the tree with truncation chosen by its environment

Read `COMMON4.md` first, then `REPORT43.md` with `REVIEW43.md`, `EXP3.md`, `REPORT46.md` with `REVIEW46.md`,
`REPORT47.md` with `REVIEW47.md`, and `BRIEF48.md` (a tensor-train evolution in time on a snake ordering, being
run by another author now: do not repeat it). Report: `theory/large_t/REPORT49.md`; scratch:
`theory/large_t/scratch49/`. Resources: up to 4 cores at `nice -n 10`, under 3 GB of memory (other jobs share
the machine; check `free -g` before a large run).

## The question (from the project's owner)
"What happened to the PEPS/MERA approach?" The honest state of the record: the two-dimensional network exists
exactly (REVIEW43 statements 1 to 3), its row state has a small sampled entropy that does not grow with the
length of the cut (EXP3), and nobody has run a two-dimensional contraction of it beyond one two-half product
contraction on B_12; a tree of block laws was run (REPORT47) and lost to plain sampling in all 27 comparisons,
because each block was compressed to be exact on tests of its own law with no knowledge of what its parent
needs (REPORT47 section 11: "exact testing on a child's own law does not ensure accurate parent observables";
one rule integrated its own tests to roundoff and missed an escape value by 0.159). A multiscale network whose
truncations are chosen by the environment (which is what disentanglers and environment tensors do in a MERA)
was never built. This brief asks for both missing computations, measured against sampling on the same patch.

## The owner model's sketch (NOT in the record; check it, do not trust it)
(P1) Which network to contract. Three candidates: (i) the graded two-energy network of REVIEW43 statement 2;
     (ii) the same quantity in the representation of REPORT46 section on the cut (REVIEW46 statement 6): at
     one energy the law of the boundary Green matrix of a half is a probability measure, pushed forward row
     by row by a Schur (Riccati) map with fresh independent sites, so a row-by-row contraction is the
     evolution of a measure on boundary matrices and a "boundary matrix-product state" is a compressed
     representation of that measure (or of functions on it) along the row; (iii) the dilated state at a fixed
     time as a network on the lattice, one tensor per site with a physical index (occupied or empty) ⊗
     (conserved coordinate on the grid of REVIEW43 statement 4), in which the hopping gates act only on the
     occupation and the coupling σ n_x q_x is diagonal on a site. Choose by feasibility and say why.
(P2) What to measure in a row-by-row contraction: not the entropy but the accumulated error of the observable
     after actual row transfers at boundary dimension χ, against held-out samples (EXP3's "what to do next"),
     as a function of χ, of the height (or of the time), and of the width of the patch.
(M1) The tree with an environment. In REPORT47 (2) the error of a level is the error of integrating the
     pullback of the parent's tests. So choose each child's test space from the parent downward: start from
     the escape observable at the root, pull it back through the merge to the children with the sibling
     integrated out against its current rule (an environment), compress the child to be exact (or least-squares
     optimal) on those pulled-back tests, and sweep up and down until stable. This is the analogue of
     optimising an isometry of a tree network in its environment. REPORT47's author gave 50% that such a test
     space halves the error at height 0.3J. A disentangler would be a measure-preserving change of variables
     across the boundary of two sibling blocks applied before they are compressed (for the Gaussian field: an
     orthogonal rotation of the potentials near the common edge; BRIEF50 studies such rotations for the
     dilated state, do not go deep into them here).

## Targets
1. **A real two-dimensional contraction** (floating point, labelled). On open squares at σ/J = 2.309 with the
   launch site at the centre, for the Abel average of the escape from B_R at clock rates λ/J ∈ {1, 0.3, 0.1}
   (R and the patch chosen so that the patch is adequate; say how you know) or for P_R(t) at fixed times,
   whichever network you chose: contract row by row with a compressed boundary state and report the error
   against sampled diagonalisation on the same patch (with its standard error, at least 4000 fields) as a
   function of χ. Report the cost in the same unit as sampling (resolvent solves or their equivalent) so that
   the two can be compared at equal cost. If no scheme reaches the sampling error at any affordable χ, say
   which step loses the accuracy (the local basis, the row transfer, the dependence on far fields along the
   seam that EXP3 saw) and show the measurement that says so.
2. **The tree with environment-chosen truncation** (floating point, labelled). Repeat the comparison of
   REPORT47 section 9 (same patch 16², same R, same heights, same charge per query, the same independent
   reference) with the test spaces chosen as in (M1), and on a 32² patch if the resources allow. Report the
   27 comparisons again. Does it beat plain sampling at equal cost anywhere? By what factor did the error
   change against REPORT47's rules?
3. **What is proved.** Any identity or bound you use beyond REVIEW43, REVIEW46 and REVIEW47, with proof. In
   particular: for scheme (M1), is there a bound for the error of the root observable in terms of the
   residuals of the pulled-back tests at each node (a sharpening of REPORT47 (2) in which only the tests the
   parent needs appear)? State it with constants or say why not.
4. **Verdict.** Is a two-dimensional contraction or an environment-optimised tree a method for the averaged
   channel that beats sampling at any accuracy and cost, at the benchmark? Odds, labelled as yours. If not,
   say which structure of the problem defeats it; that is a result.

## Rules specific to this brief
- The owner knows the tensor-network literature (boundary matrix-product contraction, corner transfer
  matrices, tree networks and MERA, influence functionals); do not explain or survey it; cite only what you
  have read.
- Two-dimensional patches only; smaller systems only as checks of code against direct computation.
- Every floating-point or sampled number is labelled; agreement with sampling is not a certificate.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
