# a-bracket

## Verdict

REVIEW12 summary table (line 7), item 3: "Sharper fixed-disorder bracket: **CORRECT**. The longer square and taller amplitude walk are justified separately at $\log\ell\ge10000$." Detailed verification: \S3 (lines 47-98), paragraphs "§5 ⟨1⟩1, ⟨2⟩1" (lines 51-53), "§5 ⟨1⟩1, ⟨2⟩2" (lines 55-62), "§5 ⟨1⟩1, ⟨2⟩3" (lines 64-70), "§5 ⟨1⟩2" (lines 72-74), "§5 ⟨1⟩3" (lines 76-86), "§5 ⟨1⟩4" (lines 88-98). The accepted statement is statement 3 of REVIEW12 \S6 (lines 147-152): "Proof uses items 1–2 and b-inputs (a)–(c). It reuses the proofs of b-upper, b-shell and b-walk with the new parameters verified in §3 of this review. The strict improvement compares with b-bracket."

## Repairs

None required. The referee notes (line 49) that "The statements of b-upper, b-shell and b-walk specify different lengths from the new ones. The following checks apply their proof estimates at the changed parameters." The node follows this reading and records it in the remark "Reading" of `nodes/a-bracket.tex`.

## Gaps

- The published statements of `b-upper`, `b-shell` and `b-walk` alone apply only at the lengths originally selected (REPORT12 \S5, first paragraph); the length-dependent hypotheses are verified by the referee inside the proofs, not by a separate referee report on those nodes at the new lengths.
- The enclosure has positive width at every fixed $h$ of the range (REVIEW12 line 106); existence of the plateau rate is not proved.
- The odds and the proposed narrowing to $(\log\ell)^2/\ell$ are in `a-conjecture`.

## Checked

- Arithmetic of the length parameters: $e^{x/2}\ge2700x$ gives $m+3\le v/(90x)$ ($x=\log\ell$, $v=\sqrt\ell$); $(m+1)\log(100\ell^3)\le4v/90<v/10$; $4Ch^s/b_*=4\ell e^{1/\ell}/M\le20\ell$ (lines 51-53).
- Log combined bound $\le50\ell^3e^{-3\ell/2}<\log2$ (lines 57-61); $\log[(g_0/2\ell)(1+16/g_0^2)]\le5x/\ell+4/\ell^2$ (lines 64-69).
- Elementary bounds multiplied by $v$ are decreasing for $v\ge100$ and bounded by one, "as checked at $v=100$ even with $e$ replaced by 2 in the decays"; the total is at most $15/v\le16/v$ (lines 90-98).
- At $x=10000$ the width bound is $200000000016\,e^{-5000}$ (line 98). At $x\ge10000$, $e^{3x/8}/(100x)>2$, so $m>\lfloor\ell^{1/8}\rfloor$, and $16\ell^{-1/2}<10\ell^{-1/4}$ (line 119).
- Exact-arithmetic identities on small patches (deletion identity, anchored gradient determinant polynomials for sizes 1 to 7, telescoping signed metric determinant; REVIEW12 \S5): identities, not inequalities.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
