# j-zero

## Verdict

REVIEW23 summary table (line 7), item 1: "CORRECT. Exact zero-hopping capacities for an instant and an ordinary window, including their late-time equivalents." Detailed verification: §2 A "⟨1⟩1-2" (line 42) and "⟨1⟩3-4" (line 44). Accepted statement 1 (line 134): "At J=0, let q=e^{-σ²t²} for an instant or q=√π erf(s)/(2s) for an ordinary window of s=σT, with value one at zero. Put L_n(q)=D_KL((1+(n-1)q,1-q,...,1-q)/n || unif_n). The receiver channel is degradable and (Q,P_priv,C,C_E)=(L_n(q),L_n(q),log n,log n+L_n(q)). For n>1 the quantum and private rates are positive at finite disorder time. As the disorder time tends to infinity they are asymptotic to (n-1)e^{-2σ²t²}/2 for an instant and (n-1)π/(8s²) for a window. With (n-1)q ≤ 1/2, the error of L_n(q)=(n-1)q²/2 is at most 2[(n-1)³+n-1]q³/(3n). All rates are zero for n=1. Earlier nodes used for the proof are none."

## Repairs

None required for the mathematics. The capacity conventions of j-definitions (REVIEW23 §1 ⟨1⟩2) apply: the referee notes (line 20) that "The receiver of A has finite support, so the finite-dimensional private coding theorem applies directly".

## Gaps

- The late-time equivalents are as the disorder time tends to infinity (line 44).
- The private rate uses the finite-dimensional private formula of Winter-Yang (7), cited in words (REVIEW23 line 33).
- The report's earlier-node list for A is empty; the referee agrees (line 134).

## Checked

- REVIEW23 §6 (line 126): an independent cyclic phase-Kraus representation gave the exact Schur multipliers, environmental spectra and purified-output spectra at n=1,2,3,4 and q in {0,1/2,2/3,1}; at q=1/2 the coherent informations for n=2,3,4 are (3/4)log 3 - log 2, (1/3) log 2, (5/8) log 5 - log 2. The checker also recovered the quadratic Taylor coefficients.
- REPORT23 §4 item 1: normalisation at q=1 and q=0 (closed form).
- Not checked by a computation: the optimality of I/n and the asymptotic equivalents beyond the stated remainder.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
