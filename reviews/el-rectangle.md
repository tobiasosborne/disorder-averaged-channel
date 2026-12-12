# el-rectangle

## Verdict

REVIEW56 section 1, component table (line 37): "Lemma 12 & Lemma 13 (physical rectangle contraction (25) and iteration (27)): CORRECT. Cutoff comparison, Cauchy-shift pointwise domination, 10000-step attenuation, and independent (U_in, V'_out) decoupling verified." Summary item 1 (line 18): every step of sections 1 to 10 "verified line by line". REVIEW56b section 5 item 5 (line 197) rechecks Lemma 12 step 2 and finds it exact; the final verdict table of REVIEW56b (line 36) confirms Theorem 17 CORRECT at phi = 0. Status in the node map: accepted. REVIEW56 section 4 gives no separate wording for the lemmas; the statement is the report's, with the verdict of the component table.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required."

## Gaps

REVIEW56 section 4 words only Statements 1 to 4 (Theorem 17, Corollary 18, Corollary 19, the obstructions); the statement of this node is the report's own, in the notation of the node. The hypotheses (n, m, r as in Corollary 11) are those of the report. REVIEW56 Question 2 (lines 64 to 77) says that the w-range enters Lemma 12 step 3 only quantitatively (quadratic exponent -81 r^2 v^2/(2 w^2) >= -1 uses w >= 2); this is not part of the node.

## Checked

REVIEW56 Question 5 items 1 to 3 (lines 144 to 155): Lemma 12 step 1 retains the filled mask (lambda = C_0/r <= min((2r)^{-1/2}, L_m^{-32})) and gives E U_m^2 <= 10^{-1980}; step 2 uses the slot event (failure <= r^{-10}) and the commutator bound (21) to give U <= (1 + 4/C_0) U_m and E U^2 <= 10^{-1900}; step 3 uses the pointwise domination p_mix >= (10^4 C_0)^{-1} p_0; step 4 iterates (21) 10000 times across shells of thickness l' = ceil(8/lambda) <= 9r/C_0 from 4r inward to r_{10000} >= 3.91 r > 2r; step 5 decouples U_in and V'_out (strictly independent, each with the original law, U <= 2U_in and V' <= 2V'_out by (21)). Lemma 13: C covered by at most 8 x 8 = 64 <= 100 subsquares of side at most r+1, contraction by 100 * 10^{-10} = 10^{-8} < 1/2. Question 3 item 5 (lines 113 to 117): p_mix(y)/p_0(y) >= e^{-1}(100 C_0)^{-1} > (10^4 C_0)^{-1}, the quadratic exponent >= -81/800 > -1, the Cauchy probability >= 1/(20 pi C_0) > 1/(100 C_0). Question 7 (line 209): Lemma 12 multiplier 4.47 x 10^{-224} < 10^{-10}. REVIEW56b section 5 item 5: with Psi_m = G_m Y_X, ||Y_C^* Psi_m||_2 = U_m/2, ||C'||_2 <= (4a'/lambda)||Y_C^* Psi_m||_2 = 4 U_m/(2 r lambda), and the factor 2 in S = 2i Y_C^* G Y_X gives U <= (1 + 4/C_0) U_m exactly. All of these are checks of constants and arguments, not sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
