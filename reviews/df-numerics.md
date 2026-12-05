# df-numerics

## Verdict

REVIEW54 section 8, last paragraph before the reproduction record: "Archive the rate-grid sample means, marginal and paired SEs, auxiliary-clock collisions, profile figure, patch comparisons, strong-disorder patch results and measured timings as numerics. The exact-law theorem uses ideal random inputs. Reproducible pseudorandom numbers are realizations." Section 5 steps 1 to 4 and section 6 step 6. Status numerics.

## Repairs

The author's stats.out omitted the paired jackknife for C(p^lambda); the referee supplies it (paired delete-one differences) with values 0 (0), 0.0000156446 (0.0000225781), 0.000601002 (0.000595449), -0.0000464253 (0.001076401) at rates 1, 0.3, 0.1, 0.03, and states these are empirical uncertainties that do not bound unobserved patch errors.

## Gaps

Everything in the node is sampled or floating point: the means are realisations of seeded pseudorandom inputs with finite sample sizes (800, 800, 600, 360 and 16,000), and the strong-disorder plateau column concerns a finite patch. "The small-q observations are compatible with continuity at zero, including with a narrowing peak whose ultimate width is unresolved." No timing number is printed in REPORT54.

## Checked

Replayed by the referee (replay_samples.sh): all 2,560 primary records, each with its independent-field same-age partner and paired square comparison, matched the four raw author CSVs byte for byte (for the slowest rate through index 244, then the ranges 245 to 301 and 302 to 359 of sample_slice.py with the same PRNG stream); the 16,000-row strong-disorder raw file matched byte for byte; recomputing stats.py from the raw CSVs gives all displayed means and SEs (for instance the rate-0.03 axis pi/16 difference -0.03466 (0.00786) and the two collisions 0.01636 (0.00327) and 0.03333 (0.00947)). The time propagation of time.cpp for a sampled decision was checked against sample.py (section 5 step 4).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
