# ko-inner

## Verdict

REVIEW40 verdict table, row 1 (line 7): "**CORRECT AFTER REPAIR**. (a) **FALSE** as a full-channel identity with a population matrix. Accept the full limit and its population compression in the precise topologies in A below. On general bounded-degree graphs at positive ν, the unconditional temporal mean-square theorem is accepted. An unconditional ordinary limit in that generality is open. The proof and provenance repairs are in §2." Detailed audit: §2 (lines 22 to 60): mixed-site gap law and local estimate (§3.1 ⟨1⟩1, lines 24 to 28), §3.1 ⟨1⟩2 and ⟨2⟩1–5 (lines 30 to 36), §3.1 ⟨1⟩3 (line 38), §3.2 ⟨1⟩1–2 (line 42), ⟨1⟩3 (lines 44 to 46), ⟨1⟩4–5 (lines 48 to 50), ⟨1⟩6 (lines 52 to 54), §3.3 ⟨1⟩1–2 (lines 56 to 60). Accepted statement A (§7, line 161 onward). The referee read Kurečić–Osborne, arXiv:1809.04341v1, pp. 1 to 4 (§1, line 20) and states that none of the verdicts depends on convergence of the source's series.

## Repairs

1. Provenance (REVIEW40 line 30): the report's claim that estimates on graphs outside the square lattice are supplied here for the first time "must be replaced". The same-site absolute continuity and local estimates, including triangles and bounded-degree exhaustion, are already in `cu-gap` (b)–(c); the constants (4) of the report were checked by the referee as an alternative (lines 32 to 36). Applied in the node: part (a) of the statement and the remark *Repair* name `cu-gap` as an admissible source of the same-site estimate; the mixed-site comparison, the weak lattice limit, the mean-square limit, the free-action extension and trace-norm convergence are listed as the extensions of the node (REVIEW40 line 157).
2. Topologies (accepted statement A, line 167 onward): each assertion carries its mode of convergence (weak operator topology of Hilbert–Schmidt maps; norm of maps in finite dimension; trace norm on fixed trace-class inputs only under almost-sure pure point type; temporal mean square (7a) on every graph without (6)). Applied in the node: the "Modes of convergence" paragraph of the setting and parts (b) to (d).
3. The explicit lower bound for the edge test, 4e^{−ν}J²/(2|E|J²+|Γ|σ²) (REVIEW40 line 54, statement A), is the referee's addition to the report's positivity statement. Applied in part (e) and step ⟨1⟩9, sub-step 4 (the three-line derivation there is the transcriber's expansion of "Cauchy–Schwarz and Jensen"; see the remark *Supplied in transcription*).
4. The variance-replacement error is written in the referee's form (1−r)[(4DJ+√2σ)t+2ν] (statement A); it equals the report's display (7).

## Gaps

- Ordinary convergence at positive ν on an arbitrary countable bounded-degree graph without hypothesis (6) is not proved (verdict row 1; REVIEW40 lines 60 and 157). Not claimed in the node; recorded in `ko-open`.
- The abstract mean-ergodic inference from unitarity to (6) fails (REVIEW40 line 60: the translation-group counterexample is "valid"); the Gaussian site-pinching question "remains open".
- No rate uniform in the exhaustion volume is claimed except for the variance replacement (REPORT40 §8 (a)).
- The pure point range σ/J ≥ 11.249903 rests on `z-threshold` (c); the referee replayed its recorded script rather than re-proving it.

## Checked

- REVIEW40 §6 (lines 149 to 156): reran the author's `scratch40/check.py` (parallel-bond Wick coefficients, lattice integral, tail amplitude, triangle resultant degree two and monic crossed-edge coefficient one, clean torus excess, hopping-order generating factors; all reproduced); checked independently the open-square diagonal-powers determinant and coherence witness; replayed the accepted directed-rounding threshold script: σ/J = 11.249903, upper contraction endpoint 0.999999945852. Identity checks; the finite-graph calculations check algebra only.
- REVIEW40 §2 (lines 26 to 36): re-derived the inequality P ≤ |P−Q|+√(PQ), the multiplicity bound, the cutoff costs, the constants C_*, m_*, z_j, k_* and the final bound (4) "reproduces the displayed C_* and (4)".

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- KO1 (step ⟨1⟩9 sub-step 4, supplied in transcription): CORRECT. No change.
