# a-abel-rate

## Verdict

REVIEW12 summary table (line 5), item 1: "Fixed-width Abel spatial rate, slab and energy formulas, explicit bounds: **CORRECT**. All $h,\eta>0$. The compact log-time estimate keeps the hypotheses of t-rate (a)." Detailed verification: \S1 (lines 13-35), paragraphs "§3 ⟨1⟩4" (line 25), "§3 ⟨1⟩5" (line 27), "§3 ⟨1⟩6" (line 29), "§3 ⟨1⟩7" (line 31), "§3 ⟨1⟩8" (lines 33-35). The accepted statement is statement 1 of REVIEW12 \S6 (lines 125-134): "The proof of the existence and formulas uses no earlier nodes. For the further consequence that (9) holds for the single Abel rate ... the dependency is t-rate (a), with the height kernel defined in t-kernel."

## Repairs

None required. The statement follows the referee's list of accepted statements: $r_{\rm A}=\lim=\sup_n(-2/n)\log(DZ_n)=\min_E\gamma_\eta(E)$, $2a\le r_{\rm A}\le2\operatorname{arsinh}(q/2)$, the comparisons (8) and \S6.3 with $B$ and $L_n^{\rm cmp}$ (parts (b), (c)).

## Gaps

- Part (f) rests on `t-rate` (a); REVIEW12 line 31: "This use leaves the ordinary-window assertion of t-rate at the level of its two envelopes."
- The referee gives the chain behind the factor $B^{5+4+4}D^2$ and the index $i+j+1$ of the \S6.3 bound (line 29) in words; the transcription in step $\langle2\rangle7$ of part (c) assembles it from those words.
- Nothing is proved about $\eta\downarrow0$ here.

## Checked

- Author's script (five slab cuts, two lead attachments, six transfer lengths, Gaussian rationals, open $6\times3$ rectangle) and referee's independent script (both lead attachments with a shared column, including right-lead reconstruction, five-column cylinder with three transverse sites): identities only (REVIEW12 \S5, lines 110-115).
- $c_0=\min(1,\sqrt{2/\pi}\,\eta/h)$: integrating over $[-\eta,\eta]$ multiplies the normalized squared bound by $2/\pi$ (line 25). $qK+1=K^2$ (line 25). The cutoff $Y$ ensures $e^{-aY}\le(\eta/h)K_E^{-n}$ (line 33).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
