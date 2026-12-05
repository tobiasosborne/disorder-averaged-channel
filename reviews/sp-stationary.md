# sp-stationary

## Verdict

CORRECT AFTER REPAIR. REVIEW45 verdict table, row 3 (line 11): "CORRECT AFTER REPAIR | Uniqueness concerns the original conjugate-boson contour. The odd equations and the limits of contour uniqueness are specified below. The constrained time phase has a separate classification." Section 3 (lines 48 to 65), steps 1 to 6. Accepted statement 3 (section 9, line 225): "On a finite patch, for $\Im z,\Im z'>0$, the marked integral in (4) is exact and convergent on the full original contour of conjugate commuting fields with independent Berezin partners. The origin is its only stationary body there, the formal stationary odd variables vanish there, and the real-part Hessian has eigenvalues $2\Im z,2\Im z'$, each $2N$ times. [...] The whole-contour uniqueness has exactly the scope in 3.4." Earlier nodes used: a-slab (a), f-superfield (a, b), f-stationary (b-d, h), f-density (1) if the plateau formula is included.

## Repairs

(1) Contour of the uniqueness: the report's statement that the bare positive-width action "has a unique physical stationary point" is repaired to the original conjugate-boson contour $(p,\widetilde p,q,\widetilde q)=(p,\bar p,q,\bar q)$ for all $p,q$ (section 3 step 1, line 50, and step 2, lines 52 to 57): applied in part (b) of the node, with the radial derivative (2). (2) Odd equations (section 3 step 3, line 59): the nilpotent-ideal argument; applied in part (c) and in step 3 of the proof. (3) Deformations and corrected scope (section 3 step 4, line 61): a compact deformation of the contour preserves the value of the integral and can pass through a nonzero holomorphic critical point, "This disproves any deformation-invariant uniqueness interpretation. It gives no steepest-descent decomposition, intersection numbers or saddle weights"; applied in part (d), in step 4 and in the Repair remark of the node: the node says that the origin is the only stationary body on the original contour, and does not exclude complex saddles off it. (4) The fixed-time sphere classification (section 3 step 5, line 63) and the matched manifold (step 6, line 65) are separate from the energy-contour statement: parts (e) and (f) of the node.

## Gaps

Not proved and not claimed: any steepest-descent decomposition, intersection numbers or saddle weights for the marked integral; any statement on complex saddles off the original contour. The CPA remark (section 3 step 3 of the report) is a closure condition whose historical test used matched-variance uniform disorder (referee, step 4); its numbers were not refereed. The referee: "The matched phase and density are earlier results, and the local cutoff expansion does not by itself yield the global matched approximation at fixed $J/\sigma$." Part (f) of the node restates results of f-stationary and f-density.

## Checked

"C.2's deterministic floating-point counts $417,63,43$ at $E=0$ were reproduced" (section 3 step 3, line 59): the numbers of clean eigenvectors of the open $43\times43$ square with $|e|\le\eta/2$ at the three widths; floating point, no certificate. The $43$ exact zero clean energies follow from the $43$ pairs $j+k=44$ in the separable cosine spectrum and strict monotonicity on $1,\dots,43$ (an exact argument). $N-1=1848$ and the signature $(1848,1848)$ on $43^2$ are arithmetic from f-stationary (d) (section 3 step 6, line 65). The radial derivative, the Hessian eigenvalues and the Stokes argument were checked by reading.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP1 (part (d), deformation through an arbitrary nonzero critical point): CORRECT; no change. The referee's alternative wording of the Scope remark was offered and not substituted.
- SP2 (parts (a), (b), normalized energy mass and Goldstone modes): CORRECT; no change.
- SP3 (the remark "Not refereed", four items): (i) CORRECT AFTER REPAIR (historical attribution: the 0.53 and 0.133 of NORTH_STAR §2 versus the M06 row 0.52546 and 0.13776 ± 0.00297 and the archived M01 value 0.13249 from 1,024 draws; uniform W = 8); (ii), (iii) CORRECT; (iv) the equivalence holds on connected patches, and the claim that a single chosen intensity has zero counting mass is FALSE at N = 1 (unit atom) and holds for N ≥ 2. The remark is reworded: heading and first sentence say what was refereed and the verdicts, followed by the referee's replacement text for (i) to (iv). It stays a remark.
- SP4 (parts (f) and its proof; step 1, step 2.2, the 3(N−1) count): CORRECT AFTER REPAIR, with a change of the statement. The density claim fails on disconnected patches (two isolated sites give an atomic expected counting measure). (f) now begins "For this part let Λ be connected", and the plateau sentence is the referee's (integral over Δ of l_o Σ_{x ∈ Λ∖B_R} l_x w(l), w the expected eigenray counting density of f-density (1)). The first line of the proof of step ⟨1⟩6 is the referee's, with the sentence on the smooth compact interior cutoff of f-stationary (h). No change to the phase quotients or their count.
