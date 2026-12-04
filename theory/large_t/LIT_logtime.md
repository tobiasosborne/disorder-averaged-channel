# Literature check: log-time growth, Kuiper scaling, commutator bound, 2D directed-polymer fluctuations

Date 2026-12-04. About 19 web searches plus 8 abstract fetches (limit was about 25). Search tool is a generic web search; it returns short summaries, so "abstract read" means the abstract as relayed by a fetch tool, not full text. Absence below is NOT proof of novelty.

Verification key: [A] abstract page fetched and read; [S] seen only in search-result snippet; [M] from memory, not verified.

## Q1. Logarithmic growth in time of the transition probability (strongly localised single particle)

Neighbouring items found (none states Result 1):

1. Klein, Lenoble, Mueller, "On Mott's formula for the ac-conductivity in the Anderson model", Ann. Math. 166 (2007) 549-577 (page numbers differ between sources), arXiv:math-ph/0508007, DOI 10.4007/annals.2007.166.549. Rigorous upper bound sigma(nu) <= C nu^2 (log 1/nu)^(d+2) in the localisation regime; Mott predicts (log)^(d+1). Frequency domain, not time domain. [A/S]
2. Kirsch, Lenoble, Pastur, "On the Mott formula for the ac conductivity and binary correlators in the strong localization regime of disordered systems", J. Phys. A 36, 12157 (2003), arXiv:math-ph/0307034. Heuristic derivation of Mott's formula and two-point correlators from a deep-wells (resonant pair) picture. Frequency/energy domain. [S]
3. Berezinskii, Zh. Eksp. Teor. Fiz. 65, 1251 (1973) [Sov. Phys. JETP 38, 620 (1974)]; Gor'kov, Dorokhov, Prigara, Zh. Eksp. Teor. Fiz. 85, 1470 (1983) [Sov. Phys. JETP 58, 852 (1983)] (one snippet gave JETP 57, 838; volume uncertain). 1D omega^2 ln^2 omega law. Citations taken from a comment on Gogolin's paper (arXiv:cond-mat/0010492); originals not read. [S/M]
4. Ivanov, "Hybridization description of 1D localization" arXiv:1111.0339 (identification by snippet only; I could not confirm the full author list or title). Mott hybridisation, quantitatively exact asymptotics of correlation functions. I did not find the Ivanov-Skvortsov-Ostrovsky-Fominov paper by name. [S]
5. Hetterich, Serbyn, Dominguez, Pollmann, Trauzettel, "Non-interacting central site model: localization and logarithmic entanglement growth", Phys. Rev. B 96, 104203 (2017), arXiv:1701.02744. Non-interacting Anderson chain plus one central bound state gives logarithmic-in-time spreading of particles and information, due to resonances. Closest time-domain statement of a log from resonances in a non-interacting model, but a different model (central site) and no polynomial-in-log d-dependence. [A]
6. Strongly driven Anderson insulator, arXiv:1704.07390 (authors and journal not obtained). Abstract: charge transport "logarithmic-in-time, with a crucial role being played by far-off Mott-like resonances" (Landau-Zener, drive cycles). Driven problem, not the undriven transition probability. [A]
7. Tikhonov and Mirlin, review (arXiv:2102.05930) and papers on return probability on random regular graphs; Hamiltonian-level return probability approach. Only the snippet seen; nothing on log t in the localised phase of a lattice. [S]
8. Return probability in localised wires: arXiv:1707.03369 ("Dynamics of Anderson localization in disordered wires"), power-law approach to the saturation value, 1D wires. [S]
9. Mu, Gong, Lemarie, "Kardar-Parisi-Zhang Physics in the Density Fluctuations of Localized Two-Dimensional Wave Packets", Phys. Rev. Lett. 132, 046301 (2024), arXiv:2306.08272. Spatial fluctuations of log density at fixed (long) time; abstract has no time dependence. [A]
10. Many-body log light cones: Mallick and Flach, "Logarithmic expansion of many-body wave packets in random potentials", arXiv:2107.09385 (nonlinear/interacting, kept separate); many-body log entanglement growth (Zhang-Prosen-Bardarson-Huse type, [M]). Interacting or nonlinear; separate from single particle.
11. Szoldra, Sierant, Lewenstein, Zakrzewski, "Tracking locality in time evolution of disordered systems", PRB 107, 054204 (2023), arXiv:2211.11480. Abstract only mentions exponentially slow relaxation of a correlation measure in localised phases. (A search snippet claimed log growth for free fermions; the abstract does not support that.) [A]

