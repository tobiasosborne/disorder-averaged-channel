# i-hop

## Verdict

REVIEW18 summary table (line 8), item 2: "**CORRECT AFTER REPAIR**. Equation (9) holds. The qualification on the plateau is a restriction on the particle sector and localization input." Detailed: \S3 $\langle1\rangle3$ (line 51): "For the hard-core transfer the limiting integral is exactly (9), with plateau $\pi f(c_0)=(\sqrt\pi/2)\ee^{-c_0^2/4}$." One-sided and return-loss steps: \S2 (line 39) and \S6 item 7 (line 131). Accepted statement 2 (REVIEW18 \S6, lines 99-104).

## Repairs

- Plateau scope (\S1 lines 21-32; \S6 line 90): the infinite-volume two-sided plateau uses (L), in the sectors of the cited theorem; fixed patches and patches in the box need no input. Node: statement (b), remark Repair.
- The return-loss lower bound is "unconditional" and independent of (L) (line 39: "This return-loss bound applies independently of (L)"). Node: statement (c).

## Gaps

- Hard-core bosons in $D=2$: no infinite-volume two-sided plateau.
- No numerical triple for (L).
- The step "$\varepsilon=2b/d_*$, $r=b^2/d_*$ work" is one sentence in the report; the node writes out the cancellation of the first-order residual.

## Checked

- \S3 $\langle1\rangle3$ (line 51): parallel row fixes outside bits; variance-two conditioning row with cost $2[|\mathcal S|(2L+1)^D]^Nh^{1/3}/\sqrt\pi$; eigenvalues $O_z(h)$ from $E_X$, gaps $h$ times the gaps of the block; normalised first inverse correction $\varepsilon=2b/d_*$, $r=b^2/d_*$; large-$|z|$ majorants integrable.
- \S2 (line 39): the return-loss bound: the other incident rows and the third rows are nonparallel to the selected row, at most $4DN+2$ third rows, rectangle costs at most $2K'h\,K'h/\pi$ or $2K'h\,\delta/\pi$ per row; "$h(K'+1)\le\delta/2$ gives $d_*\ge\delta/2$ and $G_*\ge2h$, so the term inside the last parentheses of the displayed bound is $4b/\delta+3b^2/(h\delta)$"; "Taking $h\to0$ at fixed $K'$, then $K'\to\infty$, yields the stated lower coefficient for $1-\Pi_{XX}$."
- Exact scripts: geometry only (line 84).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
