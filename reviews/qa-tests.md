# qa-tests

## Verdict

REVIEW29 summary table, item 3 (line 11): **CORRECT** (``Fixed and escaping witnesses'', REPORT29 G, summary item 2): ``Every fixed bounded self-adjoint whole-plane test passes eventually. Late violations require rectangle indices tending to infinity. Weak-$*$ limits of lifted contractions have scalar compressions to the allowed support.'' Audit: REVIEW29 §3 (lines 75–107), G.1 to G.5. Accepted statement 2 (line 267).

## Repairs

None.

## Gaps

``A result uniform over $D$ in operator norm would be much stronger'' (REVIEW29 line 105). G.5's threshold is ``a finite-data threshold conditional on access to those entries'' (line 94). ``This compactness statement does not give operator-norm convergence to the scalar directions'' (line 107). The algebraic minimal face can be smaller than the minimal exposed face (line 90). The statement tests the whole plane receiver; it does not decide antidegradability of the plane channel.

## Checked

No numerical computation. The referee re-derived G.1 (compactness through trace-norm projection of a purification), G.2 (lower bound by the A.2 moment argument on the square of the test vector), G.3 (equality cases by complex finite-support restricted cubes and comparison of the degree-$(2,2)$ monomials), G.4 (tangency with $P_n=1_{[1/n,1]}(Y)$) and G.5 (the constant $b_D$ and the threshold). The register script of REPORT29 §4 does not concern this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q5** (section "Q5. Bounded Hermitian tests on the plane"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of `qa-tests`, including the referee's remark that the brief's quotation does not occur in the present Reading (v) and that the collar reading agrees with `qa-rectangle` 1.2.2 to 1.2.4.
- Checked by the referee: the referee compared the class of tests of `qa-tests` with REPORT29 G and REVIEW29 section 3, G.1 to G.5, and checked the factors of the margin in (d) (w_0^2/4 times the Choi factor 1/2 times the good-sea factor 1/2 gives Delta_0 w_0^2/32). `theory/large_t/reviewT4_scratch/scratch29-check.log` and `theory/large_t/reviewT4_scratch/review29_scratch-check.log` are fresh runs of the archived scripts.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
