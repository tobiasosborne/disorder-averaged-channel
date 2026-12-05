# jc-criterion

## Verdict

REVIEW35 verdict table, item 5 (line 13): "**CORRECT** as a conditional implication. The integrated joining estimate in (7.1) is open. The count and cost for the printed strip proof are correct." Detailed verification: section 6 (lines 205-224): "Iteration", "Interpolation", "Comparison with sr-criterion", "The strip proof". Accepted statement 6 (REVIEW35 section 8, line 273): at fixed l >= 10^7, if for b = 2, 3 and every n >= n_* >= n_0 the finite-square ratios satisfy R_I(n,b) >= e^{-U(n)} with U >= 0 and D(k) -> 0, then r_- = r_+ and r_+ <= L_k/k + D(k) for all k >= n_* with finite D(k); if U(n) = C n^alpha, C >= 0, 0 <= alpha < 1, the error is C k^{alpha-1}/[2(1 - 2^{alpha-1})] + log 2048/k; with a hypothesis on R_{J_h} use n_* v n_J and U + log 2, including the resulting extra log 2/k; "For the printed strip minorant and contact bound of q-rate (5)-(10), the required word length is at least 2W + 1 and the printed log cost is at least 4W log 2 + log(4W). The application to widths of linear order uses the sufficient widths in sr-width (b1)." 

## Repairs

None required. The hypothesis (7.1) is stated in the node as NOT PROVED and the statement is the implication only. The interpolation (report: "applies unchanged") is written out from the referee's account (lines 218-220) and from sr-criterion step 3. The geometric sums giving (7.2) are written out in step 5 (the report says "the two geometric sums").

## Gaps

- The hypothesis (7.1) is open (line 13); the existence of the lattice rate is not asserted. The bound (3.4) of jc-window has a positive linear-cost coefficient and does not meet the summability test (line 220).
- The growth statements about the constants of the printed strip proof (D_0, K_0, D_c, A_1 >= 4^{k_s}, C_2 >= e^{2 A_1}, line 224) are audited but are not among the accepted statements; they are recorded in the Scope remark and in jc-open. The audit "does not imply a lower bound on the true strip mixing time or exclude other growing-width arguments".

## Checked

- 2 * 4^{2b-1} <= 2048 for b = 2, 3; the sum (1/2)[C k^{alpha-1}/(1 - 2^{alpha-1}) + 2 log 2048/k] = C k^{alpha-1}/(2(1 - 2^{alpha-1})) + log 2048/k; the pigeonhole and circular-gap argument; k W >= W(2W+1) gives k >= 2W + 1; -log c_J >= 4W log 2 + log(4W) (lines 205-224). The strictness example f_n = e^{-2n + n^{3/4}} phi: for b = 2 the ratio is exactly e^{-(2 - 2^{3/4}) n^{3/4}}/int phi^2. Exact arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item J3.** Verdict: CORRECT (section J3). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected.
- Checked by the referee: The referee checked the per-step cost constant log(2·4^{2b-1}) ≤ log 2048, the pigeonhole interpolation (j_1 ≤ H_1, ε = ‖j_1 log_2 3‖ ≤ 1/H_1, residues i j_1 log_2 3, the wrap through residue zero, n ≥ k 3^{j_1⌊1/ε⌋}), the order of limits (n, then H_1), monotonicity of 𝒟 in k, and the two geometric sums, also for C = 0 or α = 0. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
