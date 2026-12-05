# Novelty check for claims A, B, C (2026-12-05)

Source: one Sonnet subagent, about 20 tool calls. Existing notes LIT3_pointwise.md, LIT3_channel.md, LIT_cftp.md, LIT_fourier.md were read (head and tail, plus grep of verdict/not-found lines) and are not repeated.

Tools. Scite: every call failed ("requires a paid scite plan"); unusable. Consensus: one query. WebSearch (standard mode; returns a model-written summary of result pages, not the pages): about 15 queries. WebFetch: one page (mp_arc 04-248 abstract). No PDF was downloaded; NO paper was read in full text. Every reading level below is therefore "snippet/summary" or "abstract (via fetch summary)". No query carried personal or project details.

Absence is not proof of novelty. The searches could not see inside Jaksic-Last Inventiones 2000 and Duke 2006, Simon 1994/1998, Klopp 2011, Combes-Germinet-Klein 2009, Dietlein-Elgart 2021, Johri-Bhatt, Ujfalusi-Varga; only abstracts or summaries. A statement about averaged two-spectral-measure objects could sit in the body of a paper whose abstract does not mention it.

---

## CLAIM A (limit of p_t(x) without time averaging, via the averaged gap measure)

Verdict: NOT FOUND (as a theorem for the Anderson model without spectral-type assumptions). Physics side: FOUND IN WEAKER OR HEURISTIC FORM (saturation value = averaged IPR, no argument).

Items.
1. Jaksic-Last, "Spectral structure of Anderson type Hamiltonians", Invent. Math. 141 (2000) 561-577; mp_arc 99-204. Level: abstract (search summary). Statement: for H_0 + sum omega(n) (delta_n|.) delta_n with independent absolutely continuous omega(n), a structural decomposition of the Hilbert space into a.s. H-invariant subspaces; well-behaved a.c. spectrum is pure. No mention of products of spectral measures or differences. Differs: structure of the spectrum of one operator.
2. Jaksic-Last, "Simplicity of singular spectrum in Anderson-type Hamiltonians", Duke Math. J. 133 (2006) 185-204; mp_arc 04-248. Level: abstract (WebFetch of the mp_arc page; the fetch summary said nothing about product measures, tensor products or averaged measures). Statement: "the singular spectrum of H_omega is almost surely simple". Differs: simplicity is the statement that the atom of the gap measure at 0 carries no off-diagonal weight; it says nothing about the density of E-E' away from 0. (Simplicity is, however, a necessary ingredient that the project's atom-at-zero identification resembles.)
3. Simon, "Spectral averaging and the Krein spectral shift", Proc. AMS 126 (1998); Caltech record seen. Level: abstract/summary. Statement: for A(s)=A_0+sB, B>=0 trace class, the s-integral of Tr(B^{1/2} E_{A(s)} B^{1/2}) equals the spectral shift density. One parameter, one spectral measure. Simon, "Cyclic vectors in the Anderson model" (Rev. Math. Phys. 1994): not read (earlier note also did not read).
4. Minami/Wegner two-point tools: Klopp, "Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime", arXiv:1004.1261 (CMP 2011; journal data not verified). Level: abstract snippet. Statement: decorrelation estimates for eigenvalues localized near two distinct energies; in d=1 all energies, in d>=2 energies sufficiently far apart; consequence: independence of local level statistics at two distinct energies. Differs: localized regime only, counting-type events (probabilities), not an L^1 density of a gap measure weighted by eigenvector overlaps, no result outside localisation. Combes-Germinet-Klein 2009 (generalized eigenvalue counting, two-interval Minami; snippet in LIT3), Dietlein-Elgart, JEMS 23 (2021) 1257-1293, arXiv:1712.03925 (abstract summary: level spacing and Minami estimate for continuum alloy-type operators near the bottom of the spectrum, Poisson statistics): same difference; they concern minimal distance/number of eigenvalues, near spectral edges, not gaps weighted by overlaps. Answer to question (5): none of the abstracts or summaries states absolute continuity of the distribution of eigenvalue differences weighted by eigenvector overlaps, inside or outside localisation.
5. New (2026) items touching "two copies": Jaksic-Last-Warzel, "A Note on Extended States on the Bethe Lattice", arXiv:2609.06987 (Consensus abstract): a cyclicity criterion for Anderson-type Hamiltonians reduced to non-singularity of spectral measures of two independent copies of the rooted tree (Hellinger affinity), plus a quantitative criterion on Z^d via the Schur complement of the Poisson transform of a 2x2 matrix spectral measure. Not read beyond abstract. Closest in spirit to "two spectral measures averaged over independent potentials", but it addresses a.c. spectrum of one operator (weak disorder), not the gap measure or time limits. Worth reading by the project because it handles joint spectral measures of two independent copies.
6. RAGE / time averages: Aloisio, arXiv:1906.00867 (snippet) states RAGE in its time-averaged form; Leclerc, arXiv:2512.06844 (snippet) weakens the spectral-measure hypothesis ("eventual absolute continuity") for RAGE-type conclusions of a Fibonacci Hamiltonian. Neither addresses the disorder-averaged limit without time averaging.
7. Physics, question (3): Hopjan-Vidmar, arXiv:2212.13888 (search snippet, via a search-engine summary): "At long times, P(t) approaches the average inverse participation ratio of eigenstates of H in the eigenbasis of H_0" (finite systems, where the infinite-time value is by definition the diagonal-ensemble value; finite-size correction vanishing with dimension). arXiv:1910.11332 (snippet): per realization the survival probability fluctuates around its infinite-time average. Also arXiv:2502.16884 (snippet): small-world graphs, return probability converges to a finite value, taken as localisation. In all of these the identification limit = IPR is treated as the standard long-time (time-averaged) value of a finite system; no argument for existence of the limit of the disorder average on an infinite lattice was seen. Gneiting-Nori (arXiv:1702.01902; snippet in the previous search) states that disorder-induced dephasing "remains bounded"; Kropf-Gneiting-Buchleitner (LIT3_channel) leaves the asymptotic Anderson case open.

