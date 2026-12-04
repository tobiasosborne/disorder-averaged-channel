# y-order

## Verdict

REVIEW19 summary table (line 8), item 2, last sentence: "The separate double limit of ordinary inverse rates holds at every $h>0$." Detailed verification: \S3, paragraph "§5 ⟨1⟩6" (line 86): "For every $h>0$, positivity gives $a_-(c')\ge r_A(h,\eta)-2\eta c'$ ... Taking $\eta\downarrow0$ at fixed $c'$ yields $a_-(c')\ge r_{A,0}$. For fixed $\eta>0$ choose $2\eta c'>2\log K_{2\eta}$. Use $Q_d(t)\le1$ in the Abel tail, and (11) for the floor. At the stated threshold ... the tail is at most $A_d(\eta)/2$. Thus $a_+(c')\le r_A(h,\eta)$ for all sufficiently large $c'$. Taking the $c'$ limits of both envelopes, then infimizing over fixed $\eta>0$ in the last bound, proves the claimed limits."; and paragraph "§5 ⟨1⟩4–5" (lines 82-84) for the necessary time signature of a strict gap. Accepted statement 3 (REVIEW19 \S7, line 159): "The proof uses the floor and time inequalities in item 2 and a-abel-rate or §8."

## Repairs

None required.

## Gaps

- The ranges: (a) every $h>0$; (b) and (c) $0<h\le20/237$ (REVIEW19 statement 3).
- The strict gap $r_{A,0}-r_+>0$ is not asserted to occur (REPORT19 \S5 step 5; REVIEW19 line 82: "a hypothetical $r_{A,0}-r_+=b>0$").
- The comparison with `g-joint` (fixed fraction as $h\downarrow0$) is a reference only (REVIEW19 line 84: "These are comparison references only"); it is recorded in a remark of the node and not used in the proof.
- REPORT19 \S8 is not transcribed (see `y-certified`).

## Checked

- The inner upper limit of $d^{-1}\log[P_d^*/O_d(c'd)]$ lies between $a_-(c')-r_-$ and $a_+(c')-r_-$ (testing a subsequence realising $r_-$), and the inner lower limit between $a_-(c')-r_+$ and $a_+(c')-r_+$ (a subsequence realising $r_+$) (line 86).
- Upper limit of $d^{-1}\log[O_d(cd)/P_d^*]$ at most $2\eta c-r_A(h,\eta)+r_+$ (line 82).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
