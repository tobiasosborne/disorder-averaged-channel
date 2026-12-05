# j-small

## Verdict

REVIEW23 summary table (line 8), item 2: "CORRECT AFTER REPAIR. The perturbation formulas and all constants in (B1)-(B6) hold. The capacity definitions and truncation argument below specify the entropy convention for infinite output and the finite-output coding theorems to which the proof reduces." Detailed verification: §2 B "⟨1⟩1" (line 48), "⟨1⟩2" (line 50), "⟨1⟩3" (line 52-57), "⟨1⟩4-5" (lines 59-61). Accepted statement 2 (lines 136-140): the one-hop polar model (B1)-(B2) with common-isometry error at most 16a²; the information errors f_n(min(1,16a²)), f_{m_0}(min(1,16a²)); the signed first variations (B4), vanishing for the uniform code input and the uniform site ensemble; an actual degrading channel with full diamond error at most 1000 a² e^{2b} for |a| ≤ e^{-b}/8; the capacities obey (B5), including its lower test on any two sites of S; the window comparison with common-isometry distance 4JT/√3 and half-diamond bound min(1,2JT); and the enclosure J_W - u_n(16a²) ≤ Q ≤ J_W + u_n(16a²) + 2f_{5n+1}(z_2) with z_2 = min(1,(64+1000e^{2b})a²/2), the grid evaluation error f_n(ζ), and the order O_{b,n}(a²(1+|log|a||)); "Earlier nodes used for the one-hop expansion and field representation are d-hopping step 1 and d-memory (a), (d). The capacity estimates are proved here."

## Repairs

- The repair of item 2 is the capacity convention of j-definitions: the entropies of the perturbation proof have a finite-dimensional first system (REVIEW23 line 18); "The finite-dimensional coding theorem followed by the repaired continuity comparison of §1 gives exactly (B6)" (line 61). Every use of Q, of Shirokov's continuity bound and of Winter's modulus in this node cites j-definitions (d), (g).
- The referee's constants replace the report's where they differ: the polar correction in (B2) has norm at most 8a² (line 48); the degrading total 64+16K_1+3K_1² is at most 384/q², hence the advertised 1000/q² (line 57); the grid rounding error is at most sqrt(2)ζ/8 and normalisation at most a second copy (line 61).

## Gaps

- All results are fixed-b results: the factor q^{-2} = e^{2b} in the degrading estimate and the range |a| ≤ e^{-b}/8; the fixed-positive-a Bessel limit has b → ∞ and is not covered (REPORT23 §3 B first paragraph, §5).
- The window is covered only by the first comparison of (B5); the degrading map and (B6) are for an instant.
- The maximum J_W is a finite-dimensional optimisation that is not evaluated.
- Shirokov's Proposition 5 and Winter's Lemma 2 are cited as inspected (j-definitions); the Sutter-Scholz-Winter-Renner convention (Definition 3.1) is only the convention for approximate degradability (line 34); the proof of (B6) supplies its own bound.

## Checked

- REVIEW23 §6 (line 126): "It checked the formal degrading derivative on all matrix units of a 3×3 patch using exact field-vector inner products with the required structural identities. The latter is an algebra check, without a disorder quadrature." The checker also recovered the quadratic Taylor coefficients of the zero-hopping coherent information at n=1,2,3,4 and q in {0,1/2,2/3,1}.
- By hand (line 57): 64+16K_1+3K_1² ≤ 384/q² for K_1=8/q, q ≤ 1.
- The rounding bound sqrt(2)ζ/8 (line 61).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
