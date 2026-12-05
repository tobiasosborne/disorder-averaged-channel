# ts-contraction

## Verdict

REVIEW41 verdict table (line 10), summary item 4, "Jointly tested transfer and Abel rate gain": **CORRECT AFTER REPAIR**. "The block estimate holds with its printed constants. The rate proof below gives the ordinary-to-Abel cut calculation at the claimed constant." The repair concerns the rate proof (see ts-gap), not the block estimate. Detailed verification: proof audit "⟨1⟩3. Block contraction, §3.3" (lines 39-55); accepted statement 4, first half (lines 209-214).

## Repairs

- None to the block estimate. The referee makes explicit: the Fourier computation 16H int e^{-j a_0 v t^2/4} dt = 32H sqrt(pi/(j a_0 v)) <= 1/8 (lines 41-46); that S_I is the endpoint argument of the Fourier calculation of q-gap steps <1>1-2 (line 41); the smoothing of the input by P^{k_s} before the tested word is drawn, and the inverse-map relation e^{-S} dtheta = e^{S} dphi giving the symmetric push-forward and tail 2e^{-4H} (line 49); that L_I(E, zeta) is fixed because it depends on the word and the deterministic complex energy only (line 49); the large-displacement bound 4 B_s R_s D_c^{k_s} C_T e^{-H} <= 1/4 and the total 3/8 <= 1/2 (lines 51-55); "The averaging order is essential" (line 55).

## Gaps

- The estimate is a bound on a positive kernel acting on e_E, not on the physical resolvent. The referee does not claim more.
- The node's description of the block kernel as the b_H-fold composition of the kernel (3) of q-rate with the weight on the integrand is the transcriber's reading of "multiply the real path integrand by L_I" (see the node's Reading remark); the referee's audit uses it as in steps <1>1 and <2>1 of the node.

## Checked

Author: `check41.py` reproduced the Fourier coefficient 32/sqrt(2^16) = 1/8 independently. Referee (lines 145-154): `review41_scratch/check_review41.py` checks the angular Jacobian and inverse-map relation in a singular-vector basis, and the Fourier majorant, the tilted Gaussian coefficient and the cut constants. Identity and constant checks; they do not make the node `checked`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
