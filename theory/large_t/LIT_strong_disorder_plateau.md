# Literature check: Pi_x ~ C_d h^d [log(1/h)]^(d-1) at strong disorder

Date: 2026-12-04. Tools: web search (standard), web fetch, local pdftotext of fetched PDFs. Scite MCP refused (needs paid plan); Consensus not used. About 21 searches in total.

Verification labels: FULL = full text (or relevant sections) read; ABS = abstract / search snippet only; MEM = from memory, not verified.

## VERDICT on Question 1

**Found a weaker or neighbouring statement; the exact claim (h^d log^(d-1)(1/h) law for the averaged eigenfunction correlator / infinite-time probability in h = J/sigma, with or without coefficient) was NOT found after the searches listed below.**

Neighbouring statements that exist:
1. Cuevas–Kravtsov (2007) and Tikhonov–Mirlin (2020) have a ln^(d-1) factor from resonances for the averaged two-eigenfunction correlation at small energy separation omega (ln^(d-1)(delta_xi/omega)). The variable is omega, not h, and no h^d prefactor or coefficient is given. It does show the same mechanism (rare resonances dominate the average, with a ln^(d-1) phase-space factor).
2. Schenker (2015) obtains a per-step factor gamma = e ln(lambda)/lambda for E|G|^(1-1/ln lambda). That is the "h log(1/h) per step" structure, but as an upper bound on a fractional moment, with a self-avoiding-walk count, not an asymptotic law with log^(d-1) and not a second moment.
3. Absence of evidence after ~21 searches is not proof of novelty. Searches were web-index based, I could not read most journal full texts, and the older condensed-matter literature (Anderson-glass / Mott resonance papers, Russian-school 1D papers) is poorly covered by arXiv-centred search. The Aizenman–Warzel book and Medina–Kardar PRB were not read.

## Items

### A. Closest neighbouring result (log^(d-1) from resonances)

**A1.** E. Cuevas and V. E. Kravtsov, "Two-eigenfunction correlation in a multifractal metal and insulator", Phys. Rev. B 76, 235119 (2007), arXiv:0707.4585.
- Shows: for Anderson-type models in the localized (insulating) phase, the correlation of |psi|^2 at the same point for eigenstates at energy separation omega << delta_xi has the logarithmic enhancement N^2 C(omega) ~ xi^(d-d2) ln^(d-1)(delta_xi/omega) (their Eq. 28; delta_xi ~ xi^(-d) the level spacing in a localization volume). They explain it as resonant pairs, phase volume R^(d-1), and relate it to Mott's law sigma(omega) ~ omega^2 ln^(d+1)(1/omega), where the extra R^2 from the dipole moment turns d-1 into d+1.
- Verification: FULL for the relevant passage (text extracted from arXiv PDF, around Eqs. 25-28) plus abstract.
- Relation to claim: same mechanism and same exponent d-1 on the logarithm, but frequency-resolved, at fixed localization length, a scaling form with no coefficient. Not h -> 0 at fixed lattice distance d. The log argument is delta_xi/omega rather than sigma/J. Not the same as the zero-frequency (time-averaged) quantity, where omega is replaced by the width set by the hopping.

**A2.** K. S. Tikhonov and A. D. Mirlin, "Eigenstate correlations around the many-body localization transition", Phys. Rev. B 103, 064204 (2021) [journal details MEM; arXiv:2009.09685 verified].
- Shows: quotes the Cuevas–Kravtsov form (their Eq. 7) and states that rare resonant events (pairs of states far apart that hybridise) "determine the average value beta(omega) in the case of d-dimensional system with d > 1", the factor ln^(d-1)(delta_xi/omega) being "resonant enhancement". Uses resonance counting at strong disorder on random regular graphs.
- Verification: FULL for the relevant passage (extracted text). Journal reference not checked.
- Relation: confirms the rare-resonance-dominates-average picture and the ln^(d-1) factor in the frequency-resolved form; no h^d law, no coefficients.

### B. Rigorous large-disorder bounds

