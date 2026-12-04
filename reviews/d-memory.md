# d-memory

## Verdict

REVIEW17 summary table (line 12), item 6: "CORRECT. Both composition expansions, the plateau idempotence defect, the dilation and minimality assertions, and the two perturbative convolution equations follow." Detailed verification: §6 "Steps 8.1–8.3" (line 134), "Step 8.4" (line 136), "Step 8.5" (line 138). Last accepted statement (§8 item 9, line 173): "For σ>0 the field Hilbert space L²(P), constant unit vector 1 and controlled group U(t) of §8.1 realize the channels and the fixed-field intervention process. The minimal one-time Stinespring environment is the closed span of the slices U_ij(t;v), of dimension one at t=0 and countably infinite at any t≠0 on the lattice. The minimal common pure-environment dimension is countably infinite, and the specified controlled group with system interventions is cyclic in the stated reducing sense. On bounded u=σt intervals, the solution through first order of the convolution equation of §8.4 is D_0(u)+hD_1(u) with diamond error at most (8hu)²e^{8hu}/2. On diagonal trace class the equation of §8.5 with differentiated kernel −2h√π J_1(2a)𝓛 has solution within r(a,h)+(8√π ha)²e^{8√π ha}/2 of the projected channel, for fixed positive a=Jt."

## Repairs

None required.

## Gaps

- The referee: "This verifies minimality in the stated reducing sense for the specified controlled group" and the report: "data about a collection of one-time channels alone do not prescribe a unique multi-time process"; the node adds the hypothesis that the reducing subspace contains the vacuum Ω (otherwise {0} would reduce), a reading of the transcriber.
- The convolution equations hold "through degree one in h"; "the error given there pertains to the solution through that order" (line 136). Nothing is asserted beyond first order or beyond bounded u intervals.
- The population equation is for populations after preparation and readout in the site basis; the microscopic equation includes coherences (line 138 and report).
- The node cites d-hopping for r(a,h), the coefficient 𝔭(a) and the offset decomposition of step 6.2.

## Checked

- Verification by the referee that differentiating the coefficient equations once gives k_j + k_j*B_0 equal to the arguments of 𝓘, with D_0(0)=id, D_1(0)=0, D_0'(0)=0, D_1'(0)=L_1, and the inverse series bound (4U²)^j/j! (line 136). Analytic; no numerical check.
- The Dyson remainder: terms of total order at least two are bounded by (8hu)²e^{8hu}/2 (line 136).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
