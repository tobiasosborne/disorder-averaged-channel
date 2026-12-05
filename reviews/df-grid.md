# df-grid

## Verdict

REVIEW54 verdict row 3, "CORRECT": "A fresh deterministic site readout with its own full-space error. All 216 enclosures pass. The late small-frequency endpoints come from the moment budget." Section 3 items 1 to 6 and statement 3 of section 7. Status checked.

## Repairs

None recorded.

## Gaps

The grid is a finite-time deterministic enclosure at the benchmark; the referee: "at 2.5 the identity error bound exceeds one" (section 3 item 4) and "the late small-frequency endpoints come from the moment budget" (verdict row 3); the present witness "fails to give accurate late high-frequency rows" (section 3 item 6). The widenings between mesh times (2|z - z_*| for a mask, 4|z - z_*| for a signed or product readout) are an interpolation prescription. Timings and memory of earlier runs measure particular implementations; "there is no computational lower bound on other methods". The outputs of the old witnesses (fc-tags digits, backward cross term) alone supply no signed site-resolved endpoint for a general mode. The mode bound at Jt = 4.7 uses the moment budget, not late site-resolved propagation.

## Checked

Reproduced by the referee: (1) a fresh source compilation with -ftrapv and two OpenMP threads matched all 1,051 checkpoint data lines through z = 1 (peak RSS 1,949,180 KiB); at z = 1, E = 0.00196623875227...; an independent even/odd pooling gave endpoints about -0.00986037636 and -0.00199530731 before five-place rounding, so the interval [-0.00987, -0.00199] is entirely negative; (2) a second fresh run through mesh 17 (z = 17/8) matched all 2,104 data lines, and feeding those records alone to the saved rational table script reproduced all 216 published rows byte for byte (the referee: "the later mesh data are dispensable"); (3) modify_prefix.py, prefix.cpp and the orbit convention in grow.cpp were read (2,115,612 active orbits, 8,341,067 with the one-step exterior); (4) the budget value at z = 47/10, 209802022247475168768401/15000000000000000000000 = 13.98680148..., and the unrounded lower endpoints 0.7312475314... and 0.4624950628...; (5) the down-rounded radii for z = 1, 2, 4.7, 10 (both sets); (6) the exterior charges 0.04533615... at 1.5 and 0.44753282... at 2. Read analytically: the error recursion E_{i+1} and the allowance epsilon_i; the product-law coupling for collisions.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
