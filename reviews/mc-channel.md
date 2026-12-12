# mc-channel

## Verdict

REVIEW57 section 3, paragraph "7A" (line 134): "⟨1⟩1, ⟨2⟩1: ... ⟨2⟩2: simplicity by rank-one perturbation, separability of each pinched term, the trace formula, the channel criterion and trace-norm convergence under full trace: no reality is used. ⟨1⟩2: (7.1), its symmetries, the vanishing at odd parity and the bound sqrt(Pi_ij Pi_kl): correct. ⟨1⟩3: correct ... ⟨2⟩1: ... ⟨1⟩4: the new proof of non-degradability is correct ... ⟨1⟩5: ..." The heading of the section is "§7 The long-time channel: correct" (line 132); the executive finding (line 13) counts the structure of the plateau channel (§7A) among the "self-contained new proofs, checked step by step and found correct". The statement is A9 of section 7 (line 226), in its final wording with repair R3.

## Repairs

R3 (line 172), order of limits in 7A ⟨2⟩1: fix a != b, a compact Lebesgue-null K in R minus {0} and eta > 0; (i) choose n so that the four costs sum to less than eta, fixing C = n^{200m}; (ii) on such a square the mixed gap measure of (a,b) is at most eta plus C times the return gap measure R_a; (iii) choose n' with K in {|g| > 1/n'} and 2 C C_*/n' < eta, then an open O containing K with 52 C M^2 n' |O| / k(n') < eta, so by the item (b) of section 4A the finite-volume mixed measure of O is at most 3 eta; (iv) pass to the plane by the open-set inequality for weak convergence. The node applies it in steps ⟨3⟩1 to ⟨3⟩4 of step ⟨2⟩3 of ⟨1⟩1, in place of the two sentences of the report that it replaces (quoted in the remark Repair of the node).

## Gaps

The proof of part (v) in the report is for a horizontal bond from o to e_1; the referee's A9 says every bond. The referee's list "Nodes used" for A9 is "d-structure; A1, A3, A4, A5"; the proof also cites the report's sections 2A, 3, 4A and 1A, which are those nodes (mf-estimates, mf-confinement, mf-convergence, mf-symmetry). The statements are ensemble statements on the plane; no sample-wise statement is made. Whether the spectrum is pure point is assumed in (iii), (v) and the channel property; it is known for sigma/J >= 11.249903 (A4).

## Checked

By hand, by the referee (line 134): the Hilbert-Schmidt trace of the commutator argument of ⟨1⟩4, in which X = [H, P_i] is deterministic of finite rank, Psi(X) = 0, the complementary kernel is Tr(P_k(v) X P_l(w)), and Tr(H(v) X H(w)) is affine in v_i with coefficient sigma <i|X H(w)|i> = -sigma J^2 deg(i) != 0 (recomputed); and, in ⟨1⟩5, Tr(Y Psi(Y)) = 4 E sum (Im z_lambda)^2 and the coefficient +-sigma J^3 sin(phi) of v_{e_2} in Im(conj(a_jo)(H^4)_jo). No program was run for this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
