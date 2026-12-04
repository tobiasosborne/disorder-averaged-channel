# d-structure

## Verdict

REVIEW17 summary table (line 10), item 4: "CORRECT AFTER REPAIR. The Choi decay for absolute four-products is a bound on their **expected** sum. The spectral and channel-structure conclusions hold with the hypotheses stated below." Detailed verification: §1 (lines 16-22, norm, measurability and limits), §2 (lines 24-63: "Steps 3.1–3.3" line 26, simplicity line 28, measurability line 30, pure point type line 32, "Step 3.4 and repair" lines 34-46, "Steps 3.5–3.6" lines 48-50, "Steps 3.7–3.8" lines 52-54, "Step 3.9" lines 56-63). Accepted statements 1 and 2 of §8 (lines 151 and 153). The accepted statement 1: "The windows converge on every trace-class input in trace norm to a channel if and only if H has almost surely pure point spectral type. In particular this holds for J>0 and σ/J ≥ 11.85. Earlier nodes used for the last implication only are h-spatial (c) and h-certificate (4)." Statement 2 ends: "Its bounded fixed observables at σ/J≥11.85 are precisely the scalars."

## Repairs

- Summary item 4 and §2 line 46: the decay (2) is a bound on the *expected* sum of the absolute four-products, "with the expectation still present in the bound. A samplewise reading of the text would fail even on the open 3×3 patch" (the referee's constant-potential example: squared moduli 1/4 and 1/8, product 1/32 above 1/64 on an open set of configurations; the sample bound at h = 2^{-512}, n = 1 would be at most 2^{-19}). Applied in the statement of part (c) of the node ("bound on the expected sum of the absolute products; it is not a bound valid sample by sample"), in step <1>4 sub-step <2>5, and in the remark `Repair.`. The report's phrase "the inequality also holds for the sum of absolute four-products before averaging" is not transcribed.
- The hypotheses are written into the statement as the referee states them: pure point spectral type almost surely for the structure statements (d)(i)-(iii); the certified range σ/J ≥ 11.85 (via h-spatial (c) and h-certificate (4)) for the existence of the channel limit as a channel, for (2) and for the bounded fixed observables (d)(iv).

## Gaps

- No statement is made, and the referee does not examine one, for 0 < σ/J < 11.85 beyond what follows from the pure point hypothesis.
- The definitions of entanglement breaking for a trace-nonincreasing map, the weak Choi operator, antidegradable and degradable (for minimal Stinespring dilation) and Kraus rank are not displayed by the report or the referee; the node supplies them (remark `Reading.`).
- Part (e) (diamond-norm tools, REPORT17 §2) is verified in REVIEW17 §1 (lines 18-20) but is not listed in the §8 statements; it is kept because the later nodes use it.
- The referee notes that the dependence on h-spatial (c) and h-certificate (4) enters only for the pure point type in the certified range and for (2) and (d)(iv) (§8 item 1, "for the last implication only").

## Checked

- Independent rational enclosures of the three last-column contraction constants of h-certificate: approximately .999663395954, .999748439283, .999886167850, strictly below .999664, .999749, .999887 (REVIEW17 §7, line 143, `check_exact.py`). This concerns the constants in (2); the channel statements are proofs.
- The counterexample to a sample-by-sample reading of (2) (§2 line 46) is a hand computation at constant potential on the open 3×3 patch.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
