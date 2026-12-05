# z-finite-time

## Verdict

Verdict table row 5 (REVIEW14 line 11): "5. Finite-time enclosures | CORRECT | The interval formulas and all stated time horizons, including the pointwise positive floors." Section 5 paragraphs "7.1" (lines 83, 85), "7.2--7.3" (lines 87, 89), "7.4" (line 91), "7.5" (line 93), "7.6" (lines 95, 97) and the tables (lines 99 to 122). Accepted statement 5 (line 164): "On the infinite lattice the section 7 lower bounds (8), its farther-column version and (10) hold at each time with their stated parameters. Positive pointwise lower endpoints are available for all $J|t|>0$. The exact upper endpoints in section 5 of this review hold on their entire time intervals, with the all-time ceiling from item 3. At the benchmark the widths are $<.01$ through $4.25$ and $<.02$ through $4.44$, and the upper bounds through $5$ and $9$ are $.104198642$ and $.972088$. The stated clean-field obstruction concerns field-independent intervals. Earlier nodes `h-floor` and `k-moment` supply, respectively, the straight-column expansion and the instantaneous current spectral representation."

## Repairs

None required.

## Gaps

Line 85: "At any fixed $z>0$ its bracket tends to one as $d\to\infty$; there is no uniform positive-in-time lower claim." Line 97: the rows through 5.5 apply at all five disorders; the later benchmark rows apply at $w=2.309$ and come from (9). The "Gaussian current calculation" table for the other four disorders is printed in the report and in the referee's table (lines 117 to 122). Binary-floating objectives and fit convergence information "can be reported as numerical diagnostics only" (line 154).

## Checked

Line 142: `barrier14.py` "All 14 saved barrier checks, including the surplus horizons, match." Line 141: `front14.py` "All tabulated mesh values and last mesh indices match." Line 144: `corrector14.py` "All saved norm pairs and the time tables match." Line 145: `checks14.py` "All logged values match." Line 146: `window14.py` "All logged fixed-time values and radii match." Line 147: `far14.py` "All logged values and distances match." Line 143: `barrier_fit.py` "Fit left unused and not rerun. The stored integers were verified by `barrier14.py`." Line 93: clean escape lower endpoints .01357378, .07908677, .76180424 by exact rational squaring of the retained norm bound. Exact integer, rational and outward interval arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
