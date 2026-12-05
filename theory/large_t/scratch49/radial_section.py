from pathlib import Path
p=Path('../REPORT49.md');s=p.read_text()
t=Path('radial_tables.log').read_text();t=t[t.index('| $Jt$'):t.index("{'scheme'")].strip();pos=t.index('\n\n')
a=t[:pos];b=t[pos:].strip()
part='''### 4.1 Sampled reference and cost

**NUMERICS.** Open $25^2$, centre $(12,12)$, $R=10$ with $R=1$ as a signal-size control. We diagonalized 4,096 independent Gaussian Hamiltonians and evaluated the launched column at eleven times. The fourth column is a different observable on the same fields. The enlargement check uses 96 independent $33^2$ fields paired with their central $25^2$ restrictions.

'''+a+'''

The patch change is below 0.001 through $Jt=10$ in the sampled test, including twice its paired SE, and below 0.01 at every time shown. At 12 and 16 the $10^{-3}$ target must be read as a *finite-patch* comparison. Two finite volumes do not enclose the plane.

**Physical profiles.** In C, $K=16$, $D_{\\rm cap}=4,3,2$ on shells $0$–$2$, $3$–$6$, $7$–$12$. In F, $K=20$, the caps are $5,4,3,2$ on shells $0$–$1$, $2$–$4$, $5$–$8$, $9$–$16$. Set $D=1$ outside in both cases. Both run $\\delta=0.25$ with clipped active diamonds. C* uses the same prepared tensors as C and the F angular algorithm. At $Jt=1$ C already uses its full radial cap through shell 9 and dimension one thereafter. At 8 it uses the full profile, 450,944 stored real site entries. F uses 1,144,040 at 8. The active site arrays include zero entries and the field dimension on empty sites. A smaller control, $K=12$, caps 3 through shell 2 and 2 through shell 6, forces $P_{10}=0$ at every time. Its $P_1(8)$ at angular cap 8 was 0.92114. We excluded this zero-escape construction from the profile selection below.

### 4.2 Profiles at the requested absolute errors

**NUMERICS.** The last two columns give the cheapest *tested* physical and angular profile with positive contracted normalization, nonnegative estimate, and $|P_{\\rm PEPS}-\\bar P_{\\rm ED}|+2\\,\\mathrm{SE}_{\\rm ED}<\\epsilon$. This is a descriptive margin, not a simultaneous confidence band. The number after the profile is its measured cost in full ED fields. One field (both detectors, eleven times) averaged 0.15494 single-core CPU seconds. For a PEPS at one displayed time we charge the evolution to that time and both readouts plus normalization. The other times' readouts are extra for a whole curve. Cost rankings are specific to these implementations and host timings. Selecting a passing profile after comparing against ED gives no independent accuracy guarantee or minimum-rank theorem.

'''+b+'''

For a concrete reading, C/16 at $Jt=8$ used $D=(4\\times3,3\\times4,2\\times6)$ and $\\chi=(16\\times3,9\\times4,4\\times6)$, where “value × count” starts at shell zero. After that, both have dimension one. It gave $0.0069824$ versus $0.0064631\\pm0.0000607$, using 18.81 CPU seconds of preparation and 4.69 of readout. Its error 0.000519 is larger than the equal-cost iid one-SD scale 0.000316. For the entire set of runs the CSV gives the actual profile at every time, both angular profiles (normalization and detector), both observables, timing, field equivalents, iid SD scale, and a realized plain cross-check (first $\\lfloor\\mathrm{cost}\\rfloor$ fields minus the disjoint remainder). The C* and F angular cap need not saturate on early outer shells. A cap of 8 can stay at 8 on many lengthening rings. Decrease of $D$ does not force a decrease of $\\chi$. [Profiles and costs](scratch49/radial_comparisons.csv)

![Measured escape and diamond bond profiles](scratch49/radial.png)

**NUMERICS, error attribution.** On 512 fresh coupled fields we also ran the same gates without virtual truncation. At $Jt=8$ on the whole square, changing the Gaussian-field step from 0.125 to 0.25 changed $P_{10}$ by $-0.0009613\\pm0.0000264$. At step 0.25 restricting the square to the C diamond changed it by $-0.0028292\\pm0.0000776$. Replacing continuous Gaussian coordinates there by the 16-level spectral law changed it by only $+0.0000056\\pm0.0000694$. The resulting untruncated C-model value was $0.0024211\\pm0.0000788$. Thus C/16's closeness to the exact Hamiltonian partly cancels the physical discretization error with virtual approximation error. Its approximate **squared norm** was 0.03895; its normalized $P_1$ was 0.87952 against 0.71210. With precisely the same PEPS, C*/16 gave $P_{10}=0.0050623$, a change of 0.00192 due solely to how the ring was contracted. At $Jt=16$ the C diamond alone costs $0.01782\\pm0.00044$ against the full square with the same step. A larger local Hermite basis would leave that loss in place. In F, the no-virtual-truncation prediction at 8 was $0.0048463\\pm0.0001367$ while F/16 gave 0.021939 and a squared norm of 0.2695. Both stages matter. No measurement here uniquely apportions the entire remaining error between state truncation and observable contraction.

The preliminary noncanonical periodic compression was worse: at $Jt=8$ with the C state, caps 8 and 16 gave $P_{10}=-0.000203$ and $-0.1120$. These are signed approximate contractions of a positive observable, retained as failures. Even the canonical sweep occasionally gives a negative small signal. Reading a singular-value discard at one site as a probability error would miss this behavior.'''
if '<!-- radial results -->' in s:
    s=s.replace('<!-- radial results -->','<!-- radial-begin -->\n'+part+'\n<!-- radial-end -->')
else:
    a=s.index('<!-- radial-begin -->');b=s.index('<!-- radial-end -->',a)
    s=s[:a]+'<!-- radial-begin -->\n'+part+'\n'+s[b:]
p.write_text(s)
