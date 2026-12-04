# a-slab

## Verdict

REVIEW12 \S1 (lines 13-17), paragraph "§3 ⟨1⟩1–2": the Plancherel identity and the weighted resolvent bound are verified step by step (the sign $+i$ of the one-sided transform; time weight $2\eta e^{-2\eta u}$; $4h(e^a-1)=\eta/2$; Duhamel series bounded by $e^{\eta u/2}$; "The bounds hold uniformly in the realization and energy, including at the interface, and over the open restrictions", line 17). Paragraph "§3 ⟨1⟩3" (line 19-23): "Summation gives $Z_{i+j}\le DZ_iZ_j$, with $D=\sum k=\dots$". Summary table (lines 3-9): item 1 "CORRECT". The statement is the part of accepted statement 1 (REVIEW12 \S6, lines 125-134) that concerns the slab norms, the weighted bound and slab joining.

## Repairs

None required. The inequality $Q^{\mathrm A}_d(\eta)\le2e^{-2ad}$ is used in `nodes/a-abel-rate.tex` and the weight argument in `nodes/a-width.tex`.

## Gaps

- None stated by the referee for this part.
- The transcriber's reading of "distance from the origin" as $|x|_\infty$ is recorded in the remark "Reading" of `nodes/a-slab.tex`; the referee does not comment on it.

## Checked

- Author's script `theory/large_t/scratch12/check_slab.py` (five slab cuts, two lead attachments, six transfer lengths over Gaussian rationals on an open $6\times3$ rectangle, $h=1/3$, $z=2/7+3i/5$); referee's independent script `theory/large_t/review12_scratch/check_exact.py` (both lead attachments with a shared column on a five-column cylinder with three transverse sites). Identities only (REVIEW12 \S5, lines 110-115).
- $\sum k=D$ and the form of $D$ as a polynomial in $h/\eta$ (REVIEW12 line 23).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