Contradicting items: none found. Query for (4), counterexample with an absolutely continuous single-site law: nothing found. Standard fact (from memory, not a finding): for a single realization with pure point spectrum, p_t(x) is almost periodic and does not converge, so averaging over disorder is essential; this does not contradict the claim.

Could not read: bodies of 1, 2, 3, 4; Simon 1994; Minami 1996 and Bellissard-Hislop-Stolz bodies; Jaksic-Last-Warzel body (could contain a two-copy averaging lemma); any paper in Russian/French.

---

## CLAIM B (linear-in-h distance from dephasing; resonant pairs)

Verdict: FOUND IN WEAKER OR HEURISTIC FORM for the qualitative picture (two-site resonances are the leading non-trivial effect at strong disorder, probability proportional to J/W). NOT FOUND for an explicit linear coefficient in the averaged return probability/IPR or for any diamond/trace-norm channel statement.

Items.
1. Johri-Bhatt, "Singular behavior of Anderson localized wavefunctions for a two-site model", PRB 86, 125140 (2012), arXiv:1205.5096; and PRL 109, 076402 (2012), arXiv:1106.1131. Level: search summaries only. Statement (summary): analytic two-site model; for bounded disorder distributions the ensemble-averaged IPR I(E) and the density of states are non-analytic at E = +-E_2. Differs: energy-resolved IPR for a two-site model, bounded box disorder; not the energy-integrated first-order coefficient on a lattice, no channel.
2. Ujfalusi-Varga, arXiv:1205.4569 (summary): strong-disorder limit via a two-site Hamiltonian, uniform disorder, IPR non-monotonic in energy due to few-site effects; "IPR should approach 1 at strong disorder". Level: summary. No coefficient seen.
3. arXiv:cond-mat/0303274 / cond-mat/0212035 (summaries): perturbation expansion of the phase-space IPR at strong disorder, approach to the large-W limit from above; cited coefficient not visible in the snippet.
4. Imbrie, "Multi-scale Jacobi method for Anderson localization", arXiv:1406.2957 (summary): pair resonance defined by |V_x - V_y| < epsilon, probability bounded by (2 rho_0 epsilon)^{|path|}; a 2026 arXiv appendix (id not captured) says the first nontrivial case is a two-site resonance with larger clusters suppressed by powers of J_0/W. Supports "resonant pairs are first order in J/W" (the density of V_x - V_y at 0 times a width proportional to J gives the linear order, in the project's Gaussian case rho_0 = 1/(2 sqrt(pi)) for the difference of two standard Gaussians); but no one states the averaged-channel consequence.
5. Mott resonances and Mott's law are in LIT3_pointwise (items 10, 14); no linear coefficient there either.

Contradicting items: none. Note that all two-site and IPR work is numerics or two-site analysis; per project rule 5 these are labels, not lattice evidence.

Could not read: PRB 86 125140 body; cond-mat/0303274 body (the perturbative IPR coefficient might be there); Ujfalusi-Varga body. These are the three places where a linear coefficient could hide, so claim B's coefficient novelty is not settled.

---

## CLAIM C (exact sampler, finite queries; rate zero impossibility)

Verdict: NOT FOUND (sampler); NOT FOUND (impossibility statement, as a statement about localisation/infinite-time weight).

Items.
1. LIT_cftp.md already records: no CFTP/perfect simulation for random Mobius/Riccati recursions, no infinite-volume sampler with certified truncation error. This session's queries add nothing contrary.
2. Weyl m-function / finite-subset approximation of infinite-volume Green function diagonal elements on the Bethe lattice (search summary, arXiv 1710.02293 area "Random Schrodinger operators on discrete structures"; self-avoiding random walk expansion bounds). Level: summary. Differs: analytic bounds for fractional-moment theory, not an algorithm with almost-surely finite query count.
3. Solvability complexity index: Ben-Artzi-Colbrook-Hansen-Nevanlinna-Seidel, "Computing spectra - on the solvability complexity index hierarchy", arXiv:1508.03280; Numer. Math. 2021 (doi 10.1007/s00211-021-01265-w) (summary). Statement (summary): spectrum of Schrodinger operators from point samples of V; for potentials with a single discontinuity no algorithm computes the spectrum as a limit; from finitely many values one can get an enclosure with known error in good classes. Closest to "no finite-query algorithm": computability of the SPECTRUM of a deterministic operator from samples, not of spectral weights of a finite set, not almost-sure finite query, not random fields. Differs substantially.
4. Spectral type is generic/non-determined by finite windows: Simon, "Singular continuous spectrum is generic", Bull. AMS 31 (1994) (snippet); a June 2026 preprint arXiv:2606.12121 (Avila-Damanik, snippet only) on generic bounded potentials. These show spectral type is a tail/G_delta-type property, which is a qualitative form of "not determined by any finite window" (from memory/standard: spectral type is unaffected by finite changes of V, because finite-rank perturbations preserve a.c. and singular parts; not a finding). No source states the specific claim that the infinite-time weight of a finite set cannot be reproduced by a finite-query algorithm for a single field.

Contradicting items: none.

Could not read: any paper on rigorous numerical enclosures for random operators (Marchetti, Damanik, Gorodetski-type leads were suggested by the search tool but not verified; do not treat as findings); Kendall CFTP literature beyond LIT_cftp.

---

## Queries run (this session)
Scite search_literature x4 (all failed: paid plan). Consensus: disorder-averaged time evolution Anderson limit t to infinity without time averaging, a.c. spectral measure of eigenvalue differences.
WebSearch: Jaksic-Last Spectral structure abstract; Klopp decorrelation abstract; Anderson return probability long-time limit IPR quench; strong disorder resonant pairs linear in t/W IPR; Johri-Bhatt two-site IPR; exact simulation random Schrodinger infinite volume Weyl disc enclosure; spectral type not determined by finite window / non-computable; Jaksic note two independent copies cyclicity; computability of spectrum SCI random Schrodinger; strong-disorder IPR first order coefficient box disorder; ensemble-averaged density matrix long-time limit dephasing Riemann-Lebesgue; Simon spectral averaging two-parameter product; Dietlein-Elgart abstract; survival probability saturation = averaged IPR LDOS Riemann-Lebesgue; RAGE without time averaging counterexample.
WebFetch: web.ma.utexas.edu/mp_arc/a/04-248.
