# cx-band

## Verdict

Verdict table row 2 of REVIEW37 (line 10): "2. Leads, landings, frozen width, signed band | **CORRECT AFTER REPAIR** | ... The error in (7b) is absolute in plateau units." Section "First-correction components, §3.1", step 7 "Frozen transition" (line 96) and step 8 "Signed band" (lines 98 to 100: "This signed decomposition refines the comparison band of cf-band. It supplies neither the static first correction nor the limit of sqrt(d) I_d."). Accepted statement 5 (line 120).

## Repairs

Required by the referee, applied in the node: "Specify what is frozen": the area formula (7) holds for a fixed centre a and a fixed multiplier C_0 ("Neither evaluation integrates over the physical random path", line 96); the error in (7b) is absolute in plateau units (lines 10 and 98); the band integral (7a) is the signed integral over the stated central energies, landings and band (line 120). The node's statement parts (a), (b) and remark Repair. In the proof the referee's reference for the lead comparison is cf-leads (1) (the source report labels it (4); line 100).

## Gaps

- The static first correction (the order d^{-1/2} correction of the full-line squared-mark law) and the limit of sqrt(d) I_d(xi) with the joint lead and shear factors are not obtained (REVIEW37 line 100); recorded in the remark Scope and in cx-open.
- Formula (7) treats one frozen factor; freezing the centre, width coefficient and denominator under the band measure at first order would require a joint conditional limit (REPORT37 section 3.1 part 7).
- The definition of the full-line squared-mark cumulative function is given in one sentence of the report; the node's rendering is recorded in remark Reading (i).

## Checked

The referee evaluated (7) independently at a = 0 by differentiating the Gaussian Mellin integral at exponent zero: the right side is rho(0)[(log 2 - gamma_E)/2 - log C_0] (REVIEW37 line 96). This is an identity check at one value of a. The referee states the exponents in the lead and deep estimates (eta^{1/16} <= (n+2)^{-100}, (4+2h^2) eta^{1/8} <= n^{-10}, the power -363/2 with the logarithm, the final 10^6 H^30 d^{-7/2}) (lines 98 to 100); the referee reports no computation for this item.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
