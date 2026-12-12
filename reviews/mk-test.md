# mk-test

## Verdict

REVIEW58 section 2, "§5A, 5B (finite-distance test) — correct" (lines 223 to 238), verdict table row 2a: "A bounded interval with exponentially decaying mean projection and nonzero marker gives `D_R(I) ≥ 1/(35000R²)` above the onset `R_0(C,w)` | 5A, 5B, 6A step 5 | **CORRECT**" (line 55). Statement A8 of section 6 (line 502): "Uses: A1, A5 (reproduced: `20π(.124)² < 1`, `3π/83 + .01 < .124`)" (A1 is me-spectral, A5 mk-marker); the node is `checked`.

## Repairs

None required (REVIEW58 section 3: "None is required.").

## Gaps

None stated by the referee. Section 5 (lines 409 ff.): the closest prior results are the periodic-case obstruction of Monaco, Panati, Pisante and Teufel and the non-periodic result of Lu and Stubbs (the referee: "a statement about what I know and what I fetched, not a literature search"); (5.1) is, in the referee's words, an explicit inequality at a finite distance that "I have not seen elsewhere".

## Checked

Section 2 (§5A, 5B): "⟨1⟩1 The multiplier `2(1−|n|/2m)_+ − (1−|n|/m)_+` is exactly `(1/m)·#{k ∈ I : k+n ∈ J}` for integer intervals of lengths `3m` and `m` centred together (re-derived), so its Schur norm is `≤ √3` per coordinate and `≤ 3` for the product. Commutator norm `≤` range × norm through the triangular-wave series (coefficient sum one). Truncation error of `∂_j P`: `(4C Σ_{n>R} n³ e^{-wn})^{1/2} ≤ √(24C) e^{-wR/4}/(1−e^{-w/2})² ≤ .01` for `R ≥ R_0(C,w)`. ⟨1⟩2 `‖∂_j Q'‖ ≤ 3πm`; `𝔠(Q') = 0` by the global frame; distance identity `‖P − Q'‖_2² = 𝒯(P) − 𝒯(Q) + 2‖(1−P)U(A')Q‖_2²`; `‖(1−P)U(W)Q‖_2² ≤ 𝓛_W` via `sin(πx/2) ≥ x`; `‖U(W) − U(A')‖_2² ≤ (π²/2)𝓔_W`. Re-derived. ⟨1⟩3 Cyclicity of `Ω`; `{G',D} = 2D²`, `G'D = −D(2Q'−1)` (re-derived); pure terms `≤ (H')²`, mixed `≤ 3(H')²`. Independent test of the three trilinear bounds on random finite matrices (`ref_algebra2.py`, 2000 cases, largest ratios `0.870, 0.726, 0.215 ≤ 1`; a check of the algebra). ⟨1⟩4 `|𝔠(P) − 𝔠(Q')| ≤ 20π(H')²`; `3π/83 + .01 = .12355 < .124`; `20π(.124)² = .9661 < 1`. 5B: with `W^*W = Q` the factor improves to `(π²/2)𝓔_W`. Re-derived." Section 4: `ref_algebra.py` (FLOATING / SAMPLED, finite matrices): rotation identities of 5A step 2 and 5B to `7e−15`; `ref_wannier.py` (FLOATING, Bloch calculation): the tail of an actual basis against the lower bound of 5B, `m² 𝓔_W ≈ 0.07–0.16 ≫ 2.9·10⁻⁵`. Finite matrices appear only as checks of identities and of code (section 4 closing sentence).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
