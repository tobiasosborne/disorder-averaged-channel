# Coverage audit brief

We have a literature database of methods for computing disorder-averaged time-domain quantities, and a
benchmark in which a set of calculations (M01–M22, listed in `../bench/METHODS_TRIED.md`) each attacked
ONE concrete problem: the disorder-averaged escape probability from a box for a single particle in
the 2D Anderson tight-binding model (iid uniform on-site disorder, discrete lattice Z^2, static
disorder, real time, t from short to infinite).

The project owner wants to be able to say: "every approach in the database was either tried on the
benchmark, or cannot apply to it for a stated structural reason". Your job: classify every database
entry in the files assigned to you. Be a sceptical auditor, not a cheerleader: if the core idea of an
entry could be adapted to compute, approximate or bound the benchmark quantity and no M-worker covers
that core idea, say so (`untried-applicable`). False "tried" or "not-applicable" verdicts defeat the
purpose.

For every entry (use its `id` exactly) output one object:

  {"id": "...",
   "status": one of
       "tried"               — an M-worker implemented this method or a method with the same core idea
       "partly-tried"        — a worker covers a close relative, but a distinct ingredient of this entry
                               that could change the outcome was not tried (say which)
       "untried-applicable"  — could be adapted to the benchmark problem; nobody tried it
       "not-applicable"      — cannot apply, for a concrete structural reason (e.g. requires
                               interactions / many-body; 1D-only transfer-matrix or integrability
                               structure; continuum smooth potentials with a semiclassical parameter;
                               time-dependent (non-static) noise; mean-field random matrices only;
                               needs fault-tolerant quantum hardware; is an experiment)
       "context"             — not a computational method at all: a theorem, limit statement,
                               phenomenon, review or benchmark dataset that supplies knowledge but
                               nothing to run (if it supplies a usable BOUND or formula for our
                               quantity that nobody evaluated, use untried-applicable instead)
   "by": ["M06", ...]        — workers covering it (empty unless tried / partly-tried)
   "reason": "one or two sentences: why this status; for partly-tried/untried-applicable, a one-line
              sketch of what a calculation would be and whether you expect it to matter"
   "priority": "high" | "medium" | "low"   — only for partly-tried / untried-applicable: how likely is
              it that trying this would change the picture of what is computable with error control}

Write the result as JSON: {"files": [...], "coverage": [ ...one object per entry... ]} to the output
path given in your task. Every entry of your files must appear exactly once. Then reply with: counts
per status, and the list of high-priority untried / partly-tried ids with one line each.
No web searching is needed; judge from the entry text and METHODS_TRIED.md.