Not found: a statement that p_t(x) at distance d grows as a degree d-1 polynomial in log t, nor the 4/sqrt(3) (J/sigma)^2 log(J t) constant, nor the time-1/g resonance-visibility argument for strongly localised single-particle lattices. The Mott-law literature (items 1-4) contains the same ingredients in the frequency domain: the effective coupling through off-resonant intermediates, a log-uniform distribution of detunings, and the (log)^(d+1) from counting pairs. Converting sigma(omega) ~ omega^2 log^(d+1) to a time-domain statement is plausibly equivalent but I found no paper doing it. [M: the Fourier relation is my inference.]

## Q2. Brownian-bridge range / Kuiper distribution in localised dynamics

Searched "Brownian bridge range Kuiper distribution Anderson localization wave packet time dependence" and the explicit series. Only pure-probability sources came back: Kuiper statistic K = M+ + M- as range of a Brownian bridge (Perman and Wellner, Stoch. Proc. Appl. 124 (2014) 3106, "On the distribution of Brownian areas / Kuiper"; Biane-Pitman-Yor, "Probability laws related to the Jacobi theta and Riemann zeta function and Brownian excursions", arXiv:math/9912170; Tygert arXiv:2202.00100 [S]). No physics-of-localisation appearance. The Kuiper CDF series sum_j (1 - 4 j^2 z^2) exp(-2 j^2 z^2) is the standard one [M], not checked against the sources.

## Q3. Position-commutator bound on effective couplings / 1/d decay at any disorder

Related, not matching:
- Simon, "Absence of ballistic motion", Commun. Math. Phys. 134, 209-212 (1990), DOI 10.1007/BF02102095. Commutator-type argument showing pure point spectrum precludes ballistic motion. Text not read; snippet only. [S]
- Combes-Thomas estimate (CMP 34 (1973) 251 [M]) gives exponential decay of the resolvent outside the spectrum, which needs distance from the spectrum, not a 1/d law at generic energy.
- Eigenfunction-correlator results (Aizenman-Molchanov, Germinet-Klein) assume localisation. [M]
No source found giving a Schur-complement/Feshbach effective hopping bounded by 2J/(sigma d) via [H, X], or an O(sqrt(log d)/d) transition probability at every disorder strength.

## Q4. 2D strong localisation, directed polymers, R^(1/3)

