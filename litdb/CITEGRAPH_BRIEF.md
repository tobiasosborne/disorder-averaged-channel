# Citation-graph triage brief

The database (`methods.jsonl`; ids and names in `EXISTING.txt`) catalogues METHODS for computing
disorder-averaged, real-time (or directly time-relevant) quantities of quantum systems with static
disorder — rho(t) = E[e^{-itH} rho e^{itH}] and observables of it — plus rigorous results that bound
or characterise such quantities. A recall test showed it misses papers. A mechanical harvest found
works that cite >= 3 references of the database; your chunk file lists ~250 of them, one JSON per
line: {oid, hits, year, title, authors, venue, doi, abstract}. Titles/abstracts come from OpenAlex.

Classify EVERY candidate into exactly one class:
  NEW-METHOD   a method/technique/representation for averaged dynamics (or a rigorous / quantitative
               result about averaged time evolution: bound, limit theorem, error estimate, exact
               solution) whose core idea is NOT represented by any entry in EXISTING.txt
  EXTRA-REF    on-topic, but its core idea IS an existing entry: give that entry id (it will be added
               there as an additional reference). Use this also for significant applications /
               benchmarks of an existing method to averaged dynamics.
  OFF-TOPIC    spectral-only results, ground-state physics, experiments without a computational
               method, theses/reviews with no distinct method, many-body phenomenology with no
               averaged-dynamics method, time-dependent (non-static) noise only, unrelated.
Be strict about NEW-METHOD (the bar is "a specialist would want this listed as its own method or
result"), and generous about EXTRA-REF. Judge from title + abstract; do not web-search (no budget),
except that you MAY fetch an arXiv abstract page for at most 10 candidates whose abstract is
missing and whose title looks important.

Output: write `raw2/CG<k>_citegraph.json`:
 {"sector": "CG<k> citation-graph harvest",
  "entries": [ ...full entries per SCHEMA.md for each NEW-METHOD (read SCHEMA.md first; refs must
               carry the candidate's doi/title/authors/year with "verified": true and a note
               "seen in OpenAlex harvest"; summary may rest on the abstract — say so) ... ],
  "extra_refs": [ {"entry_id": "...", "authors": "...", "title": "...", "venue": "...", "year": ..,
                   "doi": "...", "why": "one line"} ... ],
  "frontier": [],
  "triage_stats": {"n_candidates": .., "n_new_method": .., "n_extra_ref": .., "n_off_topic": ..}}
New entry ids must start with "cg<k>-". Never invent bibliographic data: copy from the chunk.
Reply with the triage stats and the NEW-METHOD list (one line each: title, why it is new).
