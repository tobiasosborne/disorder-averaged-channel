# mf-launch

## Verdict

REVIEW57 section 2.1, row 1: "CORRECT". Section 3, paragraph "1B" (line 68): "The factorial bound (8a)^m/m! and the choice of two nonroot dwells with slopes ±1 are correct. The constant is assembled as follows: ... 256πJh^2e^{8a}. The two-site subseries gives sin^2(a√(1+z^2))/(1+z^2) with z=(v_j−v_o)/(2h), whose derivative in t averaged over z is the displayed integral; ∫sin(b√(1+z^2))/√(1+z^2)dz=π𝒥_0(b). The remainder is written out in repair R2." Final wording: statement A2 of section 7 (line 212), "Nodes used: none". Round 1 of at most 2.

## Repairs

R2 (section 4, line 170): the explicit remainder. For a>0 and 0<h≤1, with L=h^{-1/2}: dropping the Gaussian on [-L,L] costs ∫h^2|z|dz=h^2L^2=h; each of the four tails (two half-lines, regularised and not) costs 1/(aL)=√h/a. So each launch current is (Jh/√π)(π𝒥_0(2a)+ϑ_1)+ϑ_2 with |ϑ_1|≤h+4√h/a and |ϑ_2|≤256πJh^2e^{8a}; the count of four tails is the referee's (the report says "an explicit error" without writing it). Applied in step 2.5 and display (1) of the node; recorded in the remark *Repair*.

## Gaps

The referee's model line allows an induced patch; the statement A2 and the node are for the plane's four launch bonds and for every bond that does not contain o. Not part of A2 and not claimed by the node: the summary's "o(Jh)" form on compact subintervals, the pattern at negative times, the exact zero current at time zero.

## Checked

The assembly of 256π (line 68): prefactor 2J of the current, the Gaussian integral 2πh^2, for total length m the 4^m walk pairs of each split times the remaining simplex volumes, summing over the split to at most 4(2a)^{m-2}/(m-2)!, so 2J·2πh^2·Σ_m 4^m·4(2a)^{m-2}/(m-2)! = 2J·2πh^2·64e^{8a} = 256πJh^2e^{8a}; the two-site subseries and the Bessel integral. No computation was run for this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
