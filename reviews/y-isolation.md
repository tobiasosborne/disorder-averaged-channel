# y-isolation

## Verdict

REVIEW19 summary table (line 9), item 3: "Whole-spectrum isolation obstruction: **CORRECT**. For every fixed $h,\eta>0$, the isolated-level plateau mass is superexponentially small in $d$, uniformly in $L\ge d$. The rank-perturbation assertion is for compact-band crowding with the stated rank threshold." Detailed verification: \S4 (lines 92-113), paragraphs "§6 ⟨1⟩1" (line 94), "⟨1⟩2" (line 96), "⟨1⟩3" (lines 98-107), "⟨1⟩4" (lines 109-113). Accepted statement 4 (REVIEW19 \S7, line 161): "Hence the uniform lower inverse rate is infinite. On an event of probability at least $1-G_0e^{-p_0n/8}$, every energy in $[-K,K]$ has two distinct levels within $4\delta$ after every Hermitian perturbation of rank at most $r$ if $p_0n/2\ge3r+2$. For one diagonal per column at $L=d^2$, $d\ge\sqrt{400/p_0}$ suffices. Dependencies are b-inputs (a)–(b) and s-energy (b). The compact-band proof is direct. The relative isolation loss at $L=d^2$ in the confinement range also uses item 5's box floor."

## Repairs

None required.

## Gaps

- The result concerns separation from all levels, including levels with negligible endpoint weight; it "leaves open a comparison that discounts levels with negligible endpoint amplitudes" (REPORT19 \S6 end, line 231); REVIEW19 line 113: "The event only concerns full-spectrum gaps."
- The rank statement is for compact-band crowding with the rank threshold $p_0n/2\ge3r+2$ only.
- The relative statement (d) of the node uses the box floor of `y-quadrature` (REVIEW19 statement 4, last sentence), which is a statement in the confinement range $0<h\le20/237$.
- REPORT19 \S10 (third and fourth paragraphs) on what is there instead is recorded in remarks of the node.

## Checked

- Five-site tile: central term of $(\widetilde H-e)\psi$ vanishes at the interval centres by $4h^2/D-4h^2/D=0$; neighbours by $D(h/D)-h=0$; leakage norm at most $4h(2h/D)\le\delta$; tiles sharing a side have disjoint residuals (line 94); five-site tile residual checked by the independent script (line 131).
- $\mathbb Ee^{-Y}\le\exp[-p_0n(1-e^{-1})]$; $p_0n(1/2-e^{-1})>p_0n/8$; rank-$r$ interval counts change by at most $2r$; multiplicity at most $r+1$; threshold $p_0n/2\ge3r+2$ (line 96).
- $1-20e^{-25/4}>.96$; $q(K)=e^{-(b+1)}<1/2$; the integral $4Me^{-(b+1)d}\int_0^\infty(1+y/U)^{-s'd}dy=4MUe^{-(b+1)d}/(s'd-1)$ (lines 98-107).
- $\lfloor(2L+1)/5\rfloor\ge L/5$; thresholds for (14); $1/(s'd-1)\le2$ for $d\ge2$; $p_0n/2\ge8L\ge6L+5$ at $L=d^2$ with $d^2\ge400/p_0$ (lines 109-113). Selected integer threshold inequalities rechecked by the independent script (line 131).
- Closed-form two-pole ratio $\Delta_e^2/(\Delta_e^2+4\eta^2)$ (line 113; REPORT19 \S9 item 3).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
