# M25_strong_disorder_rg — constructive strong-disorder diagonalisation and high-order cluster resummation

Context. M14 (read its REPORT) did resonant-pair theory, exact dimers, a linked-cluster expansion to
4 sites and nested finite squares. The cluster expansion converges only for W >= 32; at W = 8 it
leaves [0, 1]. The coverage audit found three strong-disorder methods nobody tried:
(a) Imbrie-type multiscale Jacobi rotations / iterated Schrieffer–Wolff ("displacement
    transformations"): J. Z. Imbrie, "Multi-scale Jacobi method for Anderson localization",
    Commun. Math. Phys. 341, 491 (2016); and its numerical cousins — Wegner / Głazek–Wilson flow
    equations, constructions of local integrals of motion (Rademaker–Ortuño; Thomson–Schiró flow
    equations), sequential resonance decimation. For ONE particle these produce a quasi-local
    unitary U with U^† H U diagonal up to a controlled remainder, hence e^{-itH} explicitly.
(b) High-order numerical linked-cluster expansion in ROOTED clusters (tens to hundreds of sites are
    cheap for one particle), with series acceleration (Euler, Wynn epsilon, Shanks), convergence
    monitored in cluster order as a function of t.
(c) Forward-scattering approximation and its systematic corrections for the eigenfunction
    correlator at t = infinity.
Verify references before citing.

Tasks
1. Implement (a): a per-sample perturbative diagonalisation in hopping/W with explicit treatment of
   resonances (rotate resonant blocks exactly), to finite order / finite range, with an a-posteriori
   residual r = ||H U - U D|| per sample. A residual gives a RIGOROUS per-sample error bound
   | <x|e^{-itH}|0> - approx | <= t * r (Duhamel) — use it: report certified per-sample intervals and
   the resulting interval for the average (plus sampling CI). How does r depend on W, order, range?
   What fraction of samples has resonances that defeat the expansion at W = 16, 8, 4?
2. From (a), the t = infinity value: P_esc(inf) from the approximate eigenvectors, with an error
   estimate; compare with M14's nested squares and M02's ED.
3. Implement (b) to the highest order affordable; report P_esc(t) vs order for W = 8, 16, R = 0, 3,
   t in {1, 4, 16, 64, inf}; does resummation extend convergence below W = 32?
4. Regime table and verdict: down to which W, and up to which t, does any strong-disorder
   construction give (i) 1e-2 accuracy, (ii) a certified interval? Is the limitation resonances
   (probability ~ 1/W per bond) or the range of the transformation?

Read first: M14 (essential), M11, M02, M04 (hopping expansion: repeated-bond terms scale as 1/W at
every hop order — relevant to why naive expansions fail).
