# cx-endpoint

## Verdict

Verdict table row 2 of REVIEW37 (line 10): "2. Leads, landings, frozen width, signed band | **CORRECT AFTER REPAIR** | Specify what is frozen, and restrict the landing estimate to the leading term. A uniform tail argument and the precise statement are given below. The error in (7b) is absolute in plateau units." Section "First-correction components, §3.1", step 5 "Analytic leads" (line 84; radius r_0 at line 86) and step 6 "Repair to the wording of the static assertion" (lines 90 to 94). Accepted statement 4 (line 119).

## Repairs

Required by the referee (step 6, lines 90 to 94), applied in the statement and proof of the node:

1. What is frozen: "In ch-plateau (4), freeze only the two endpoint tests on |E| <= 1, keeping the factor Z_E mu_E^m, the reference measure and the killed transition at their actual energy. Leave the integrand elsewhere unchanged." The node's part (c) and its definition of freezing. The change is o(d^{-1/2}) in units b^{d-1} d^{-2}, for the uncut mass and uniformly for cuts 2 rg_m <= s_h sqrt(d) z with z in a compact subset of (0,infinity), and for the normalised static fraction.
2. The landing estimate is for the leading term only: "changing m = d+j-1 to d in the leading prefactor and profile argument costs O(d^{-1}) after geometric summation, with the explicit bound and tail". The node's part (d): bound 32(1+P sup|F'|)(1+j)/d, sum divided by (1-b)^2, tail 5 b^{floor(d/2)+1}/(1-b). "An estimate on a landing-dependent unknown subleading term does not follow from the leading equivalent" (line 94); no such estimate is part of the node (remark Repair).
3. The uniform tail argument of step 6 (lines 92): uniformity on compact depth intervals by monotonicity, bound by a constant times b^j (d/m)^{5/2} for every j. Node step ⟨1⟩2, ⟨2⟩3 and ⟨2⟩6.
4. The radius r_0 = min(r_h/2, R_c/4, H^{-12}/4) for the full test divided by t, with the pool at the auxiliary compact [1,2] (line 86-88). Node part (b) and step ⟨1⟩1, ⟨2⟩5.

## Gaps

- No estimate on a landing-dependent subleading term (REVIEW37 line 94).
- No claim about the effect of the boundary conditions themselves on the static range: "It does not evaluate the effect of the boundary conditions themselves on the static range" (report, kept in step ⟨1⟩2, ⟨2⟩7).
- The accepted statement says "uniformly in the real shift and Z >= 0" and the proof says "uniform in slope and Z >= 0"; the node reads both as the real slope argument r (remark Reading (i)).

## Checked

The referee read step 5 and step 6 (lines 84 to 94) and states the probabilities and cut-offs of step 5 (2 upsilon_h q^{N/16}, h^{1/2} sqrt(L L_c) q^{(N-1)/2-N/16}, the factor exp((N+1)|E|^2/2) giving 2C q^{N/64} on |E| <= r_h). The referee reports no computation for this item.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
