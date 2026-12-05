# Addendum to BRIEF43 and BRIEF44 (2026-12-05): the basis of the site variable

From the project's owner: the Gaussian ancilla of each site is a harmonic oscillator; use its Hermite basis,
or adapt the basis as time passes. What the owner model adds:

- A dwell time τ on a site displaces its ancilla along ONE line of phase space: e^{−iστ v̂}|g⟩ is the coherent
  state of amplitude −iστ (v̂ = a + a†, standard Gaussian density). In the fixed Hermite (number) basis its
  weight is Poisson with mean (στ)², so a fixed Hermite basis needs of order (στ)² levels. The family
  {e^{−iστ v̂}|g⟩ : 0 ≤ τ ≤ t} spans only about c·σt effective dimensions (one per unit of στ; overlap
  exp(−σ²(τ−τ')²/2)). An adapted basis is the difference between quadratic and linear cost in the dwell time.
- Candidates to analyse (BRIEF43, target 2) and to measure (BRIEF44, item 4):
  (a) the conserved-variable basis: v̂ is conserved, the amplitude is a function of v that is band-limited at
      frequency ≤ στ times the Gaussian; a uniform (sinc) grid on |v| ≤ V with spacing π/(σ τ_max) needs
      2Vσ τ_max/π points (Gauss–Hermite nodes need ~(στ)²/2, like the Hermite basis);
  (b) an optimal local basis: the leading eigenvectors of the reduced state of the ancilla at each site,
      updated in time (as in local-basis optimisation for phonon modes); sites far from the launch need one
      or two states; report the spectrum of the one-site reduced state against distance and time;
  (c) a displaced or squeezed Hermite frame that follows the mean dwell time of the site;
  (d) at a fixed Abel width η the frequency in v is capped at about σ/η: say what local dimension that gives.
- For each: the truncation error as a theorem (BRIEF43) and the measured dimension for error 10^{-3} at
  σ/J = 2.309 against distance from the launch site, time and η (BRIEF44).
