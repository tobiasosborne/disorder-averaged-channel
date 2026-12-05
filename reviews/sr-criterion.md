# sr-criterion

## Verdict

REVIEW28 summary table (line 9), item 1: "**CORRECT**. The rate implication and (J) => (8) hold at l >= 10^7. The example establishes strictness among abstract joining criteria. Estimate (8) remains open." Detailed verification: section 3 (lines 78-124), paragraphs "Exact missing integrated hypothesis", "§5 ⟨1⟩1-2", "§5 ⟨1⟩3-4", "§5 ⟨1⟩5-6". Accepted statement 1 (REVIEW28 section 7, line 224): at each fixed l >= 10^7, if (8) holds for the original open squares then r_- = r_+ and r_+ <= -k^{-1} log Q_k + 2(C + log 2048)/sqrt(k) for every k >= n_*; the same hypothesis can be posed for the lattice density with n_1 and C increased by log(16 * 4^5 * 49) + 4; (J) implies the finite-square criterion with C = log 288 + 4 + 2 C_J (1 + log 5); the reverse fails as an abstract joining implication, and doubling alone fails to force a rate even at zero loss; "Record the implication and the comparison of hypotheses as accepted. Leave (8) and the unconditional lattice rate open."

## Repairs

None required. The referee adds the nesting Q_{n+1} <= Q_n of half-plane projections (line 86) used for the interpolation, and the exact hypothesis with its quantifiers (line 80-84): C finite, n_* >= n_0, every integer n >= n_*, each b in {2,3}; q_{bn} the original square of radius (bn)^2 with escape at bn; product at one common energy and then integrated; no pointwise lower bound; no unequal lengths. The node states it so. The abstract strictness example is written with the referee's density phi(E) = (2 - |E|)_+/4 (no exterior mass); the report's profile p_n rho(E) is noted in the Scope remark.

## Gaps

- (8) and the unconditional lattice rate remain open (the referee: "Both hypotheses are plausible reductions", line 124).
- The suggested use of (4) as a stronger sufficient estimate (REPORT28 section 5 step 5) is accepted only as a sufficient stronger test by pointwise domination; neither the single-bond estimate nor energy matching supplies a lower bound for the joint expectation (line 111); recorded as a remark, not as a result.
- The referee's additional computations on the example of r-joining (a) (defects of order n/(2 log n) and n/(log n log log n)) are the referee's own, not in the report; recorded in the Scope remark.

## Checked

- Independent derivation of the sequence implication (lines 86-97): L_{bn} <= b L_n + D sqrt(n), D = C + log 2048, since 2 * 4^{2b-1} <= 2048; geometric sum D/[2(1 - 2^{-1/2}) sqrt(k)] < 2D/sqrt(k); pigeonhole and circular-gap interpolation with n <= v = k 2^a 3^c <= 2^{1/H_1} n.
- (J) => (8): Q_{bn} >= (2 + 3n)^{-2 C_J} Q_n^b; denominator at most (3 n^2)^{b-1} 2^b Q_n^b; ratio at most 288 n^4 (5n)^{2 C_J}; C = log 288 + 4 + 2 C_J (1 + log 5) (line 99).
- Strictness: p_n = e^{-2n + sqrt n}, p_{bn}/p_n^b = e^{-(b - sqrt b) sqrt n}; with phi <= 1/2 the analogue of (8) holds with C = 2, while p_{2n}/p_n^2 violates every polynomial joining bound; L_n = n[2 + (1/10) sin(2 pi log_2 n)] is increasing (derivative at least 2 - 1/10 - 2 pi/(10 log 2) > 0), L_{2n} = 2 L_n, with two different normalised envelopes (line 101).
- Lattice transfer: bounds Q_{bn}/Q_n^b/(8 v_n^{b-1}) <= R_b <= 2 * 4^{2b-1} Q_{bn}/Q_n^b, v_n <= 7 n^2 (line 111-115).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B3 (REVIEW_T3 lines 353 to 357). Verdict: "CORRECT". The two normalized rates of the abstract example L_n/n = 2 + (1/10) sin(2 pi log_2 n): nearest integers to 2^{j +- 1/4} give limit inferior 19/10 and limit superior 21/10; L_{2n} = 2 L_n; the derivative of the positive-real extension is bounded below by 2 - 1/10 - 2 pi/(10 log 2) > 0 (pi < 22/7, log 2 > 2/3). "The joining implication uses both 2 and 3 and does not use either rate value." No replacement; a sentence was added to the remark Reading.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