- Medina and Kardar, "Quantum interference effects for strongly localized electrons", Phys. Rev. B 46, 9984 (1992), DOI 10.1103/PhysRevB.46.9984. Forward-scattering path sum, mapping to directed polymers. Bibliographic data confirmed via snippet; content from memory. (A search returned PRL 69, 1979 as "Medina-Kardar"; that is a KPZ exponent paper, not this one. I did not verify authorship.) [S/M]
- Somoza, Ortuno, Prior, "Universal distribution functions in two-dimensional localized systems", Phys. Rev. Lett. 99, 116602 (2007), PubMed 17930457. Conductance distribution of the 2D strongly localised Anderson model; for narrow leads it is Tracy-Widom (TW). [S via PubMed summary; full abstract not fetched]
- Prior, Somoza, Ortuno, "Conductance distribution in two-dimensional localized systems with and without magnetic fields", Eur. Phys. J. B (2009), arXiv:0906.4188. Forward-scattering mapped to directed random polymers; distribution universal in the strongly localised limit, form depends on lead type; magnetic field does not change the scaled distribution. Abstract says nothing about R^(1/3) explicitly. [A]
- Somoza, Le Doussal, Ortuno, "Unbinding transition in semi-infinite two-dimensional localized systems", Phys. Rev. B 91, 155413 (2015), arXiv:1501.03612. log conductance is F1 TW at the unbinding critical point, F4 in the half-space; argue directed-polymer-like models, including quantum extensions, are in the KPZ class. [A]
- Mu, Gong, Lemarie, PRL 132, 046301 (2024), arXiv:2306.08272. Fluctuations of log wave-packet density in 2D Anderson localisation: exponent 1/3 with distance, TW statistics, roughness exponent 2/3; stretched-exponential correction to the decay. [A]
- Swain, Adam, Lemarie, "2D Anderson Localization and KPZ sub-Universality Classes: sensitivity to boundary conditions and insensitivity to symmetry classes", arXiv:2504.17010 (2025). TW sub-classes depend on lead/boundary configuration, not magnetic field. [A]

Conclusion for Q4: the literature supports R^(1/3) / TW fluctuations of log of the transmission or density in 2D localised systems, with the class set by geometry (narrow vs wide leads, half-space). Conditions as I can state them: fixed (finite) disorder, large R, path-dominated (strongly localised) regime, with scaling with distance R observed numerically and argued by mapping to KPZ, not proved. Mu et al. report it for wave packet densities at fixed disorder. Whether it holds at fixed strong-but-finite h in the ensemble where infinite disorder is taken first is not addressed in anything I read. Caveat: in these works the polymer is a sum over forward paths with random signs; the relation to |G|^2 averages (the quantity here is a disorder average, which is dominated by rare configurations, not typical log fluctuations) was not checked.

## Verdicts

- Q1: not found as stated. Neighbouring statements found: items 1-6 above (frequency-domain Mott law and its rigorous bound; log-time from resonances in a central-site model and in a driven insulator).
- Q2: not found after the searches listed (one targeted search plus the Kuiper-series search; Kuiper/range appears only in probability literature).
- Q3: not found; neighbouring statements: Simon 1990 (commutator, no ballistic motion), Combes-Thomas, eigenfunction correlators under localisation assumptions.
- Q4: found (Somoza-Ortuno-Prior PRL 99, 116602; Prior et al. arXiv:0906.4188; Somoza-Le Doussal-Ortuno arXiv:1501.03612; Mu-Gong-Lemarie arXiv:2306.08272). Conditions as above; whether the sqrt(d) infinite-disorder-first law survives at fixed disorder is not settled by these.

## Queries run
1 Anderson strong disorder time-dependent transition probability log growth resonant pairs; 2 Somoza Ortuno Prior universal distribution TW; 3 Medina Kardar directed polymer; 4-7 fetches of arXiv 1501.03612, 2306.08272, 1704.07390, 2504.17010; 8 fetch 0906.4188; 9 Medina Kardar PRB 46 9984; 10 log light cone single-particle Anderson; 11 Brownian bridge range Kuiper Anderson; 12 Ivanov Skvortsov Ostrovsky Fominov Mott hybridization; 13 Klein Lenoble Mueller; 14 eigenfunction correlator 1/d commutator; 15 Simon absence of ballistic motion; 16 Tikhonov Mirlin resonant pairs time-dependent; 17 Kirsch Lenoble Pastur; 18 Cuevas Kravtsov resonances; 19 strong disorder perturbation polynomial in log t; 20 Gor'kov Dorokhov Prigara Berezinskii; 21 Kuiper series with localisation; 22 Anderson spreading tails log t Lieb-Robinson; 23-24 fetches of 2211.11480, 1701.02744.
Not searched: Altshuler-Kravtsov specifically, Combes-Thomas text, Schur-complement/Feshbach hopping bounds, Mott pair statistics in 2D beyond the above, return-probability literature beyond snippets.
