<h1 align="center">The disorder-averaged channel on the square lattice</h1>

<p align="center"><em>A particle in a random potential, averaged over the potential: how far it gets, and how slowly.</em></p>

<p align="center">
  <a href="paper/paper.pdf"><b>The paper</b></a> &nbsp;·&nbsp;
  <a href="summary/summary.pdf"><b>The summary</b></a> &nbsp;·&nbsp;
  <a href="dag.md"><b>The graph of results</b></a> &nbsp;·&nbsp;
  <a href="dictionary.pdf"><b>The dictionary</b></a> &nbsp;·&nbsp;
  <a href="paper/LEDGER.md"><b>The ledger</b></a>
</p>

<p align="center"><a href="paper/paper.pdf"><img src="design/readme/results.png" width="880" alt="Three pages of the paper's Results division: the statements on confinement, the time law, the bridge-range law, the spatial rate and the rate as a function of time, with two figures."></a></p>

A particle hops on the square lattice ℤ² with amplitude J in a random potential,
H = −JA + σ·diag(v), where A is the adjacency matrix and the v<sub>x</sub> are independent standard
Gaussian variables. It starts at the origin. For one potential its evolution is unitary; averaged
over the potential it is a quantum channel, Φ<sub>t</sub>(ρ) = E[e<sup>−itH</sup> ρ e<sup>itH</sup>].
This repository holds what two days of work, 4 and 5 December 2026, established about that channel:
508 results, each with its statement, its proof where there is one, and a mark that says how far
it has been checked. The work began from the stochastic-integral representation of
Kurečić and Osborne ([arXiv:1809.04341](https://arxiv.org/abs/1809.04341)).

Every proof was written by one AI model and accepted by a different one acting as referee.

## The results

The observable is the *escape probability* P<sub>R</sub>(t): the averaged probability of finding the
particle outside the square of radius R centred at the origin. Q<sub>d</sub> is the same for the
half-plane at distance d. A bar is the average over the time window [0, T], and the *plateau* is
its limit as T → ∞. Throughout, h = J/σ (small h is strong disorder), ℓ = log(1/h),
M = 1/√(2π) and d = R + 1.

| | Applies | Says |
|---|---|---|
| **The plateau** | h → 0, d fixed | At every disorder the window average of P<sub>R</sub> converges to a plateau. At strong disorder P<sub>d−1</sub>(∞) = 4·C<sub>d</sub>·h<sup>d</sup>·ℓ<sup>d−1</sup>·[1 + O<sub>d</sub>(ℓ<sup>−1/4</sup>)], with C<sub>d</sub> an explicit finite sum: C₄ = 0.379607, C₁₁ = 1.447370. |
| **Confinement** | σ/J ≥ 11.85 | sup<sub>t</sub> P<sub>R</sub>(t) ≤ 𝒰·ν<sup>d/2</sup> with explicit numbers 𝒰 and ν < 1, on the lattice and on every finite patch. The certificate is a finite computation in exact arithmetic. |
| **The time law at fixed distance** | h → 0; d and τ fixed | Let τ = log(JT)/ℓ. The fraction of the plateau reached in the window T tends to V<sub>d</sub>(τ)/V<sub>d</sub>(∞), a ratio of two volumes and an explicit piecewise polynomial in τ. At distance two the window-averaged escape is asymptotic to (4/√3)·h²·log min{JT, 1/h}. |
| **The bridge-range law** | h ≤ exp(−e<sup>10000</sup>), 2 ≤ d ≤ ℓ<sup>1/1000</sup> | The half-plane plateau and its window averages agree with explicit expressions up to an error ℓ<sup>−1/20</sup> relative to the explicit plateau. As d → ∞ in this range the fraction reached at log(JT) = ξ·ℓ·√d tends to F(√3·ξ/2), where F is the distribution function of the range of a Brownian bridge; half of the plateau is reached at ξ ≈ 1.413. |
| **The spatial rate at fixed disorder** | h ≤ exp(−e<sup>10000</sup>), d → ∞ | The lower and upper limits of −d<sup>−1</sup>·log Q<sub>d</sub>(∞) lie between −log(4Mhℓ) − 20·log ℓ/(m + 2) and −log(4Mhℓ) + 10·ℓ<sup>−1/4</sup>, where m = ⌊ℓ<sup>1/8</sup>⌋. That the two limits agree is not proved. |
| **The rate as a function of time** | 0 < u ≤ τ ≤ v, and ℓ ≥ exp[(100B)<sup>1000</sup>] with B = 20 + 2v + 2/u | For the window JT = d·h<sup>−τ</sup> the same two limits lie within ℓ<sup>−1/64</sup> of −log(4Mhℓ) + κ(τ). Here κ(τ) > 0 is minus the logarithm of the top eigenvalue of an explicit integral kernel; κ(τ) = log(π/τ) for τ ≤ 1, and κ decreases as τ grows. |
| **Bounds at every disorder** | every J, σ > 0 | The expected interference between the parts of the spectrum below and above a fixed energy, in the window average of a real projection, is at most (w/2T)·[2 + log(T/w)] for T ≥ w = M/σ. The plateau at a single site at distance d is O<sub>h</sub>(1/d). The averaged spatial tail of a Fermi projection beyond distance r is at most a constant over r. The entropy of the averaged state is at most 2·log(3 + 2J\|t\|) + 2√2. |

The thresholds exp(−e<sup>10000</sup>) and the constants are what the proofs give, with no attempt
to make them sharp. The exact statements, with the results that prove each, are in the division
“Results” of the paper.

A third campaign of reports, on 4 and 5 December, added the following. Each is a headline of the
paper's division “Results of the third campaign”.

| | Applies | Says |
|---|---|---|
| **Convergence in time** | every J, σ > 0 | The escape probability converges as t → ∞ without a time average. A rate is proved only in the certified range. |
| **The certified range, and the benchmark** | σ/J ≥ 11.249903; σ/J = 2.309, R = 10 | Confinement holds from 11.249903 on; the same scalar criterion, with one weight for every edge, provably cannot reach σ/J = 10.1. At the benchmark the plateau lies in [7.376·10⁻¹³, 0.999889596108], and the curve P<sub>10</sub>(t) is enclosed to within 0.01 for Jt ≤ 4.629085 and to within 0.245 for Jt ≤ 6, by a certificate that the referee replayed and reproduced with an independent program (exact fractions and integer square roots). |
| **The Abel rate** | every h; ℓ ≥ 1024 | The half-plane population averaged over an exponential clock has a spatial rate at every disorder. For ℓ ≥ 1024 the lower and upper rates of the plateau lie in one interval of width less than 20492·log ℓ/ℓ, and for ℓ ≥ 10⁷ less than 232·log ℓ/ℓ. That they agree is reduced, for ℓ ≥ 10⁷, to one joining estimate with any loss e<sup>−Cn^α</sup>, α < 1; it is proved across one bond, and across a full cut only with a loss linear in n, which is not enough. |
| **A proportional distance** | d ≤ ℓ/100 | The bridge-range law holds through d ≤ ℓ/100, with the plateau asymptotic to √(3π/8)·(2MhK₀(h²))<sup>d</sup>/(ℓd²). |
| **The chain at fixed disorder** | ℤ, every h > 0 | The rate exists, Q<sub>d</sub>(∞) ~ 𝔠<sub>h</sub>·β<sup>d−1</sup>·d<sup>−2</sup>, and log(JT<sub>f</sub>(d))/(s<sub>h</sub>√d) tends to the quantile of the range of a Brownian bridge: the bridge-range law at fixed disorder. Read by two referees and a third report on the transcribed steps. A rate of convergence is proved (d<sup>−1/20000</sup> for the plateau and the clock-averaged profile, (log d)<sup>−1/4</sup> for the profile itself), but only beyond an explicit onset far larger than any computable distance; at the benchmark 1.308636 < s<sub>h</sub> < 1.308644 is certified. Computed clock-averaged fractions (floating point, no certificate) are far from the limits 0.022 and 0.5 even at d = 1000: 0.065 and 0.615. |
| **Strips** | every width, every h > 0 | The rate exists; log(JT<sub>f</sub>(d)) is at most of order √(d·log d). The matching lower bound is reduced to hypotheses that are not proved. |
| **The channel in diamond norm** | h ≤ 2⁻⁶⁴ | The plateau is within o(h) of a mixture of the measurement of position (probability 1 − 4√π·h) and of four bond pinchings (√π·h each). |
| **Capacities** | σ/J ≥ 11.85; h ≤ 2⁻⁶⁴ | The quantum capacity on finitely many input sites tends to zero and is zero at the plateau; with two-way classical communication it is positive at every finite time, at every disorder, and tends to zero for σ/J ≥ 11.85. Whether the unassisted capacity vanishes at a finite time is open; for two neighbouring sites, whether the channel is antidegradable from a finite time on is equivalent to one inequality that is not proved. |
| **Several particles** | strong disorder | The first hop sees the interaction only through the change of energy. |
| **Every dimension** | ℤ<sup>D</sup>, D ≥ 3 | Convergence in time, confinement (on ℤ³ for σ/J ≥ 26.644219, resting on a published bound read only in its abstract), and the bridge-range law for 2 ≤ d ≤ ℓ<sup>1/(1000D)</sup> and through d ≤ ℓ/(1000·H₀²), H₀ = 100(2D + 1), with the same limit profile as on the plane. Read by two referees. Nothing is proved about the profile at a fixed disorder in dimension two or more. |

A fourth campaign, on 5 December, returned to open problems of the third and asked how the averaged
evolution can be stored and computed without sampling, and what it does to Fourier modes and to
smeared states. Each row is a headline of the paper's section “The fourth campaign”.

| | Applies | Says |
|---|---|---|
| **Strips and the chain** | every width W ≥ 2, every h > 0; ℤ | On strips log log(JT<sub>f</sub>(d))/log d → 1/2. On the chain the bridge-range profile holds for ordinary windows with error 30·(d−1)<sup>−1/20000</sup> beyond an explicit distance. |
| **The certified curve** | σ/J = 2.309, R = 10 | 0 ≤ P<sub>10</sub>(t) ≤ 0.009961368 for J\|t\| ≤ 4.700; a certificate that uses only shell masses, conservation, absolute bounds on currents and the moment budget, and doubles a bound for one coordinate, cannot give a ceiling below 0.014545770 at J\|t\| = 6 from the exact shell masses at J\|t\| = 17/8. |
| **The exterior as a past** | every real field, clock rate λ > 0 | The exterior Green function at a complex energy is enclosed by nested operator balls whatever the field outside. This gives an exact sample of the landing site on the infinite lattice after finitely many queries. At clock rate zero no algorithm reading finitely many values of an already drawn field reproduces the plateau weight of a finite set whose mean weight is positive. |
| **Memory and tensor networks** | every J, σ | The averaged evolution is a unitary evolution with one conserved Gaussian coordinate per site, with explicit product and frame structure; the truncations that were run have no certified error and showed no advantage over sampling. |
| **Fourier modes** | every J, σ; numbers at σ/J = 2.309 | The mean evolution is multiplication by g<sub>t</sub>(k), and \|g<sub>t</sub>(k)\|² is the weight left at the incoming momentum: below 0.01 for all k on 71/32 ≤ J\|t\| ≤ 27/8, and decaying exponentially, uniformly in k, for σ/J > 4√(π/2) ≈ 5.0133. The contrast of a density wave is the Fourier transform of a probability measure of gaps; its time averages converge at every disorder. |
| **Smeared launches** | every J, σ | The averaged energy distribution of any launch vector has variance Var<sub>ψ</sub>(H₀) + σ²: smearing does not make a launch narrow in energy. For every unit vector and every compact detector the averaged expectation converges without a time average. |

A selection of the three most significant results and three conjectures, with what was found in the
literature for each, is in [`HIGHLIGHTS.md`](HIGHLIGHTS.md).

**What is not achieved.** The project's target is the whole curve t ↦ P<sub>R</sub>(t) at
σ = 2.309·J, R = 10 to within 0.01, with a proof ([`NORTH_STAR.md`](NORTH_STAR.md)). At that point
the proved interval for the plateau is [7.376·10⁻¹³, 0.999889596108], and the curve is enclosed to
within 0.01 only for Jt ≤ 4.700; sampled values of the plateau on finite patches are 0.33 to
0.42. On the lattice the time law and the bridge-range law are proved only at disorder far beyond
anything that can be simulated, and the sampled data at σ/J ≤ 24 do not show the bridge-range law
on the windows tested. Whether the scale √d survives at fixed disorder is proved on the chain and
open on the lattice. The paper lists fourteen open problems and fourteen routes that were closed.

**What is checked.** Of the 508 results, 412 were accepted by a referee model different from the author model (for 37 of them a constant, an identity or a certificate was also reproduced by an exact or closed-form computation, for some of them by the referee running the author's program again); none is a draft, 18 are conjectures, 35 are open problems or lists of them, 26 are numerics (sampled or floating point, never a certificate) and 17 are inputs from the literature. No refereed result
depends, directly or through other results, on an unrefereed one. The results were
transcribed into one notation, and each transcription was compared with its source by a second agent;
the audits corrected 32 passages that differed from their sources in the mathematics, most of them statements
that said more than the source (each is listed in `consolidation/audit/`). Steps that a transcriber had supplied, or that an audit could not settle, were sent to a
referee as separate tasks; one of these reports found two auxiliary statements of the chain results
false as written, and they were corrected ([`consolidation/STATUS_CHANGES.md`](consolidation/STATUS_CHANGES.md)).
Several of the literature inputs were not checked against their sources; each says how far it was checked.

**What is new.** The project's literature searches, made on one day and mostly at the level of
abstracts, did not find the plateau law with its coefficient, the polynomial law in log T, or the
Brownian-bridge range in this setting. That is a search outcome and not a proof of absence; the
division “Related work” of the paper says what was searched and at what level each reference was
read.

## Four ways in

<table>
<tr>
<td width="50%" valign="top">
<a href="paper/paper.pdf"><img src="design/readme/paper.png" alt="Three pages of the paper: the title page, the opening of a division with the graph of its results, a result with its structured proof."></a>
<p><b><a href="paper/paper.pdf">The paper</a></b><br>2320 pages: introduction, the headline statements of the first edition and of the third and fourth campaigns, related work, how the results fit together, the notation, then all 508 results with their proofs in numbered steps, the open problems and the sources. Every result carries a mark for its status.</p>
</td>
<td width="50%" valign="top">
<a href="summary/summary.pdf"><img src="design/readme/summary.png" alt="Three pages of the summary."></a>
<p><b><a href="summary/summary.pdf">The summary</a></b><br>Seven pages for a reader new to the project: the main results at a glance, what is not achieved, how sure we are, and the picture behind the time law.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="dag.md"><img src="design/readme/graph.png" alt="Two division openers of the paper, each with the diagram of which result uses which, and the page on how the volume was made."></a>
<p><b><a href="dag.md">The graph of results</a></b><br>One row per result: its statement in a line, what its proof uses, its status, its source report and what the referee said. <code>tools/dag.py check</code> verifies the table against the files, and the paper's diagrams are drawn from it.</p>
</td>
<td width="50%" valign="top">
<a href="dictionary.pdf"><img src="design/readme/dictionary.png" alt="Three pages of the dictionary."></a>
<p><b><a href="dictionary.pdf">The dictionary</a></b><br>The shared notation, each symbol with one meaning, and the meaning of each status word. The results use it without restating it.</p>
</td>
</tr>
</table>

The paper is typeset from the result files in [`nodes/`](nodes/), unchanged, by
[`paper/build.sh`](paper/build.sh). Two of its three figures are computed without disorder by
[`tools/figdata.py`](tools/figdata.py); the third shows sampled data and says so.

## In this repository

| Path | What it is |
|---|---|
| [`paper/`](paper/) | The paper: `paper.pdf`, its LuaLaTeX sources, and [`LEDGER.md`](paper/LEDGER.md), which lists every assertion of the prose with the results that support it. |
| [`nodes/`](nodes/), [`dag.md`](dag.md) | One file per result, with its proof, and the table of results with what each depends on. |
| [`dictionary.tex`](dictionary.tex) | Every definition and notation, each stated once. |
| [`reviews/`](reviews/) | What the referee said about each result. |
| [Campaign 6 handoff](docs/handoff.md) | Recovered magnetic-channel drafts, partial internal checks and open questions. All Campaign 6 claims remain unrefereed. |
| [`theory/large_t/`](theory/large_t/) | The source reports (`REPORT*.md`) and their referee reports (`REVIEW*.md`), unchanged, with the scripts of their checks and the literature notes (`LIT_*.md`). Where a result file and its source differ, the source is authoritative. |
| [`consolidation/`](consolidation/) | How the record was made: the translation of each report's notation, the transcription audits, the comparison of the prose with the results, the log of changes of status. |
| [`summary/`](summary/) | The short summary, `summary.pdf`. |
| [`film/`](film/) | A film of 86 seconds, with sound: the averaged probability in one, two and three dimensions, computed from sampled potentials. It shows what the samples did and proves nothing. [`film/film.mp4`](film/film.mp4); see [`film/README.md`](film/README.md). |
| [`bench/`](bench/), [`litdb/`](litdb/) | The first phase: a benchmark of 29 known methods on the escape probability (uniform potential) and a database of methods from the literature. See [`FIRST_PHASE.md`](FIRST_PHASE.md). |
| [`sessions/`](sessions/) | The manuscripts, code and data of the working session that preceded the reports. |
| [`NORTH_STAR.md`](NORTH_STAR.md), [`CLAUDE.md`](CLAUDE.md) | The target, and the rules by which the work was organised. |

Not in the repository, for size or copyright: the PDFs of papers in `refs/` (indexed in
[`refs/README.md`](refs/README.md)), raw arrays (`*.npz`, `theory/large_t/exp1/raw/*.bin`), the
cache of the citation-graph harvest, and the Python environments. The scripts that produced the
arrays are beside where they were.

## Building and checking

You need Python 3, LuaLaTeX with `latexmk`, and pdfLaTeX. The fonts are in `paper/fonts/`.

    tools/dag.py check && tools/dag.py emit   # the graph against the files; order, diagrams, counts
    paper/build.sh                            # paper/paper.pdf
    tools/ledger.py                           # paper/LEDGER.md from paper/ledger/
    pdflatex dictionary.tex                   # dictionary.pdf
    (cd summary && pdflatex summary.tex)      # summary/summary.pdf

`tools/dag.py check` verifies identifiers, dependencies, cycles, files and statuses, and
`tools/dag.py emit` writes [`consolidation/CLOSURE.md`](consolidation/CLOSURE.md), the list of
refereed results that rest on an unrefereed one (it is empty). These checks concern the record's
consistency. They do not check any mathematics.

## Who did what

The reports were written by `gpt-6.2-astra` and refereed by `gpt-6.2-sol`. The result files were
transcribed, audited and compared with the prose by Claude Sonnet agents under written briefs
(`consolidation/*_BRIEF.md`). Claude (Fable 5.2) directed the work and wrote the paper's prose,
the summary and the dictionary. The project's owner set the question and the standards.

## Licence

[GNU Affero General Public License, version 3](LICENSE). The fonts in `paper/fonts/` are under
the SIL Open Font License; their licences are in `paper/fonts/licenses/`.
