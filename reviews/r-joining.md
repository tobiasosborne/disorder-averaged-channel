# r-joining

## Verdict

REVIEW22 summary table (line 9), item 3: "**CORRECT**. The abstract o(i+j) criterion is false. The annealed polynomial-cost estimate would imply rate existence. That estimate is open." Detailed verification: section 4 "Step 4" (line 97), "Step 5" (line 99), "Step 6" (line 101). Accepted statement 4 (REVIEW22 section 7, line 195): "The sequence p_n = exp{-n[2 + (1/2) sin(log log(n+e))]} decreases, lies between e^{-5n/2} and e^{-3n/2}, and satisfies p_{i+j} >= p_i p_j exp[-2 sqrt n - n log 2/log n] for n = i+j >= 4, with finite adjustment below 4. Its two inverse envelopes are 3/2, 5/2. This proof is direct. For each fixed 0 < h <= 20/237, if there exists a finite C(h) >= 0 such that P_{i+j} >= (2+i+j)^{-C(h)} P_i P_j for all integers i, j >= 1 for the actual annealed lattice plateau, then r_- = r_+, with r_+ <= -log P_k/k + 6 C(h)/sqrt k for every k >= 1. This uses the floor and positivity in y-certified (a), (c), and the sequence proof of b-criteria (c). The comparison of eliminations in section 4 of this review can be recorded as an observation using u-transfer and u-rate with the direct plaquette calculation."

## Repairs

None required. The referee's constants are written into the node: the derivative bounds (line 97), the 2 sqrt n + n log 2/log n joining cost, the constant 6 C(h) obtained from D = 2 C(h), 3 D/sqrt k per site by doubling and 6 D sqrt d for the joins (line 99), the plaquette Schur term h^3/|(v_1 - E)(v_2 - E) - h^2| (line 101).

## Gaps

- The annealed joining estimate (2) is a hypothesis: the referee's closing paragraph (REVIEW22 line 213) says it, REPORT19 (17) and the hypothesis (11) of REPORT22 remain open and that neither a single plateau rate at a fixed lattice disorder nor a strict gap there is established. The node says so in its statement and in a remark.
- The comparison of eliminations is recorded by the referee as an observation, not an accepted statement; it is in a remark of the node.
- The referee's phrase "with finite adjustment below 4" is read in the node (Reading) as: for the three pairs with i + j <= 3 the inequality holds with some finite constant in place of the cost.

## Checked

- L'(z) >= 3/2 - 1/2 = 1; e^{-5n/2} <= p_n <= e^{-3n/2}; lengths k < sqrt n contribute at most sqrt n each; for k >= sqrt n the difference of g is at most log(n/k)/log n; the entropy bound sum (k/n) log(n/k) <= log 2 (line 97).
- The doubling sum sum_{a >= 1} 2^{-a/2} < 3, the joins bounded by 6 D sqrt d by a geometric sum, the remainder adds a bounded log plus D sqrt d (line 99).
- The plaquette: eliminating the two off-segment vertices of the opposite edge gives the Schur term of modulus h^3/|(v_1 - E)(v_2 - E) - h^2| (inverting the 2 x 2 block; an algebra check on a four-site system, not evidence about the lattice) (line 101).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
