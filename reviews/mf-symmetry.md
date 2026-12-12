# mf-symmetry

## Verdict

REVIEW57 section 2.1, row 1: "CORRECT" ("Populations even in flux and in time, full square symmetry on the plane; every plateau bond current vanishes in the mean; launch currents ...; other currents ..."). Section 3, paragraph "§1 Symmetries and currents: correct" (lines 62 to 70): "1A ⟨1⟩1" (line 64) and "1A ⟨1⟩2" (line 66) are checked step by step. The final wording is statement A1 of section 7 (line 210): "These are statements about ensemble means; they fail per sample. Nodes used: dictionary; the magnetic atomic identity (A3)." Round 1 of at most 2.

## Repairs

None required for this statement. (Repair R1 of section 4 concerns the frame of a coherent separation and belongs to mc-diamond; R2 concerns the launch current and belongs to mf-launch.) The node follows the referee's A1 and leaves out of the statement what A1 does not list (the covariance of the directed bond pattern, the circulation and the moment of the currents of the report's 1A ⟨1⟩2); the remark *Scope* of the node records them with the referee's restriction (line 66).

## Gaps

The statement is an ensemble statement: evenness in the flux fails per sample (line 64). The statement about a circulation is restricted by the referee to reflection-symmetric circuits; on an asymmetric patch only the vanishing of each plateau bond current survives (line 66). The referee does not claim that the ordinary windows of B(t) converge entrywise off the diagonal; that is statement A9 (node mc-channel).

## Checked

Line 64: S=diag((-1)^{x_1+x_2}) anticommutes with A_φ on every induced patch (bipartite) and commutes with the diagonal, so H_φ(-v)=-S H_φ(v) S; in the Landau gauge conj H_φ(v)=H_{-φ}(v); hence the per-sample identities p_t(x;φ,-v)=p_{-t}(x;φ,v), p_t(x;-φ,v)=p_{-t}(x;φ,v) and, after averaging over the symmetric law, the population identities; entries of B(t) between opposite parities are odd in t. Line 66: sign of the current checked by B_oj=-iJt conj(a_jo)+o(t), j_{o→j}=2J^2t>0; oddness in t, evenness in φ; rotations preserve the flux, reflections reverse it, equal flux means equal up to a site gauge. Line 70: script symmetry_check.py (5×5 patch, φ=2π/3, σ=2.3, t=1.7): identities (i) to (iii) to rounding, continuity residual 1.2e-10, plateau currents of v and -v cancel to 3e-17 while the largest single-sample plateau current is 0.035. This is a check of identities on one patch, not a proof.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
