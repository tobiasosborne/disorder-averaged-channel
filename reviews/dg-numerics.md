# dg-numerics

## Verdict

REVIEW52 (referee gpt-6.2-astra, author gpt-6.2-sol, one round): statement of section 6, "Archive as numerics": "Store finite-cylinder quantiles, fitted lengths, singular-value counts, annulus depth and cut comparisons, checkpoint timings, speed ratios, and empirical stopping behavior with their seeds and schedules. The listed endpoints can additionally be used as frozen-input arithmetic checks; this extra status does not extend to an annealed confidence statement." The numbers are floating point or sampled; nothing in this node is a proof or a certificate, and the status numerics is the owner's.

## Repairs

The referee's timing convention (sums of the timed checkpoint evaluations; field generation, process start-up, the final intersection and output outside the timers) and the referee's reaggregation of the rank tables are used where they differ from the report's wording.

## Gaps

The 0.01 rate rests on one field and one pilot; the slow rates rest on two fields; the long 0.01 pilot was not repeated by the referee. The timing ratios do not isolate the effect of the bandwidth. The sampled ranks are finite-tolerance maxima and give no stationary rank certificate.

## Checked

The referee replayed all non-timing records exactly: 576 cylinder, 410 annulus and 20 deep records; the checkpoints of four fields at 0.1 and two at 0.03; the archived 0.01 input and two checkpoint rows. Timings and speed ratios are observations on a shared machine.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