**B1.** J. Schenker, "How large is large? Estimating the critical disorder for the Anderson model", Lett. Math. Phys. 105, 1-9 (2015), arXiv:1305.6987 (v2, Oct 2014). DOI of the journal version: 10.1007/s11005-014-0729-7 (from the Springer URL seen in search).
- Shows (Theorem 1, Eq. 2.5): for uniform disorder of strength lambda > e, with gamma(lambda) = e ln(lambda)/lambda and mu_d gamma < 1, E|G_z^(Lambda)(x,y)|^(1-1/ln lambda) <= (ln lambda) C_gamma(x-y), where C_gamma is the self-avoiding-walk correlation function sum_N gamma^N #SAW_N(y,x). So the fractional moment with s = 1 - 1/ln(lambda) gives a per-step factor of order ln(lambda)/lambda, i.e. h log(1/h) with h = 1/lambda. Localization for lambda > lambda_And, lambda_And = mu_d e ln lambda_And, matching Anderson's 1958 heuristic. Also notes Aizenman–Graf's optimisation over s gives lambda_AG = 4 d e ln lambda_AG.
- Verification: FULL (arXiv PDF text read, Intro, Sec. 2, start of Sec. 3). This answers 2(c): yes, the optimisation s = 1 - 1/ln(lambda) giving h log(1/h) per step is exactly in this paper (and in the Aizenman–Graf bound (1.3), 4d/(1-s) form, optimised). The paper gives only upper bounds on fractional moments (s < 1), no lower bound, no second-moment asymptotics, no log^(d-1) power. The count of walks is the SAW connective constant, not the straight-path count; the straight path alone would give no log^(d-1) in an upper bound.
- Note: the claim "the second moment (s = 2, eigenfunction correlator) is dominated by resonances and gets h^d log^(d-1)" is NOT in this paper. The eigenfunction correlator bound goes through s < 1 moments and Hölder/sup-over-t arguments (see B2).

**B2.** M. Aizenman and G. Molchanov, "Localization at large disorder and at extreme energies: an elementary derivation", Commun. Math. Phys. 157, 245-278 (1993), DOI 10.1007/BF02099760.
- Shows: fractional-moment method; E|G(x,y;E+i eta)|^s <= C e^(-mu|x-y|) for some s in (0,1) at large disorder, giving exponential decay of the eigenfunction correlator / dynamical localization.
- Verification: ABS (search snippets). Did not read the text; no explicit coefficient or log power known to me from it (MEM: the decay rate quoted there is of the form ln(1/ (const h^s ...)), no resonance asymptotics).

**B3.** M. Aizenman and S. Warzel, "Random Operators: Disorder Effects on Quantum Spectra and Dynamics", Graduate Studies in Mathematics 168, AMS (2015/2016). Verification: ABS (bibliographic page only). Not read; I have no evidence it contains the h^d log^(d-1) law. MEM: it treats eigenfunction correlator via fractional moments and gives only exponential bounds.

