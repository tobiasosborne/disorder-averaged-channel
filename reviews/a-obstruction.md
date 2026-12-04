# a-obstruction

## Verdict

REVIEW12 summary table (line 8), item 4: "Failure of the abstract zero-width implication: **CORRECT**. The implication is **FALSE** for monotone time tails, as shown by the construction." Detailed verification: \S4 (lines 100-106), paragraphs "§7 ⟨1⟩1" (line 102) and "§7 ⟨1⟩2" (line 104): "This verifies all hypotheses of the proposed abstract implication and also gives $r_+=r_{\rm A,0}=2$ for the example." Accepted statement 4 of REVIEW12 \S6 (line 154): "The monotone step construction of REPORT12 §7 proves this without earlier nodes."

## Repairs

None required.

## Gaps

- The construction concerns prescribed time tails, not lattice populations; the referee does not assert anything about the Gaussian lattice (lines 104-106).
- The discussion in REPORT12 \S7 of the marked-row law of `g-open`, of `w-gluing` and of `b-criteria` (c) is context; the referee notes (line 106) that it uses those nodes "as context" and that they are conjectural or give implications from open hypotheses.

## Checked

- At $d=N_j=2^{2^j}$ the cumulative average slope differs from the slope of block $j$ by at most $N_{j-1}/N_j$, which tends to zero; every average lies in $[1,2]$, so the envelopes are exactly 1 and 2 (line 102).
- The Abel integral $e^{-(2+2\eta)d}+(p_d-e^{-2d})e^{-2\eta e^d}$; the second term is nonnegative and superexponentially small in $d$ at fixed $\eta>0$; at fixed $d$ it tends to $p_d$ as $\eta\downarrow0$ (line 104). By hand; nothing sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
