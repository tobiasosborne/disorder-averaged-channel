# Literature database — brief and schema for sweep agents

## Project context

Setting: a quantum lattice system with **static (quenched) disorder** whose distribution is known but
whose realisation is not. Given an exactly known initial state rho(0), the best description of the
state at time t is the **disorder-averaged time-evolution channel**

    rho(t) = E[ e^{-itH} rho(0) e^{itH} ] = E_t(rho(0)).

We are building a *ground-truth database of every method in the physics + mathematics literature for
calculating physically observable quantities in the time domain with averaged disorder* — short,
intermediate and long times — with special attention to **methods that come with a bound or estimate
of the error against the exact averaged quantity**. Highest level of rigour is the target.

The database has two later uses: (1) a benchmark list of methods; (2) a **novelty frontier**: when we
have an idea, we will check here whether it already exists. So: breadth and correctness of
attribution matter more than depth. It is fine for a method to be recorded just by name with its
canonical references, as long as the description is precise enough to recognise it. Record also
*negative* knowledge: what is explicitly known to be open / not available.

A concrete test problem we care about: 2D Anderson model on Z^2 (H = hopping + iid on-site potential),
particle starts inside a box; compute the disorder-averaged probability to be outside the box at
time t. Keep it in mind for the `relevance_to_escape_problem` field, but the sweep is general
(single-particle AND many-body lattice systems, continuum where the method is the same).

## Your job

You cover ONE sector (given in your prompt, with seed topics). Seeds are a starting point, not the
boundary: actively hunt for methods/papers in your sector that the seeds miss, including recent work
(2015–2026) and the mathematical literature. Use web search, arXiv listings/abs pages, and any
literature tools available to you (e.g. Consensus `search`, Scite `search_literature` /
`verify_papers`; load deferred tools via ToolSearch — WebSearch is a deferred tool). If a tool is
unavailable or needs authorisation, skip it and use the others.

Target: roughly 30–60 method entries for your sector, each with 1–4 canonical references. One entry
per *method / technique / theorem-type result*, not per paper (a paper is a reference attached to an
entry). Do not pad: an entry must be a genuinely distinct method or result type.

## HARD RULE on references

Never invent a reference. For every reference, try to confirm it exists (search hit, arXiv abs page,
DOI, publisher page) and set `"verified": true` only if you actually saw it confirmed in a tool result
during this session, and record the arXiv id and/or DOI/URL you saw. If you are citing from memory and
could not confirm, set `"verified": false`. An honest `false` is fine; a wrong `true` poisons the
database. Classic pre-arXiv papers: verify via DOI/journal page/secondary source where possible.
Do not guess arXiv numbers or DOIs — leave them empty if not seen.

## Output

Write ONE JSON file at the path given in your prompt, of the form

```json
{
  "sector": "S03 — rigorous kinetic and scaling limits",
  "entries": [ { ...entry... }, ... ],
  "frontier": [ { ...frontier item... }, ... ],
  "search_log": ["query or source 1", "query 2", "..."]
}
```

### entry

```json
{
  "id": "s03-linear-boltzmann-weak-coupling-limit",
  "name": "Weak-coupling (van Hove) limit to the linear Boltzmann equation",
  "aliases": ["kinetic limit", "lambda^2 t limit"],
  "family": "kinetic-limits",
  "summary": "3–6 sentences: what the method is, what object it computes, the key idea.",
  "computes": "which disorder-averaged object: one-particle Green's function / density (two-particle) / full channel / transport coefficient / localisation length / bound on dynamics / ...",
  "time_domain": "direct | via-frequency | asymptotic-only | static-only",
  "time_regime": ["short", "intermediate", "long"],
  "disorder_regime": "weak | strong | any | critical",
  "systems": "e.g. single-particle lattice Anderson, d >= 2; continuum; interacting spin chains; random matrices",
  "rigor": "theorem | rigorous-numerics | controlled-expansion | numerical-statistical | uncontrolled-approx | heuristic | experiment",
  "error_control": "Precise statement of what bound / estimate of the error against the exact averaged quantity is available (and from which ref). Write 'none known' if none.",
  "cost": "computational or analytical cost / scaling, if meaningful",
  "limitations": "where it fails or is unproven",
  "refs": [
    {"authors": "L. Erdős, H.-T. Yau", "title": "Linear Boltzmann equation as the weak coupling limit of a random Schrödinger equation", "venue": "Comm. Pure Appl. Math. 53, 667", "year": 2000, "arxiv": "", "doi": "", "url": "", "verified": true, "note": "what this reference contributes"}
  ],
  "relevance_to_escape_problem": "one or two sentences",
  "related_ids": ["ids of related entries in your own file"],
  "keywords": ["..."]
}
```

`family` should be one of: `perturbative-diagrammatic`, `field-theory`, `kinetic-limits`,
`rigorous-localisation`, `rigorous-transport-bounds`, `direct-numerics`, `spectral-numerics`,
`stochastic-numerics-uq`, `open-system-master-equation`, `augmented-space-ancilla`, `tensor-network`,
`cluster-series-expansion`, `effective-medium`, `exactly-solvable`, `random-matrix`,
`semiclassical-wave`, `path-integral`, `strong-disorder-rg`, `many-body-dynamics`,
`quantum-algorithm`, `experiment`, `other` (say what in keywords).

### frontier item (negative knowledge / open problems / state of the art)

```json
{
  "id": "s03-f1",
  "statement": "As of 2025 there is no proof of quantum diffusion for the Anderson model at fixed weak disorder in d >= 3; the best results reach time scales lambda^{-2-kappa}.",
  "status": "open | partially-solved | folklore | disputed",
  "evidence": "which references / reviews say so (must be in some entry's refs or given inline with verified flag)",
  "year_checked": 2026
}
```

Aim for 5–15 frontier items: the sharpest statements you can support about what is NOT known or
where the state of the art currently stops, especially concerning error bounds for time-domain
disorder-averaged quantities.

Before finishing, validate the file: `python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d['entries']), len(d['frontier']))" <path>` and fix any error.

## Final message back (<= 15 lines)

Number of entries / frontier items / verified vs unverified refs; the 5 findings most relevant to
"methods with error bounds for the time-domain disorder-averaged channel"; anything in your sector you
could not cover; and any method you found that belongs to a different sector (name + one reference) so
it is not lost.
