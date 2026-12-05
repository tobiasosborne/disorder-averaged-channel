# jc-enclosure

## Verdict

REVIEW35 verdict table, item 1 (line 9): "**CORRECT**. The plane bound gives width <232 log l / l. The joining ratio has a linear log loss. The two-sided energy restriction holds at the stated threshold." Detailed verification: section 1 "Transfer audit for the wider blocks" (lines 16-77): 1.1 exceptional real-energy moment (lines 20-31), 1.2 good chain and two cuts (lines 33-49), 1.3 prefactor, lattice and upper endpoint (lines 51-65), 1.4 threshold slack (lines 67-77). Accepted statement 1 (REVIEW35 section 8, lines 247-253): at fixed l >= 10^7, with M, s = 1 - l^-2, C_s = 4 l^2, m = floor(l/40), b_* = 4Mhl, theta = -log b_* - (11/2) log l/(m+2), for every integer d >= 1 the half-plane plateau in finite open squares and on the plane satisfies Q_d <= C_*(1 + sqrt d) e^{-theta d}, C_* = 2 + 8M h^s e^theta H_* (4h + sqrt(2 theta)), H_* = 4 C_s (2m+3)^2 e^{theta(m+1)}; hence theta <= r_- <= r_+ <= r^A_0 <= theta_0 = -log b_* + 12 log l/l, with Delta_h = theta_0 - theta < 232 log l/l. Line 275: "The width 232 log l/l stands at every fixed l >= 10^7, with strict inequality for the width of the proved enclosure." Dependencies named by the referee: the proofs of r-switch 1-5 (including the s-cesaro factorial-moment argument), r-upper 1-4 and 7, b-upper 5-12 and y-upper 1.2 and 1.4-1.5 as specified in section 1, the exterior statement of r-upper (a), b-inputs (a)-(c), and r-enclosure (d) including its r-floor and Abel-rate inputs.

## Repairs

None required to the claim. The referee's wording differs from the report's summary in three points, all applied in the node: (i) the range recorded is the submitted one, l >= 10^7 (the referee's remark that the tests have slack below 10^7, lines 67-77, is in a Scope remark, not in the statement); (ii) the quantifier over finite graphs: the bound is uniform in the finite graph and the passage to the plane uses b-inputs (c) with cutoff 4h + sqrt L (lines 53-59; Repair remark); (iii) the transfer of the earlier proofs, which the report states as "as in" (the numbered steps of r-switch, r-upper, b-upper, y-upper reused and the bounds changed) is supplied from the referee's tables of section 1 (lines 20-49) in the remark "Referee's audit". Steps of the proof in the node: steps 1-5 of the report in the order of the report (exponent switch, exceptions, straight chain, four exits, contraction), step 6 for the enclosure; the integrated consequence (3.4) is in jc-window.

## Gaps

- The accepted dependency "r-upper (a)" is used as stated (exterior energies, radius j_1, l >= 10^7); its own proof tests have slack at 9.5 x 10^6 (lines 69-77); only the submitted range is recorded.
- The old numerical claims at the central radius of b-upper 1.1-1.4, r-upper 1.8, y-upper 1.3 are not used (line 49).
- The right endpoint and the order log l / l were already available from r-enclosure (d); the constant 20492 is improved to 232 on the common disorder range (line 63).
- Rate existence is not claimed: theta <= r_- <= r_+ only; r_- = r_+ is not proved here.

## Checked

- Arithmetic of the length budget at the endpoint 10^7 (m = 250000, 16 < log l < 16.2): 12 log l + 19 < l/1000 (214 against 10^4, then monotone); 12/25 - 19/40 = 1/200; 160^8 < (10^7)^3; 24/25 + 18/40 < 3/2; log 2 + 10(m+2) + 8(m+1) < .45 l + 29 < .54 l; 100 l^4 e <= e^{5 + 4 log l - l/2} < 1/2; 8m + 4 <= l/4; (11/2)(40) + 12 = 232 (lines 18-65).
- The author's script theory/large_t/scratch35/check.py (exact rational inequalities used in section 3; identities and constants on patches) and the referee's theory/large_t/review35_scratch/check.py (REVIEW35 section 7, lines 228-233). The status check of the 20 cited or compared earlier nodes passed (line 228). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item J1.** Verdict: CORRECT (section J1). Statement change: no.

- Repair and where it landed: None required. Qualification of wording, recorded in a new remark `Read by a referee`: display (4) is an upper bound; its fourth term is the absolute switch error divided by b_*^m, using b_* = 4Mℓe^{-ℓ} > h = e^{-ℓ}, then ℓ^{14}e^{-ℓ(m+2)} ≤ ℓ^{14}e^{-ℓ(m+1)}. No step changed.
- Checked by the referee: The referee checked that the proof of `r-switch` (1) applies at j = m (N ≤ (2m+1)^2 ≤ ℓ^2, D_* = ℓ(m+1) ≤ ℓ^2/16, K = e^{-4D_*}, u = K^4, the four additive costs with coefficient sum at most 51ℓ^{10} < ℓ^{14}), the event inclusion at the enlarged thresholds, the polynomial coefficients 200ℓ^3 N and 400ℓ^3, the four logarithms giving -ℓ/250, and the endpoint log test log(10^7) < 16.2. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
