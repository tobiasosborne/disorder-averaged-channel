# cr-ordinary

## Verdict

Verdict table row 3 of REVIEW34 (line 9): "3. Ordinary averages and first crossings | **CORRECT** | Positive Laplace moments give the logarithmic rate. Compact confinement and (Q) give the first-crossing error." Section 3 (lines 75 to 88), steps <1>1 (moment control), <1>2 (the ordinary window; "The argument uses positivity of the populations, with no monotonicity assumption on either the populations or their running means"), <1>3 (quantiles; the common epsilon = f_star/(100e), the lower bound (Q)). Accepted statement 3 (REVIEW34 section 7, lines 194 to 200).

## Repairs

None required. The node states the first-crossing bound with q_{p,P} as in the referee's wording of statement 3 and the common epsilon as in REVIEW34 section 3 step <1>3. The referee adds in step <1>2 that the two measures have total mass at most 3 and that the last error is at most 4e L_d^{-3/8}; both are in the node's step <2>3 and <2>4 of <1>2.

## Gaps

- The rate is logarithmic only; the loss of a power through the 3^N coefficient norm is not shown necessary (REPORT34 section 5).
- The statement that the ordinary bracket (7) holds with residual 100 N^{-1/4} (REPORT34 section 5) is not among the statements eligible for the record and is not asserted by the node.
- Part (b) depends on the confinement of ch-crossing at the common epsilon, applied by the referee in line 81.

## Checked

Reading only. The referee verifies the derivative of the Gaussian series and its sign structure (lines 83 to 88: "Every summand is positive there"), and the mean-value step to the division by q_{p,P}. No computation is recorded.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item R1.** Verdict: CORRECT (section R1). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected.
- Checked by the referee: The referee checked that the proof as it stands, with the weaker audited moment bound 2L_d^{-1/2}, proves 100 N^{-1/4} with N = ⌊log L_d/(8 log 3)⌋: the Laplace identity ∫y^k dν, the shift of ξ, the CDF error 400H^4 L^{-2500} ≤ L^{-1/2}, the ramps and Bernstein costs, 3^N ≤ L_d^{1/8}, 5e+6e^2w+4e < 100; the first-crossing bound with q_{p,P}; and (Q) with F, F' and the termwise differentiation. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
