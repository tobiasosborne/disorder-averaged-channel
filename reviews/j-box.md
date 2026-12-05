# j-box

## Verdict

REVIEW23 summary table (line 10), item 4: "CORRECT. The finite-box antidegradability time (C6) and the all-strength non-EB witness (C7) on the plane." Detailed verification: §3 "A finite square eventually becomes antidegradable" ⟨1⟩1 (line 85), ⟨1⟩2 (lines 87-89), ⟨1⟩3-4 (lines 91-93), ⟨1⟩5 (line 95). Accepted statement 4, first part (line 144): "On every fixed finite connected open square box with J,σ>0 and N≥2 sites, each channel is antidegradable when σ|t| or σT is at least [N²B_N/((1-η)μc_N)]^{1/η}, with η=δ/2, B_N in (C5), γ,μ in C's finite-box step 2 and c_N in step 3. This holds for every subcode and gives Q=0. A one-site box is antidegradable from time zero. ... Earlier nodes used for the box are d-structure (a), (b), p-gap-measure (a), the finite-volume portion of p-rate steps 1-3, and one-site spectral averaging in p-gap-measure step 4."

## Repairs

None required. The node cites the finite-box off-level bound through j-late (a) (which collects the use of p-gap-measure and p-rate named by the referee); this routing is the transcriber's. The referee's wording of the antidegradability criterion (line 93, "agrees with the normalization-independent direction of the cited extension criterion") is followed in step ⟨1⟩4.

## Gaps

- The threshold is "deliberately conservative" (REPORT23) and box dependent; the proof uses a full symmetric-space lower bound in a fixed finite volume (line 95: "The proof uses a full symmetric-space lower bound in a fixed finite volume") and gives no radius uniform in the box size; on the infinite lattice no uniform positive lower eigenvalue is supplied (REPORT23).
- The constants γ, μ, c_N are defined by positive Gram matrices and are not evaluated in closed form.
- Myhr-Lütkenhaus Lemma 5 is used in the finite-dimensional extension-to-antidegradability direction (line 34); its proof is not verified by this record beyond the referee's statement.

## Checked

- REVIEW23 §6 (line 126): "A direct trace over word tensors on a 2×2 square matched all normalized partial-trace coefficients and gave range rank 100. The cubic grid Gram matrix had rank 20 by an exact rational determinant with its positive diagonal normalization removed."
- By hand: the tensor cube distance 3√2 γ/31 < γ/2 (line 89); the Hilbert-Schmidt operator norm 1/c_N of the right inverse (line 93); the bound for each term of (C5) (line 95).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
