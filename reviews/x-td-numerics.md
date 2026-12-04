# x-td-numerics

## Verdict

Not refereed. Register rows TD-1 to TD-6 (REGISTER section 6); source `time_observables/` (code, CSV files, logs, README) and the report `Anderson_Time_Domain.tex`. Grades: TD-1 to TD-5 are C (a computed number with a statistical or refinement error); TD-6 is L (literature). The register states: "Nothing in this register has been re-derived or re-computed independently yet".

## Repairs

None. There is no referee report, so no repair was required or applied.

## Gaps

- No referee read the code or the data; the code was not rerun for the node.
- TD-1: the quadrature refinements are not bounds on the neglected powers of sigma.
- TD-4: the cost-adjusted ratios are not an end-to-end speedup against an optimised code.
- The sampled errors are one standard error; the points of one dimension are correlated across times and strengths.
- Not located: a single closed display of C_d(t); the report gives the recipe.

## Checked

- Values quoted in the register were compared by the node writer with the data files `strong.csv` (sigma = 8: 0.6194/0.6523/0.6985, 0.1763/0.4255/0.5480 in 2D; the 3D leading-hop value at t = 1 is -0.2356), `return_2d.csv` (sigma = 1.5, t = 2.5: order sigma^2 0.06130, direct 0.060805 +- 0.000583) and `control_2d.csv` (variance ratio 2877.75 at sigma = 0.35, t = 0.5). The register's rounded numbers agree with these.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
