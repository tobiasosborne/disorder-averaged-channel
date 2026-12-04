# p-gap-measure

## Verdict

REVIEW15 verdict table, row 1 (line 7): "CORRECT AFTER REPAIR. The constants and convergence claims stand. Complete the exceptional-energy argument for the marked chart and the measurability and signed-measure passage in §3 below. The zero-frequency atom is allowed to have zero mass." Audit of §3 steps 1-3 in review §1 (lines 15-23), steps 4-7 in review §2 (lines 25-48), step 8 in review §3 (lines 50-68). Accepted statement 1, first part (line 127): the finite-patch mass of (2) is at most C_*/n; R_a(I) ≤ 2C_*/n + 52M²n|I|/k(n) for Borel I ⊂ {|g| ≥ 1/n} on finite patches and the lattice; each landing's averaged signed gap measure is Π_{xa}δ_0 + f_{xa}(g)dg with f_{xa} ∈ L¹; "The argument is self-contained and recovers the spectral plateau formula in f-intensity (b)".

## Repairs

- Step 4 (marked chart, review lines 27-35): treat the exceptional v_a at spec C and the removable poles; derive the marked measure first for nonnegative Borel integrands; principal-minor Jacobian on the regular domain; null zero set of the multiaffine determinant. Applied in step ⟨1⟩4 of the node and recorded in the remark Repair (i).
- Step 7 (review lines 46-48): the count of at most two regular preimages over all ordered indices, the Borel chart partition. Applied in step ⟨1⟩7, remark Repair (ii).
- Step 8 (review lines 52-56, 58-64): extension by the diagonal on the complement without bonds, strong resolvent convergence, measurability, polarization, weak convergence of products, the direct proof of the atom Π_{xa}. Applied in step ⟨1⟩8, remark Repair (iii).
- Step 1 total cost (54+8h²)/n² (line 19) and step 5 constant 2^14 h²/n (line 37; the referee adds "The stated 2^15 h²/n is valid"): applied in steps ⟨1⟩1 and ⟨1⟩5, remark Repair (iv). The node's claim in step ⟨1⟩5 is the proved 2^14 h²/n; the report's 2^15 h²/n is kept as the value entering step ⟨1⟩6, as in the report and in the referee's step 6.

## Gaps

- No spectral-type assumption is made, but nothing is said about the mass of a punctured interval near zero uniform in the volume: "A possible concentration of nonzero finite-box gaps at zero under weak convergence is compatible with (3), and there is no exchange of the volume and large-time limits at general disorder" (review line 68). The benchmark estimate of f-target stays open (review line 121).
- The atom at zero is allowed to have zero mass (line 7).

## Checked

- Author's exact rational script (theory/large_t/scratch15/check_local.py) rerun by the referee: open 5×5 Schur reconstruction, marked ratio Jacobian, root derivative and bond polynomial pass (review line 117).
- Referee's script (theory/large_t/review15_scratch/check_exact.py): on a 2×2 square the map from opposite-corner potentials to the ordered energies 1, 3 has two regular preimages, with the same nonzero Jacobian from determinant and projector derivatives (line 118). Identities only; no sampling.
- Step 6 count: 4·2^8·2^8·7 = 1,835,008 < 2^21 (line 39); step 5 constant: 64·2(4h)²·8/n = 2^14 h²/n (line 37).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
