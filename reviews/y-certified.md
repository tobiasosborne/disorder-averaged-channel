# y-certified

## Verdict

REVIEW19 summary table (line 8), item 2: "Certified disorders and time windows: **CORRECT**. The explicit coarse comparison uses $0<h\le20/237$ and $\varepsilon>2\log K_0-\theta_0/2$. The all-tolerance equivalence is a conditional statement at each such fixed $h$. The separate double limit of ordinary inverse rates holds at every $h>0$." Detailed verification: \S3 (lines 69-90), paragraphs "§5 ⟨1⟩1" (lines 71-76), "⟨1⟩2–3" (lines 78-80), "⟨1⟩4–5" (lines 82-84). Accepted statement 2 (REVIEW19 \S7, line 157): the Abel floor for all $h,v>0$; for $0<h\le20/237$ the ratio (11) with the explicit width and threshold on lines 169-175 of REPORT19; the all-time bound $Q_d(t)\le D_dP_d^*$ and (12); the equivalence of (*) for all tolerances with the ordinary-window property and with $r_-=r_+=r_{A,0}$; "the comparison uses h-certificate, h-spatial (c), h-floor (c) and a-abel-rate or §8."

## Repairs

None required. The node keeps the referee's reading of the statement: the all-tolerance equivalence is conditional (it does not say that any of the three properties holds). The threshold in the ordinary-window conversion for $\varepsilon>b$ is the referee's (line 80).

## Gaps

- The comparison (11) is the coarse one: $\varepsilon>2\log K_0-\theta_0/2$; the all-tolerance statement at fixed $h$ is NOT PROVED (summary table item 5; `y-conjecture`).
- Step ⟨1⟩3's remark "A lower bound on the mass at the final instant does not follow" is kept in the node as a scope remark.
- REPORT19 \S8 (the positive-width limit) is not transcribed; the referee reports (lines 88-90) that it agrees with accepted `a-slab`, `a-abel-rate` and with REVIEW12; the node cites those. The referee notes that \S8 "can also be used independently of the earlier slabs by retaining these identities and the floor from §5 ⟨1⟩1".
- The node depends on `y-comparison` only for the definition of the comparison at tolerance $\varepsilon$.

## Checked

- Wronskian identity $\langle u_{j+1},g_j\rangle-\langle u_j,g_{j+1}\rangle=G_{oo}(iv)$ and the rms envelope $K_v^j$ from $K_v^2=q_vK_v+1$ (line 76); the independent script of REVIEW19 verified the conjugate Wronskian on a rational $5\times3$ rectangle (line 131), an identity.
- $\alpha=ch^{s_0}[1-.4536(h/h_0)^{2/7}]$ is increasing in $h$ and $2.693851\,\alpha(h_0)<.999887$ (line 71); REVIEW12's deterministic script rerun, $.999886<2.693851\,\alpha(h_0)<.999887$ (line 131).
- The report's $v=\frac12\sqrt{4h^2\sinh^2[(\varepsilon+\theta_0/2)/2]-1-4h^2}$ lies strictly between $0$ and the positive width solving $2\log K_v=\varepsilon+\theta_0/2$ (line 76).
- $D_d\le128d^2$, $\log d\le\sqrt d$, $4u\le e^u$ for $u\ge4$; threshold $\max\{d_b,1,16/b^2,2\log256/b,4/b\}$ ensures $2D_d\le e^{bd}$ and $4bd\le e^{bd}$ (line 80).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
