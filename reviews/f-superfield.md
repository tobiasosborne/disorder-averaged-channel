# f-superfield

## Verdict
Accepted. REVIEW3 table line 8: "(18), its unmarked contact term, and the face cofactor: Correct as written. The marked Berezin Gaussian differentiates the determinant with the sign and orientation of the required cofactor." Line 9: "(19), time rescaling and Ward identities: Correct as written." Line 10: "section 8 symmetry of (19): Correct as written. The indefinite combined form describes the unconstrained hopping, and the two time constraints leave its separate branch stabilizers." Line 16: "(22), exterior-square cancellation and its use: Correct as written. Cauchy-Binet excludes the same eigenvector index. This is the same-level exclusion almost surely in the Gaussian model." Text: section 2 (lines 53-57) and section 3 (line 77).

## Repairs
Section 3 (line 77): "Two distinct eigenvectors at a deterministic degenerate eigenvalue can contribute, so read 'same level' in the almost-sure simple setting." Applied in the statement part (g) (reference to the remark), in proof step <1>9, and in the remark Repair.

## Gaps
- Statements about the symmetry (c) are for the kinetic and interaction forms with the insertions treated as sources; the referee notes the real form depends on the odd reality convention (line 57).
- (22) does not remove nearly parallel same-band local weights of the original single retarded-advanced population (line 77); see f-target.
- The representation supplies no inequality on sums over growing supports (report's own statement).

## Checked
Lines 53-57, by reading: the ordering convention giving +1 for the odd integral, the cofactor C_ox(K) = det K (K^{-1})_{xo}, the nilpotent translate exp(-sum bar chi_i chi_i d/d l_i), the cancellation of the time deltas against the insertion factors when rescaling by sqrt t, the Ward operator (Q(|phi_i|^2) = bar phi_i chi_i, Q(bar chi_i chi_i) = - bar phi_i chi_i), Q(phi_x bar chi_o) = chi_x bar chi_o - phi_x bar phi_o, the mass identity and its resolvent sign, the integration by parts factor -i sigma^2 (tau_i^+ - tau_i^-) (in the report's notation, now varsigma), the continuity equation, the one-hop contribution -J^2 sigma^2 t^4/6 per neighbour and the cancellation of the clean higher-hop terms in the fourth-order displacement moment. Line 77: Cauchy-Binet on the Gram matrix of two columns of G gives (22). No numerical computation.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
