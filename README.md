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
This repository holds what one day of work, 4 December 2026, established about that channel:
132 results, each with its statement, its proof where there is one, and a mark that says how far
it has been checked. The work began from the stochastic-integral representation of
Kurečić and Osborne ([arXiv:1809.04341](https://arxiv.org/abs/1809.04341)).

**No human mathematician has checked any proof here.** Every proof was written by one AI model and
accepted by a different one acting as referee. Read the results as carefully refereed claims, not
as theorems of the literature.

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

**What is not achieved.** The project's target is the whole curve t ↦ P<sub>R</sub>(t) at
σ = 2.309·J, R = 10 to within 0.01, with a proof ([`NORTH_STAR.md`](NORTH_STAR.md)). At that point
the proved interval for the plateau is [1.10·10⁻¹⁵, 0.99999750]; sampled values on finite patches
are 0.33 to 0.42. The time law and the bridge-range law are proved only at disorder far beyond
anything that can be simulated, and the sampled data at σ/J ≤ 6 do not show the bridge-range law.
Whether the scale √d survives at fixed disorder is open. The paper lists nine open problems and
seven routes that were closed.

**What is checked.** Of the 132 results, 91 were accepted by the referee model, with every
repair it required applied; for 6 of these an identity or a constant was also reproduced by exact
or closed-form computation. The other 41 are 15 drafts, 7 conjectures, 1 open target, 8 sets of
sampled numerical evidence and 10 statements taken from the literature. No refereed result
depends, directly or through other results, on an unrefereed one. The results were then
transcribed into one notation, each transcription was compared with its source by a second agent
(which corrected nine errors that changed the mathematics, none in a headline formula, threshold or
number), and every sentence of the paper's prose was compared with the results it cites. Several
of the literature inputs were not checked against their sources; each says how far it was checked.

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
<p><b><a href="paper/paper.pdf">The paper</a></b><br>505 pages: introduction, the seven headline statements, related work, how the results fit together, the notation, then all 132 results with their proofs in numbered steps, the open problems and the sources. Every result carries a mark for its status.</p>
</td>
<td width="50%" valign="top">
<a href="summary/summary.pdf"><img src="design/readme/summary.png" alt="Three pages of the summary."></a>
<p><b><a href="summary/summary.pdf">The summary</a></b><br>Four pages for a reader new to the project: the main results at a glance, what is not achieved, how sure we are, and the picture behind the time law.</p>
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
| [`theory/large_t/`](theory/large_t/) | The eleven source reports (`REPORT*.md`) and their referee reports (`REVIEW*.md`), unchanged, with the scripts of their checks and the literature notes (`LIT_*.md`). Where a result file and its source differ, the source is authoritative. |
| [`consolidation/`](consolidation/) | How the record was made: the translation of each report's notation, the transcription audits, the comparison of the prose with the results, the log of changes of status. |
| [`summary/`](summary/) | The short summary, `summary.pdf`. |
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
