# n-exp3

## Verdict
not refereed. The source (EXP3.md and exp3/) is a numerical report and was not read by a referee model. It was written by `gpt-6.2-sol` under `theory/large_t/briefs/BRIEF44.md` and `ADDENDUM43_44.md`. The report itself asks that a referee of a different model check the Schur ordering, normalization, particle-register split and site projection formulas of its section "Derivations"; this has not been done.

## Repairs
None (no referee report exists).

## Gaps
Everything: no referee reviewed the source. The numbers are sampled (fields drawn on finite open two-dimensional patches) or deterministic floating point without certificate; the algebraic identities of the section "Derivations" (seam elimination, product grids and the exterior, time propagation, site projection) are the author's and are not refereed. The report's own caveats: the high-accuracy ranks rise with the number of sampled fields and sit near the sample cap, so they give no finite-data upper estimate of the true rank; the full exterior depends on the fields far along the seam much more than the nearest amplitude does; the bond dimension of the full row transfer is unresolved; the best local basis depends on state, time and site; the contraction is compared with sampled diagonalisation on one finite patch (B_12) with a fixed finite dictionary of fields.

## Checked
Nothing by a referee. The report's own section "Checks and reproducibility" gives, quoted: "The fixed-field numerical checks in [raw/check.txt](exp3/raw/check.txt) include 48 Schur comparisons across straight and corner configurations and $\eta=1,0.1,0.01$. The largest norm discrepancy of the cut reconstructions against direct sparse inverse columns was $2.47\times10^{-14}$. Full time vectors on three patches agreed with direct ED to $1.70\times10^{-13}$ in $2$-norm across the five times. The independent single-site pole reconstruction error was $8.10\times10^{-16}$, and the coherent-state projection reproduced the Poisson weights to $1.67\times10^{-16}$. These are floating-point code checks." Reproducibility, quoted: "All runs use open patches, Gaussian disorder and the saved seeds. The table files are schmidt.csv, locality.csv, site.csv, ancilla.csv, and abel.csv. The raw files in exp3/raw preserve every sampled squared singular spectrum, the site basis weights and traces, the resampling replicates, the contracted energy grids with the Gaussian dictionaries, and the 1,024 samplewise direct Abel vectors. [...] No pre-existing project output is used as data." Run commands are listed in the report (`run.sh` driver, at most four cores). The node writer copied the tables from EXP3.md by script; nothing was recomputed, and the data files were consulted only for the conditions of the locality and site-basis tables (patch B_20, E = 0, 512 paired backgrounds; see the Reading remark of the node).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Transcription audit
The tables of the node were compared with EXP3.md and with the data files (`consolidation/audit/n-exp3.md`). One misreading was corrected: the relative $10^{-3}$ ranks of the exterior table are 511, 512, 512, 512, 512 (the pair 510/512 in the last row is $r^{\rm rel}_{.01}/r^{\rm rel}_{.001}$); the summary of the report is right on this point. Conditions of the locality, tagged-probe and site-basis tables were confirmed against `local.py`, `boundary.py`, `ancilla.py` and the CSV files. No referee has read anything.
