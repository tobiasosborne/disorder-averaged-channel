# sp-annealed

## Verdict

CORRECT AFTER REPAIR. REVIEW45 verdict table, row 9 (line 17): "CORRECT AFTER REPAIR | State the comparison for annealed masses and attribute the Gibbs principle to the earlier record. Equation (14) applies directly to the whole lattice at arbitrary disorder." Section 7 (lines 141 to 177), steps 1 to 3. Accepted statement 9 (section 9, line 237): "At fixed $J,\sigma,\eta>0$, on the Gaussian full square lattice, $Q_d^{\rm A}(y)\le A_{d-1}(\eta)\le4Q_d^{\rm A}(y)$ with $y=\eta/(2\sigma)$. The log difference is at most $\log4$, and the rates agree with $r^{\rm A}(h,y)$ in 7.1, bounded below by $2\operatorname{arsinh}(\eta/(4J))$. The half-plane cost is $-\log Q=\inf_{\nu\ll\mu}[\operatorname{Ent}(\nu\mid\mu)+\mathbb E_\nu(-\log q_d)]$, with unique optimizer $q_d\,d\mu/Q$. Dividing by $d$ and taking $d\to\infty$ gives the same rate. Earlier nodes used: a-abel-rate (d, e), with a-slab for its quantities, and statement 1 for the improved lower endpoint. The entropy identity is independently proved, with r-variational (b) for prior attribution."

## Repairs

(1) "State the comparison for annealed masses": applied as part (a) of the node, $Q^{\rm A}_d(y)\le A_{d-1}(\eta)\le4Q^{\rm A}_d(y)$, with the positivity $q_d(v)>0$ and the log difference in $[0,\log4]$ (section 7 step 1, line 143). (2) "Attribution repair" (section 7 step 3, line 159): "The Gibbs identity and optimizer already appear in r-variational (b), applied to boxes. [...] The calculation in step 2 applies the same principle directly to the plane at arbitrary $h>0$ and fixed positive width, using the existing a-abel-rate to take the limit. The entropy identity itself is prior. [...] The entropy proof is direct, with r-variational for attribution." Applied in the Repair remark of the node; r-variational is not a dependency of the proof. (3) The chain comparison (ch-plateau, ch-marks) is a comparison only: the chain base in ch-plateau is $2Mh\Lambda(0)$ (the referee's wording), whereas the report writes $2Mh\lambda_{\max}(\Gamma)$.

## Gaps

Not proved and not claimed: a large-deviation principle for the tilted laws, a minimizing deterministic crossing profile, equality of the rate with a fixed-disorder zero-width localization length of the plane, a single optimal neighbourhood, a transfer of the chain's optimizing energy or bridge law to the plane. The equality of rates is annealed: it is not asserted for individual realizations or for square or strip observables that lack the rotational symmetry.

## Checked

Hand verification in section 7 (lines 143 to 159): the symmetry of the four half-planes; the straight path $\langle(d,0)|H^d|o\rangle=(-J)^d$ with lower powers vanishing, hence $q_d(v)>0$; the identity cost $=-\log Q+\operatorname{Ent}(\nu\mid\nu_*)$, also for infinite cost; finiteness of both terms at the optimizer ($q_d/Q\le1/Q$, $-q_d\log q_d\le1/e$). No computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (realization-wise bound, positivity, q_d ≤ 1, half-plane limit at y = η/(2σ)): CORRECT; no change.
