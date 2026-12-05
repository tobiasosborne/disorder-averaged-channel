# BRIEF 40: the stochastic-integral series: the four unsettled claims about the interpolation family

Read `COMMON4.md` first. Report: `theory/large_t/REPORT40.md`; scratch: `theory/large_t/scratch40/`.

## State (nodes `x-pl-ko`, `x-pl-ko-open`, `o-*`, `in-ko`, `x-ch-*`; REPORT24, REVIEW24, REVIEW_D2;
## the paper of Kurečić and Osborne, arXiv:1809.04341, a copy of which may be in `refs/`)
`x-pl-ko-open` is the only draft in the record. It holds four claims from the first working session about the
interpolation family 𝓕(μ, t) of the stochastic-integral series, which the referee of REVIEW_D2 found not
established as stated; the qualified versions that were proved are in `x-pl-ko`. Later, REPORT24 (`o-*`)
proved four limits of the family, a truncation bound (`o-truncation`) and a walk representation (`o-walk`),
and listed what stayed open (`o-open`).

The four claims (statement of `x-pl-ko-open`):
(a) inner region, ν = (1−μ)σ²t² fixed and t → ∞, on a general graph including the infinite lattice:
    𝓕 → E_V[Π_V e^{−ν(1−Π_V)}], Π_V(x,y) = Σ_n |ψ_n(x)|²|ψ_n(y)|²;
(b) on ℤ² the static diffusion constant of the outer (large κ) solution has no logarithm, the logarithm sits
    in the ω log ω long-time tail; the weak-localisation logarithm belongs to another region;
(c) the plateau formula Π_V = (1 + 𝒦_V)^{−1}, 𝒦_V = lim_{a_0↓0} 𝓜_V(a_0)/a_0, in arbitrary volume;
(d) compensating N bridge modes only rescales the hopping, J → J e^{−b/(π²N)}, for large N, so N of order b
    modes are needed.

## Target
For each of (a) to (d): a proof with explicit hypotheses and constants, or a counterexample, or the corrected
statement with its proof. The aim is that the record has no draft left: each claim ends as a theorem, a
refuted statement with what is true instead, or a precisely stated open problem with the obstruction proved.

Notes:
- (a): on a finite graph with simple spectrum this should be a dephasing computation; the issues are
  degenerate spectra (Gaussian disorder: almost surely simple on a finite graph; prove it or cite), uniformity
  in the volume, and the infinite lattice, where Π_V must be defined through spectral measures (pure point
  spectrum is not known at every σ in two dimensions; at σ/J ≥ 11.249903 the record has confinement,
  `z-threshold`). State the theorem in the largest generality that is true: finite graphs at every σ;
  infinite lattice under an explicit hypothesis (for instance that of `p-pointwise`, which proves pointwise
  convergence of the escape at every disorder: read how it avoids assuming pure point spectrum).
- (c): 𝓣_{a_0}, 𝓜_V are defined in `x-pl-ko` (d), (f). The claim is an identity between a resolvent limit and
  the plateau; on a finite graph it is linear algebra; say what happens in infinite volume.
- (d): `o-truncation` gives the proved truncation bound (cutoff of order b(L+L²)/ε). The claim is sharper
  (a pure rescaling of J with N ~ b). Compute the leftover-mode average exactly: the modes n > N of the bridge
  are independent Gaussians with variances ∝ 1/n²; their effect on a hopping event is a characteristic
  function. Is the result a rescaling of J uniformly over paths, or only to leading order, and with what error?
- (b) is a statement in the physics of the outer expansion; turn it into a mathematical statement (about the
  second-order self-energy of the random walk with bond rates 2J²κ/(κ² + (V_x − V_y)²)) and prove or refute
  that one. If it cannot be made a theorem, say exactly what can.
- The user of this project is a co-author of the source paper; be exact about what the paper proves and what
  this project adds, and say at what level you read it.
