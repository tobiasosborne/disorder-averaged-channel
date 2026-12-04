# M21_cluster_medium — cluster effective-medium theories with a two-particle vertex

Idea. M06 did the single-site CPA plus its conserving ladder vertex (and a Cooperon): accurate at weak
disorder and short times, but no localisation (P_esc at W = 8, R = 10, t = 64: 0.53 vs 0.14 exact).
Cluster extensions claim to restore non-local correlations systematically in the cluster size Nc:
molecular CPA (Tsukada; Ducastelle), nonlocal CPA / dynamical cluster approximation (Jarrell &
Krishnamurthy, PRB 63, 125102 (2001)), travelling cluster approximation (Mills & Ratanavararaksa),
cellular DMFT-type embedding, typical-medium DCA for Anderson localisation (Ekuma, Terletska, Tam,
Meng, Moreno, Jarrell, PRB 89, 081107 (2014); Terletska et al. review, Appl. Sci. 8, 2401 (2018)),
and the cluster two-particle formalism for conductivity/diffusion (Jarrell–Krishnamurthy; Zhang et
al. on two-particle typical-medium theory). Verify references before citing.

Tasks
1. Implement an average-medium cluster theory for the one-particle function (molecular CPA and/or DCA,
   Nc = 1, 4, 9, 16 if affordable; exact cluster disorder average by sampling or quadrature) for the
   uniform distribution. Validate Nc = 1 against M06's CPA (`bench/methods/M06_cpa_ladder/`).
2. The observable is TWO-particle: E[G^R(0,x; E+w/2) G^A(x,0; E-w/2)]. Build the cluster-consistent
   two-particle quantity (cluster irreducible vertex from the embedded cluster, lattice Bethe–Salpeter;
   or the simplest defensible approximation — say exactly which and whether it conserves probability).
   Transform to time, compute P_esc on the grid (R = 0, 3, 10; all W; t up to 64 and 256 where stable).
3. Convergence in Nc: does the error against the reference decrease with Nc, in which regimes, and
   how fast? Is |P(Nc) - P(Nc')| a usable error indicator (compare it with the true error)?
4. Localisation: does any affordable Nc bend P_esc away from the diffusive answer at W = 8, 16?
   Try the typical-medium variant (TMDCA) and report what it gives for the time-domain observable —
   M16 found single-site TMT fails badly for dynamics (0.72 vs 0.18 at W = 16, t = 0.25); does the
   cluster version repair this or not?
5. Exactness statements: which Taylor order in t (or order in W, or order in 1/Nc) is reproduced
   exactly? Any rigorous bound? (None is expected; say so explicitly, with reasons.)
6. Cost vs Nc, and the regime table.

Read first: M06 (essential; reuse its conventions and `transport_inputs.csv`), M16, M12.
