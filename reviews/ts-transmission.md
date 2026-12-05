# ts-transmission

## Verdict

REVIEW41 verdict table (line 9), summary item 3, "Contacted transmission and deterministic cuts": **CORRECT**. "The first-moment estimate is uniform over the closed upper half-plane. The clipped product holds in every finite open strip with the indicated column separation." Detailed verification: proof audit sections "⟨1⟩1. Mean transmission, §3.1" (lines 22-33) and "⟨1⟩2. Deterministic resolvent, §3.2" (lines 35-37); accepted statement 3 (lines 196-207).

## Repairs

- None required. The referee makes explicit: the lower bound B_inv(g) >= e^{-x_W}/W through the min-max principle and the reciprocal norm (line 24); that 1 - 20e^{-25/4} > 24/25 by truncating the exponential series at degree 12 (e^{25/4} > 500; line 26) and K_t = (24/25)(K_0-5)^s; that K_t > 8 h^s D_0 gives q_0 < 1/(2 D_0) <= Lambda/2 (line 31, used in step <1>1 of the node); the existence of the contacted inverse at zero height and Fatou (line 31); that the Poisson kernel is nonnegative of integral one so no continuity modulus in E is needed (line 33); and, for the cuts, the identities R^I_{ba} = R^L_{ba}(I - ihR^I_{aa}) and R^L_{ba} = (I - ihR^L_{bb})R^{LR}_{ba}, also for a = b (line 37). Where the node writes 24/25 it follows the referee; the report writes .96, the same number.

## Gaps

- The referee audited the statement for fixed W >= 2 and h > 0 only; no width- or disorder-uniform claim.
- The node's step <1>8 (one interval) writes out the product of the three norm bounds (1/zeta, 1 + h/zeta, 1 + h/zeta) that the referee lists (line 37); it is the transcriber's expansion of that sentence, not a separate referee step.

## Checked

Author: `theory/large_t/scratch41/check41.py` (one thread, low priority): the two successive geometric cut identities and the signed contact-removal factors on two interior intervals of a rational 2x14 ladder; both real transmission singular values on the whole ladder, via the characteristic polynomial of 4[g^t g + (g^t g)^{-1} + 2I]^{-1} equal to the square of that of t^* t (because 4/(e^{2x} + e^{-2x} + 2) = 1/cosh^2 x), exact arithmetic. Referee (lines 145-154): reran it and ran `theory/large_t/review41_scratch/check_review41.py` (exact rational complex solve on a width-two rectangle). The referee: "These are identity and constant checks. The analytic proofs establish the distance limits." The checks do not make the node `checked`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
