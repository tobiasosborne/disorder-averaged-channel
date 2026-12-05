# js-cap

## Verdict

REVIEW36 verdict table, item 5 (line 11): "**CORRECT** refutation. A one-site exterior pole on each original square gives the required probability and leaves the fresh-site law Gaussian." Detailed verification: section 4 step 1 "Residue and probability" (line 92) and step 2 "The exterior tilt" (lines 94-96). Accepted statement 5 (REVIEW36 section 9, lines 226-230): "This concerns the constructed exterior tilt."


## Repairs

None required to the claim. The scalar-mean proof of b-upper step 9 is reproduced at exponent 1/2 in the audit (line 230); the node reproduces its statement in step 2 (the sites i, x exist even in the outermost seam row and at bn = 2). The report's step 4 (the density bound for the actual marked tilt, which must involve its own normalisation) is audited by the referee (line 96) but is not in the accepted statement 5; the node records it in a remark.

## Gaps

- The tilt is a constructed exterior-only tilt; the statement does not show a linear joining loss on a set carrying the original square's plateau, and it gives no lower bound on the weight of the pole event under the actual marked law (REPORT36 section 6 step 4; REVIEW36 line 96; line 162).
- The union of the supports has at most eight elements, so at most 64 entries (line 92).

## Checked

- 2(1 + 4 sqrt(2) M) < 7; 448 sqrt(32 h) < 1/2; 16 h^2/(32 h) = h/2; K_ii >= 4 e^n - 3 >= e^n; the retained probability 1/2 times h^2 rho(4) e^{-n}/32 gives (1) (lines 92-94). Closed forms; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- JS2 (step 2): CORRECT. JS4: the consequence that the report draws from the statement is true (the referee gives the ordinary Wegner tail P(‖K‖ > 2+4h+144h²t) ≤ 144·4√2 M/t that coexists with the lower bound); the remark formerly headed *Not refereed* now carries the referee's wording. Part (b) corrected: "the three fresh sites" was false at an outermost seam row (two fresh sites); it now reads k = |N_1| ≤ 3, in the referee's words.
