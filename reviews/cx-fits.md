# cx-fits

## Verdict

Verdict table row 6 of REVIEW37 (line 14): "6. Benchmark fit | **CORRECT as NUMERICS** | The reported tables and upper-intercept computations reproduce as deterministic floating point without certificate." Section "Gaussian check, numerics and provenance", the rerun paragraph (line 106): "at d=1000 the fitted physical-log-time shifts are 3.517560 and 3.402759; the highest-order upper intercept is 0.738522753 ... These decimal evaluations and the in-sample fit are deterministic floating point without certificate ... The grid entries come from archived cf-profile data, and the recalculation uses the midpoint of the cr-scale enclosure. The implied lower intercepts are residuals within a fitted model." No accepted statement: status numerics.

## Repairs

None required. The node records every number as deterministic floating point without certificate; it has no proof environment.

## Gaps

- The fit b = 3.40441 is in-sample (REVIEW37 line 106).
- The values 1.233, 0.616, 0.674 are residuals within a fitted model, not measurements of a lower-wall intercept.
- The Fine Abel grid values are the archived data of cf-profile, not new computations of this node; s_h is the midpoint of the cr-scale enclosure.
- The numbers are at distances d <= 1000, far below the sufficient distances of cx-onset; they say nothing about the limit d -> infinity.

## Checked

The referee reran theory/large_t/scratch37/check.py with one thread (OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3), output in review37_scratch/author-rerun.txt: the rational frame check passed; the six fine-grid entries, all inverse shifts and the three intercepts reproduce; at d = 1000 the fitted shifts are 3.517560 and 3.402759; the highest-order upper intercept is 0.738522753; the revised triple-log endpoints both print as 25.312717615 and the old lower bound as 2.15728197142e23 (recorded in cx-onset). All deterministic floating point without certificate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
