# o-counterexamples

## Verdict

REVIEW24 verdict table, row 4 (line 10): "**CORRECT**. Both refutations hold. Pure point type guaranteeing injectivity and the general Markov interpretation of $-K$ are **WRONG**." Row 5 (line 11) for the close-hop part: "The uniform per-word hopping rescaling is **WRONG**, as witnessed by the close-hop example." Detailed audit: §3 paragraphs "⟨1⟩4. Infinite pure point example" (line 68) and "⟨1⟩5. Open square" (line 70); §4 paragraph "⟨1⟩7. Close-hop obstruction" (line 82). Accepted statement 4 (line 125) and the sentence on two reverse hops in accepted statement 5 (line 131). The referee corrects "kernel" to "generator" for $\Pi_V-I$ in summary item 4 (line 13).

## Repairs

- "kernel" to "generator" for $\Pi_V-I$ (REVIEW24 line 13): applied in part (c) and recorded in the remark *Repair*.
- Close-hop example: the referee uses an interior hop and its reverse at separation $1/N^2$ and notes the ratio tends to zero and is below $1/2$ for $N\ge10$ since $\pi^2<10$ (line 82); applied in part (d).

## Gaps

- Part (a) "asserts no exceptional event of positive Gaussian probability on the infinite lattice" (REPORT24 §5 step 4); "Neither that test nor the example settles almost-sure injectivity under the localized Gaussian law" (REVIEW24 line 68).
- The plaquette is a four-site system and says nothing about the sign structure of $K$ on the lattice.
- The referee proves the close-hop obstruction to a uniform-in-schedule leading coefficient; the fixed-parameter $o(1/N)$ statement of `x-pl-ko` (g)(iv') remains valid (line 82).

## Checked

- REVIEW24 §5 (line 87): the referee's exact-arithmetic script, by orthogonal projection onto the commutator kernel of the four-site Liouvillian, gives $K_{(0,0),(1,1)}=1/16$ independently of the tensor-inverse calculation; the author's script reproduces $1/16$ with rational plateau matrices.
- REVIEW24 line 70: the two positive gaps differ ($\sqrt8J,\sqrt{20}J$), so all four sums of coordinate eigenenergies are distinct; $p=2J^2/(\Delta^2+4J^2)$, inverse off-diagonal $-p/(1-2p)=-2J^2/\Delta^2$, product $1/16$.
- REVIEW24 line 68: discrete Wronskian argument for simple eigenvalues of $-JA_{\mathbb Z}+\operatorname{diag}(n^2)$; the eigenvalues of the second axis are exactly $c\mathbb Z$; parity makes the diagonal expectation of $d_{(1,0)}-d_{(-1,0)}$ vanish.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
