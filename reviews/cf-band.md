# cf-band

## Verdict

REVIEW32 summary table (line 7), item 1, "Threshold band (1)–(2)": **CORRECT**. Scope: "Sufficient shallow and deep comparisons, with a bare open integral for the intervening band. No leading correction or .05 onset follows." Detailed audit: "Statements eligible for `accepted`, with proof audit", item 1 (lines 18 to 41), steps ⟨1⟩1 to ⟨1⟩4. All analytic inputs have status `accepted` in the DAG (line 14).

## Repairs

No step of the report is declared wrong. The node follows the referee's statement (line 25 to 31: the bound with the probability p of a bad lead pair as a parameter and the collected costs) and its audit steps: ⟨1⟩1 (lead pair independent of the angular path, cost 4M²p I(1); shallow cost 4M²G C₅ n⁻¹¹), ⟨1⟩2 (the discard 3M²G n⁻⁵ "already a weighted Abel integral", used in the repaired A8 of REVIEW_T3; powers 45+6·12+3/2=237/2; 2+n¹²≤n¹³), ⟨1⟩3 (static cutoff between the thresholds; no physical-mark ambiguity at n≥19; atomlessness only for n≥2 by A1 of REVIEW_T3 and the current ch-leads (f)). Each is recorded in the remark Repair of the node.

## Gaps

- The intervening band is bounded only by the bare open integral 4M² m^{3/2} I(X); no estimate of it with a rate is given, and none is claimed.
- The qualitative convergence of the CDFs gives no modulus; the node says so (part (b)). The referee: "This is a more explicit reading of the existing comparison, with no improvement to its asymptotic rate."
- The definition of the open integral with the leads inside the expectation is the transcriber's reading (remark Reading).

## Checked

- The referee checks the powers 45+6·12+3/2 = 237/2 and the identity A₊ n^{237/2} log(n) exp(Lη−2H₊)=ε. Nothing is recomputed by script for this item.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5b (2026-12-05)

Item F1, `theory/large_t/REVIEW_T5b.md`: verdict CORRECT, no change. The display of the bare open integral in the node, the bilinear form of `ch-profile` step 2.3 and the description in `v-bridge` are the same object with the same normalisation, independent of the leads; the bound (2) and the bound of `v-bridge` hold as printed. The referee (gpt-6.2-astra) read the node file and its sources; any rewording was copied into the node file by the owner and the node file has not been refereed again.