**B4.** M. Aizenman and S. Graf, "Localization bounds for an electron gas", J. Phys. A 31, 6783-6806 (1998) [MEM]; cited by Schenker as [2]. Gives the lambda^s > 4d/(1-s) condition (verified in B1's introduction). The paper itself not read.

**B5.** M. Tautenhahn, "Localization criteria for Anderson models on locally finite graphs", J. Stat. Phys. 144 (2011), arXiv:1008.4503. Verification: ABS only. Per Schenker, its Theorem 2.2 bounds the resolvent at large disorder in terms of self-avoiding-walk connectivity. Journal details MEM.

**B6.** J. Z. Imbrie, "Multi-scale Jacobi method for Anderson localization", Commun. Math. Phys. 341, 491-521 (2016), arXiv:1406.2957. Verification: ABS. KAM-style proof of exponential decay of eigenfunction correlator; no sharp per-step factor in the abstract.

**B7.** D. Macera, "Non-Lyapunov annealed decay for 1d Anderson eigenfunctions", arXiv:2307.07626 (J. Math. Phys. 2024 per search snippet; unverified). Verification: ABS. Shows that at large disorder the annealed (averaged eigenfunction correlator) exponential decay rate in 1D is not the Lyapunov exponent; no formula in the abstract. This is the rigorous statement of "averaged differs from typical" in 1D and is worth reading in full for 1D quantitative rates.

**B8.** S. Jitomirskaya, H. Krüger, W. Liu, "Exact dynamical decay rate for the almost Mathieu operator", Math. Res. Lett. 27 (2020), arXiv:1812.02860. Verification: ABS. Annealed rate = Lyapunov exponent for supercritical AMO (deterministic-type model); contrast case to B7.

### C. Forward scattering and typical vs. average

**C1.** P. W. Anderson, "Absence of diffusion in certain random lattices", Phys. Rev. 109, 1492 (1958). Verification: MEM for the paper; Schenker (FULL) confirms Anderson's Eq. (84) gives the critical-disorder equation lambda = mu e ln lambda from the self-avoiding-walk/forward-path count. That is the origin of the "e ln(lambda)/lambda per step" factor.

**C2.** M. Medina and M. Kardar, "Quantum interference effects for strongly localized electrons", Phys. Rev. B 46, 9984-10006 (1992). Verification: ABS (bibliographic record and snippets only). Sums over directed (forward) paths with random-sign interference; related Kardar Les Houches notes (arXiv:cond-mat/9411022) have a section on moments of the correlation function. Not read, so I cannot say whether it addresses log factors from resonances. MEM: it works with log-typical quantities and moments in a strong-localization limit where resonances are assumed absent.

**C3.** F. Pietracaprina, V. Ros, A. Scardicchio, "Forward approximation as a mean-field approximation for the Anderson and many-body localization transitions", Phys. Rev. B 93, 054201 (2016), arXiv:1508.05097. Verification: ABS (arXiv listing) plus MEM for the PRB reference. Analyses the forward approximation (sum over shortest/directed paths, resonances neglected or treated by an energy cut-off) and argues it is a mean-field theory for the transition in infinite dimension; shows virtues and limits.

**C4.** A. Scardicchio and T. Thiery, "Perturbation theory approaches to Anderson and Many-Body Localization: some lecture notes", arXiv:1710.01234. Verification: ABS. Covers forward scattering approx in d=1 and on the Bethe lattice; naive perturbation theory diverges due to local resonances. Did not find the h^d log^(d-1) law in the snippets; full text not read.

**C5.** (Nearby) "Statistics of Green's functions on a disordered Cayley tree and the validity of forward scattering approximation", arXiv:2108.10326 (authors/journal not verified). Verification: ABS. Says typical G is much smaller than average in the localised regime and stresses correlated resonances along the path, and that FSA works well at strong disorder in 2D. Bears on moments vs typical but gives no coefficient for the lattice.

### D. Averaged vs typical in 1D; Lifshitz–Gredeskul–Pastur; Berezinskii

**D1.** I. M. Lifshitz, S. A. Gredeskul, L. A. Pastur, "Introduction to the Theory of Disordered Systems", Wiley (1988). Verification: ABS (cited by other papers only). Standard reference for 1D Lyapunov exponent, typical vs averaged transmission.

**D2.** V. L. Berezinskii, Sov. Phys. JETP 38, 620 (1974); L. P. Gor'kov, O. N. Dorokhov, F. V. Prigara, Sov. Phys. JETP 58, 852 (1983) [both MEM; original not found online by the search]. Berezinskii diagrammatic technique for the density correlator in 1D; I did not find the strong-disorder (resonance-dominated) treatment or any log^(d-1) statement.
- General verified background: search snippets (arXiv:cond-mat/0408642, arXiv:2012.00305) state that 1D typical transmission ~ exp(-2L/l) while averaged transmission is controlled by rare configurations (ln<T> vs <ln T> differ). ABS only.

### E. Mott resonances (ac conductivity)

**E1.** A. Klein, O. Lenoble, P. Müller, "On Mott's formula for the ac-conductivity in the Anderson model", Ann. of Math. 166, 549-577 (2007), arXiv:math-ph/0508007. Verification: ABS (snippet). Proves a weaker bound (log)^(d+2) vs Mott's (log)^(d+1) for the ac conductivity at low frequency; this is the rigorous pair-resonance log analogue (frequency, not h). [Author initials first names: A. Klein, O. Lenoble, P. Müller as in MEM; not verified.]

### F. First-order strong-disorder results (question 2d)

- Searches for "Pi_0 = 1 - 2 sqrt(pi) h" (averaged infinite-time return probability to first order, Gaussian disorder, or the general-density form with z rho^2 integral) found nothing. Only qualitative statements (plateau value of the return probability is tied to the IPR; perturbation expansion breaks down at strong disorder on the Bethe lattice, arXiv:2606.24671 [ABS]). No source found with an explicit first-order coefficient. Verdict for 2(d) first-order term: not found.
- Frasca, "Localization in a strongly disordered system: a perturbation approach", arXiv:cond-mat/0604595 [ABS]: strong-disorder perturbation method, localization length corrections; not the return probability.

### G. Question 3 (per-step factor of order h log(1/h) for averaged eigenfunction correlations)
- Only B1 (Schenker, upper bound for fractional moment, s = 1 - 1/ln lambda, per-step e ln(lambda)/lambda; FULL) and the Aizenman–Graf s-optimisation (same structure, 4de ln lambda) came up. No statement that this per-step factor is attained for the averaged second moment, and no statement about the log^(d-1) power. Related qualitative support: Tikhonov–Mirlin/Cuevas–Kravtsov (A1, A2). For the 1D averaged quantity see B7.

## Search queries used (about 21)
1. strong disorder Anderson model averaged eigenfunction correlator h^d log(1/h)^(d-1) resonances
2. Schenker "How large is large? ..." arXiv
3. forward scattering approximation Anderson localization Pietracaprina Ros Scardicchio 2016 arXiv
4. Medina Kardar 1992 "Quantum interference effects for strongly localized electrons" forward scattering directed paths moments
5. Anderson localization strong disorder perturbation theory averaged |G(0,x)|^2 logarithmic corrections resonances expansion in J/W square lattice
6. Aizenman Molchanov 1993 localization at large disorder ... elementary derivation fractional moment
7. [fetch] arXiv 1305.6987 PDF (full text)
8. Anderson localization infinite-time return probability strong disorder first order correction 1 - c W^-1 averaged IPR perturbation resonances
9. Berezinskii density correlator strong disorder 1D Gor'kov Dorokhov Prigara 1983 averaged vs typical transmission
10. Aizenman Warzel "Random Operators..." AMS GSM 168 eigenfunction correlator
11. Anderson model large disorder expansion eigenfunction correlator Q(x,y) asymptotics coupling constant log resonances lower bound
12. Bethe lattice Anderson strong disorder average Green function moments resonances typical vs average |G|^2 1/W^d log corrections Tikhonov Mirlin
13. [fetch] arXiv 2307.07626 abstract; 14. [fetch] arXiv 1406.2957 abstract
15. Lifshitz Gredeskul Pastur "Introduction to the Theory of Disordered Systems" Lyapunov average transmission
16. Anderson model 1D large disorder annealed eigenfunction decay rate log(W) vs Lyapunov averaged |psi(x)|^2|psi(y)|^2
17. Anderson localization "rare resonances" dominate average moments eigenfunction correlations strong disorder logarithmic enhancement Wegner ...
18. Jitomirskaya Krüger Liu exact dynamical decay rate almost Mathieu annealed
19. [fetch] arXiv 2009.09685 PDF (full text, passage on ln^(d-1)); 20. [fetch] arXiv 0707.4585 abstract and PDF (full text passage)
21. time-averaged return probability strong disorder expansion coefficient pair resonances; 22. Tautenhahn localization criteria locally finite graphs; 23. Mott ac conductivity omega^2 ln^(d+1) resonant pairs Berezinskii Gor'kov.
(Scite search attempted, refused: paid plan required. Consensus not used.)

## Caveats
- Several references (C2, C3 journal details, D2, E1, B4, A2 journal) are from memory and flagged; double-check before citing.
- Not searched: Mott/Anderson-glass papers for the zero-frequency limit, Altshuler–Kravtsov–Lerner-type literature, numerical 2D studies of the plateau in Pi_x at large W, Wegner-estimate-based lower bounds for eigenfunction correlators, Thouless/Kappus–Wegner strong-disorder 1D papers. Any of these could contain the claim in some form.
- Recommended follow-up (not done): read Cuevas–Kravtsov Sec. on Eq. 25-28 and ref [53]-type derivations to see whether the omega -> (hopping-induced width) substitution reproduces h^d log^(d-1) with coefficient C_d; read Macera (B7) for 1D rigorous annealed rates.
