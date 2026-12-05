# LIT_moebius, section 7: Diagonal layers

Note: sections 1 to 6 of this file were not present in the project tree when this section was written (no earlier LIT_moebius.md existed); this file holds section 7 only. Nothing below was read beyond search-result snippets unless stated.

Setting: layers D_r = {x1+x2 = r}; inter-layer operator T = -J(1+S), not boundedly invertible; G_r = (sigma V_r - z - J^2 (1+S) G_{r+1} (1+S)^*)^{-1} on l^2(Z).

## (a) Transfer matrices / recursive Green functions along (1,1)

One web search only (standard mode). Found nothing treating the square-lattice Anderson model with layers along the diagonal. What came up, all unopened beyond the snippet:
- Recursive Green function codes for the square-lattice Anderson model use rows (principal layers) with identity inter-layer coupling (github brucefan1983/rgf-electron-matlab).
- Graphene RGF review (arXiv 1304.3934): says the simple eigenmode expressions for square-lattice leads do not carry over directly to zigzag or armchair leads, so a non-row layering needs modified treatment (snippet only).
- Chalker-Coddington network model scaling paper (arXiv cond-mat/9501106) appeared in results; I did not open it and did not verify that its layers are diagonal; treat the claim as unconfirmed.
- Not searched: mathematics of transfer matrices with non-invertible off-diagonal blocks ("singular Jacobi block operators"). Could not settle; no references to give.
Result: no reference found for the diagonal Green-operator form. This is absence in one search, not evidence of absence.

## (b) Richter and Werner; Richter thesis

- S. Richter and R. F. Werner, "Ergodicity of quantum cellular automata", J. Stat. Phys. 82 (1996); arXiv cond-mat/9504001 (preprint KUL-TF-95/10). I could read only the abstract as returned by search. It says: they define a class of dynamical maps on the quasi-local algebra of a quantum spin system that are quantum analogues of probabilistic cellular automata; they develop criteria for ergodicity (a unique invariant state), intuitively holding when the local transition operators are sufficiently disordered; the criteria also give exponential decay of correlations in the invariant state. The preprint introduction is said to generalize the Maes-Shlosman criterion for probabilistic cellular automata. The journal volume/page details were not confirmed by the search (only the arXiv record was found).
- Answer to the question: from the abstract, this paper is about the invariant state of a dynamics and its ergodicity, not about building a two-dimensional state from a one-dimensional transfer operator along space-time diagonals. Not confirmed either way beyond the abstract.
- S. Richter, "Construction of states on two-dimensional lattices and quantum cellular automata", PhD thesis, Osnabrueck, 1994: title and year only, as cited in the reference list of the arXiv paper above. The thesis itself, its abstract and its contents were not found; what it constructs is unknown to me. Suggested next step: Osnabrueck university library catalogue, or the reference lists of Schumacher-Werner, "Reversible quantum cellular automata" (arXiv quant-ph/0405174).

## (c) Pointers only

- Baxter, "Exactly Solved Models in Statistical Mechanics" (Academic Press, 1982): diagonal-to-diagonal transfer matrices and corner transfer matrices. Standard reference; not checked here.

## (d) HSS / H-matrix compression of boundary Green functions

One search. Not opened beyond snippets; no rank numbers verified.
- Hetmaniuk, Zhao, Anantram, nested dissection for charge density in nanodevices, compared with the recursive method, two-dimensional problems (arXiv 1305.1070 appears to be the related work; unconfirmed).
- Hierarchical Schur complement (HSC) method extended to 3D NEGF (arXiv 1702.05167 appears to be related); the snippet says RGF costs O(N^7) in 3D.
- Multi-layer HSS (MHS): the snippet says standard HSS rank can grow quickly with N for some 2D problems, which motivated MHS (ccam.math.purdue.edu/docs/mhs.pdf, unopened).
Rank behaviour reported for the lattice boundary Green functions: not read. Could not settle.

## Recollection to confirm or correct

Owner's recollection: "the standard choice is rows because the off-diagonal block is the identity and the symplectic transfer matrix exists; I know of no Anderson work in the diagonal Green-operator form."
- First half (rows standard, identity coupling): consistent with the codes found in (a); not independently checked in the literature.
- Second half: my one search found no such work either. Not confirmed; not refuted.
