# tt-numerics

## Verdict

Verdict table row 5 (REVIEW48 line 13): "5. Numerical evidence | CORRECT AFTER REPAIR, as numerics only | The small-time reference and the failure of the late pilots are supported. Correct the witness attribution, specify which spectra and rank brackets were computed, and restrict streamed/snake diagnostics to the quantity actually measured." Audit of the numerical section (lines 77 to 118). Status numerics: floating-point and sampled, never a proof.

## Repairs

1. Witness attribution (lines 79 to 88): the corrected table of orbit counts (the 4.700 witness has 13,681,815 active orbits, 43,216,443 including the exterior, propagated to 17/8; the pair 3,515,612/13,681,815 is propagation to 2 and carries no 4.700 label). Applied in item 4 and the remark "Repair".
2. Streamed and snake diagnostics restricted to the quantity measured (lines 96, 112): the snake readout with the charge-one detector; the ring scan unfolds unprojected cores (add ||(1 - Ξ_1) p|| or unfold Ξ_1 p). Applied in item 3.
3. Spectra and brackets specified (lines 98 to 112). Applied in item 5.

## Gaps

Not established by the data (lines 96, 116): any necessary rank, any growth law, any matched-error cost comparison with the orbit witness, per-edge or angular boundary ranks. Not reproduced by the referee: LAPACK arithmetic and the earlier multi-gigabyte integer orbit witnesses (line 128); the 1.5 row of the allowances, the coarse-step instabilities and historical tuning variants are identified from archived output and source only. The node map asks for the vacuity of both long runs at the first mesh point; REVIEW48 prints the first-mesh-point figures for the radial run only; the node supplies the snake figures from review48_scratch/snake.csv and says so in a remark.

## Checked

Floating point and sampled; reruns by the referee (lines 90 to 128): the 3x3 two-level check reproduced (1.62914e-8 and 3.74366e-4, adaptation charge 3.74362e-4); all six storage-table rows agree with the archived CSVs; the fixed cubic B_4 pilot, the adapted rows, the radial B_15 replay (first mesh point 1/8: compression 3.39454, state allowance 3.39999; at 6: compression 543.5531, state allowance 557.3285, readout 3.2142e-41, projected-probability allowance about 310,615), the snake replay with the charge-one detector (escape 4.71647e-9 at 6, allowance about 199,572); the sparse reference through z = 1 regenerated and the 0.5 and 1 snapshot byte streams agreed with the archive including amplitudes; spectrum.py reproduced all twelve archived tolerance-rank entries at 1 on rings 0 to 3 (spectrum.out); the two REPORT38 endpoint checks (witness.out: 0.011817435 for "large", 0.009961368 for "wide" at 47/10); both sample files (seeds 480015 and 480021, 32 and 48 draws) reproduced byte for byte; audit_data.py checks the archive against the replays.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
