# Brief for inventory agents (pass 1 of the consolidation)

Project root: /home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457

The project studies the disorder-averaged time evolution of a particle on the square lattice
(Anderson model, Gaussian disorder). Research reports (`theory/large_t/REPORTn.md`) were written by
one AI model and refereed by another (`theory/large_t/REVIEWn.md`). We are now consolidating them
into a database of results: one file per result ("node") with statement and proof, a dependency
graph, a single dictionary of notation, and one canonical report. You do pass 1 for ONE source:
an inventory. You do not rewrite proofs yet. Read your source files completely and carefully.

## Rules
- Write exactly one file: `consolidation/inventory/<prefix>.md` (prefix given in your task). Edit
  nothing else. No web access is needed; do not use it.
- Be faithful. Do not improve, strengthen, or "fix" a statement. If the referee corrected
  something, record both the original and the correction. If something is unclear, say so.
- Never upgrade a status: a conjecture stays a conjecture, a numerical observation stays numerical,
  an unrefereed derivation stays unrefereed.
- Copy constants, exponents and ranges of validity exactly.

## What a node is
A real lemma, theorem, exact formula, bound, obstruction/negative result, conjecture or numerical
finding that stands on its own: something a strong mathematician would state as one numbered
result. Aim for 4 to 10 nodes per report, not one per paragraph and not one per report. Purely
auxiliary steps stay inside the node that uses them. Split a result when its parts have different
status (e.g. proved part / conjectured part) or different hypotheses.

## File format (Markdown)

### 1. Nodes
One block per node:
```
#### <prefix>-<short-name>          (lowercase, hyphens; e.g. s-plateau-law)
- Title: (at most 8 words)
- Kind: theorem | lemma | formula | bound | obstruction | conjecture | numerics | criterion
- Statement: (complete and exact: hypotheses, ranges of the parameters, constants; LaTeX in $...$)
- Source: REPORTn §x.y, equations (a)-(b), lines L1-L2 of the file
- Label in the report: Derived here | Proved input | Conjecture | Numerics | mixed (explain)
- Depends on: (i) other nodes of this file by id; (ii) results of OTHER reports as
  "REPORTk §x (eq)" with one line saying what is used; (iii) literature, by author/theorem
- Referee: verdict from REVIEWn (Correct as written | Correct with a stated repair | Wrong |
  Unproved | not reviewed), with the REVIEWn section and line range; if repair or wrong: the exact
  repair or correction in one or two sentences
- Checks: numerical or exact checks recorded (who, what size, outcome), with file paths
- Proof length: approximate number of lines of the proof in the report
```
### 2. Notation
A table: symbol | meaning in this report | where defined | units convention (physical energy, or
energies in units of sigma) | note if the same symbol means something else elsewhere in the report.
Compare with the provisional global notation below and list every deviation or clash.

### 3. Definitions
Objects that need a dictionary entry (each: name, exact definition, where defined).

### 4. Literature cited
Table: reference as cited | what is used from it | whether the report read it or cites from memory/notes.

### 5. Corrections and caveats
Everything the referee found wrong or repaired, and every caveat the report itself states about
scope (e.g. "isolated chain only", "joint limit only", "not a statement about the benchmark").

### 6. One paragraph
What this report contributes, in plain words, for a physicist who has not read it (at most 120 words).

## Provisional global notation (flag deviations; do not silently translate)
- Lattice Z^2, sites x, y, o (launch site). H = -J A + sigma diag(g) = -J A + V, A adjacency,
  g iid N(0,1), V_x = sigma g_x.
- h = J/sigma; ell = log(sigma/J) = log(1/h); M = 1/sqrt(2 pi); W = M/sigma (density bound in
  physical units); rho = standard Gaussian density.
- t time; a = J t; T length of the averaging window; tau = log(JT)/ell.
- p_t(x) = E|<x|e^{-itH}|o>|^2 (averaged population); bar p_T Cesaro average over [0,T];
  Pi_{xo} = E sum_E |<x|P_E|o>|^2 (plateau; P_E eigenprojections).
- d = ||x - o||_inf or the axial distance; R = d - 1; P_R(t) escape from the sup-norm square of
  radius R; P_R(infinity) its plateau; Q_d half-plane population at distance d.
- C_d, k_d, V_d(tau): strong-disorder coefficient, its prefactor, and the excursion volume;
  F(z): distribution function of the range of a Brownian bridge.
- G(z) = (H - z)^{-1}; eta imaginary part of the energy.
- Benchmark cell: sigma = 2.309 J, R = 10.

## Reply
Reply in at most 250 words: the list of node ids with titles and referee verdicts, and anything
that looked inconsistent between the report and its review. The details go in the file.
