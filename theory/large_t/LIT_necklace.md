# Necklace states and the sqrt(d) time scale: literature check (2026-12-04)

Source: one Sonnet subagent, web search and fetched pages only (scholarly tools unavailable). No original 1979/1987 paper was read in full. Status of each item is given.

## Why this was checked
Owner's reading (mine, not a project result): the proved strong-disorder law log T ∝ sqrt(d) for the disorder-averaged, time-averaged population (REPORT5, REPORT7) is the time-domain face of rare chains of near-resonant sites. Pendry's necklace states are the known static analogue.

## Findings
1. J. B. Pendry, "Quasi-extended electron states in strongly disordered systems", J. Phys. C 20(5), 733–742 (1987), doi:10.1088/0022-3719/20/5/009. Abstract only (via an index record): transport is dominated by "a new sort of band of states, delocalised over a necklace of square root L sites spaced evenly across the material"; intuitive arguments for strongly localised systems in any dimension, rigorous results in 1D. A secondary source (Ghulinyan, arXiv:cond-mat/0701546, full text read by the agent) attributes to Pendry and to Tartakovskii et al., Sov. Phys. Semicond. 21, 370 (1987) (reference-list entry only) that the number of resonances scales as L^{1/2} and the probability of occurrence as exp(−L^{1/2}). No time-domain statement found. The decay law of average against typical transmission was not seen.
2. Lifshits–Kirpichenkov, Zh. Eksp. Teor. Fiz. 77, 989 (1979) [Sov. Phys. JETP 50, 499]; Azbel, Solid State Commun. 45, 527 (1983); Azbel–Soven, PRB 27, 831 (1983); Azbel, PRB 28, 4106 (1983). Citations from reference lists only; content not retrieved.
3. Bertolotti, Gottardo, Wiersma, Ghulinyan, Pavesi, PRL 94, 113903 (2005), abstract only: necklace states show "a characteristic multiresonance time response and relatively fast decay time". Sebbah, Hu, Klosner, Genack, arXiv:cond-mat/0602393 (journal reference PRL 96, 183902 (2006) not confirmed from a primary source), full preprint read: no scaling of time with L.
4. Klein–Lenoble–Müller, Ann. Math. 166, 549–577 (2007), arXiv:math-ph/0508007, abstract only: ac-conductivity ≤ C ν² (log 1/ν)^{d+2} with the Fermi energy in the localisation regime (upper bound; one log power above Mott's formula). arXiv:2211.11480 ("Tracking locality in time evolution of disordered systems"), search summary only: correlation growth begins at log t ∝ d.
5. No result found of the form "averaged tail at distance r is established at time exp(c sqrt(r))", and no Ornstein–Zernike/renewal-type sharp asymptotics for averaged Green-function quantities of the Anderson model at large disorder. A few queries only: not proof of absence.

## What to take from it
- Confirmed (abstract level): sqrt(L) resonances in the necklaces that dominate average transport in 1D.
- Not found: a time-domain law with log T ∝ sqrt(distance). The project's law appears to be new on this evidence, with the caveat in item 5.
- Open comparison: Pendry's necklaces have about sqrt(L) resonances spaced evenly; the project's bridge ensemble has every site on the path within a random logarithmic height of resonance, and sqrt(d) is the range of the height bridge. Whether these are the same mechanism has not been worked out.
