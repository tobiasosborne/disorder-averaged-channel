# d-plateau

## Verdict

REVIEW17 summary table (line 7), item 1: "CORRECT. The signed edge expansion, explicit volume-uniform remainder, norm constant, site tests, coherence law and five-pinch channel all follow." Detailed verification: §3 "Steps 4.7–4.9" (lines 77-81) and the paragraph on (4) (line 81). First accepted statement (§8 item 3, lines 155-161): "For 0<h≤2^{-64} set p=√π h/2 ... Then ‖Φ_∞−Δ−p Σ_e S_e‖_◇ ≤ D(h) on the lattice and uniformly on all finite induced patches ... Also D(h) ≤ h/100 for 0<h≤2^{-512}. The distance to Δ is within D(h) of 4√π h on the lattice and of √π h max_i deg(i) on a patch. A site of maximal degree realizes the leading norm without a reference. The approximation is the channel (1−8p)Δ + 2p Σ_{j=1}^4 B_j ... The leading output on an ordered bond coherence E_ij is p(E_ij+E_ji). Other off-diagonal matrix units have zero leading output, and both statements have trace-norm error at most D(h)."

## Repairs

None required. The node follows the referee in the statement (line 77: "(4) has slack and is valid uniformly").

## Gaps

- The leading constants are for h ≤ 2^{-64}; D(h) ≤ h/100 only for h ≤ 2^{-512}.
- The referee does not recount the offset-triple numbers 81^6 and (2n+1)^6 beyond saying they are upper bounds because each of the three other indices lies in the corresponding square around the anchor (line 77).
- The idempotence defect of the plateau is another node (d-composition); a second plateau term of order h²ℓ is a conjecture of the report's author (REPORT17 §11 item 2), not refereed.

## Checked

- Scripts rerun by the referee (REVIEW17 §7, lines 142-143): the edge script returned "81 matrix units, 12 edges, center trace norm 8, factorial identity through k=9: exact"; the matching identities on all 81 matrix units of an open 3×3 patch (identities for the leading edge map only).
- D(h) ≤ h/100 for h ≤ 2^{-512}: 1+K_* ≤ h^{-1/32} at the endpoint; the three terms of D/h are at most 2^{67} h^{7/32}, 2^{133} h^3 and 8√B_* 81^6 h^4; tail ratio at most (83/81)^6 h^{1/8} < 1/2 (line 81).
- Norm: the two CP sums have column square Σ_i deg(i) P_i, norm at most max deg; a site gives orthogonal outputs Σ_{j∼i}P_j and deg(i)P_i, trace norm 2 deg(i) (line 79).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
