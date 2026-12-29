# Campaign 8 · Four open results at the magnetic benchmark

29 December 2026. Four independent GPT-6.3-Astra provers were launched with persistent reasoning. This is the assignment record. All targets below are conjectural. The [previous returns](../campaign7/RETURNS.md) are working drafts. The [referee record](../REVIEW58.md) and [audit notice](../../../consolidation/audit/PENDING5.md) govern any use of earlier results.

Use the [original definitions](../campaign6/PLAN.md) on the infinite square lattice, with $K=-A_\phi+\lambda V$, $\phi=2\pi/3$, $\lambda=1/5$, independent standard real Gaussian $V_x$ and time $u=Jt$. Take the infinite plane first. A regular energy has an open neighbourhood of exponential dynamical localisation. Write $S$ for the exceptional energies. The [earlier windows argument](../campaign7/notes/windows.md) gives a proposed identification of $S$ by finite squares.

## 1. UPPER · Full mass and a sharp plateau asymptotic

Prove almost sure pure point spectrum and
$$
 D(R)=1-\mathbb E\sum_{\|x\|_\infty\le R}\sum_e|P_{\{e\}}(x,o)|^2
      =A_*R^{-a}+O(R^{-a-\delta}),\qquad A_*,\delta>0 .
$$
Determine $a$, test the range $1/3\le a\le1/2$ and aim for $\delta\ge1/10$. Identify the weights of the critical sectors. The upper bound must account for **all** continuous mass. Seek an unconditional power beyond $1/10$, aiming for $1/3$ if valid. Attack the missing input in the [current and transport test](../campaign7/notes/current-transport.md), the [first passing size estimate](../campaign7/notes/windows.md) and [MASS §13](../campaign7/proofs/MASS.md), alongside independent approaches.

## 2. CENTRE · Localisation through zero

Prove regularity at zero. Find the maximal connected regular interval containing zero, prove its Hall index is zero, enclose both endpoints and control the divergence of the localisation length. Test a half-width of $1/10$ and stability in the coupling. Examine the competing possibility of a double transition at zero.

Establish an actual estimate at zero. Candidates include $p_n(0)\le10^{-8}$ for one valid size in the [square test](../../../docs/finite-window-tests.md), sufficiently slow [Fermi moment growth](../campaign7/notes/fermi-growth.md), vanishing [current correlation](../campaign7/notes/current-transport.md) or $r^2D_r([-1/r,1/r])\le2^{-1200}$ for one integer $r\ge1$ in the [local plateau test](../campaign7/notes/second-moment.md). A vanishing marker alone leaves the regularity question open.

## 3. FOUR · Exact exceptional set and Hall staircase

Prove $S=\{-e_2,-e_1,e_1,e_2\}$ with $0<e_1<e_2$, explicitly separated enclosures and only the unit jumps $(+1,-1,-1,+1)$ up to orientation. Prove total variation four, exclude extra failures with zero net Hall change, and control localisation everywhere off $S$. Seek a common length exponent and four covering intervals of width $O(n^{-a})$ for the finite-scale survivors, testing $a\ge1/3$ and accounting for any logarithmic corrections. Attack upper counting independently of CENTRE. Start from [HALL](../campaign7/proofs/HALL.md), the [windows](../campaign7/notes/windows.md) and the [cost of separated failures](../campaign7/notes/quadratic-clock.md).

## 4. RANK · The whole instantaneous response

For every fixed Hermitian local probe pair prove
$$
 R^a K_{R,sR^2}(B,A)=\sum_{j=1}^4 w_j f_j(B)f_j(A)F(D_j s)+O(R^{-1/10})
$$
on compact positive $s$ ranges, with a matching plateau formula, $F(\infty)=1$, positive weights and dilations and control at early and late times. Prove that the four independent positive $f_j$ are the ordinary spectral averages at the specified critical energies in the [original conjecture](../campaign6/PLAN.md), normalised by $f_j(P_o)=1$. Establish the angular control and uniform integrability needed for the full Euclidean moment hierarchy, including $M_2(u)\sim C u^{1-a/2}$ with $C>0$. Resolve the [deterministic centre obstruction](../campaign7/notes/centre-obstruction.md) and the profile hypotheses in [CHANNEL](../campaign7/proofs/CHANNEL.md). Keep instantaneous limits separate from time means.

## What to check when the proofs return

Each author writes one report in proofs/ under the name above, with optional small exact checks in checks/. Each must supply hierarchical Lamport proofs, justify earlier draft inputs or label the dependency, and distinguish a proof at this benchmark from a conditional implication or an obstruction to a method. A rigorous refutation at the benchmark takes priority over defending an unsuccessful conjecture.

1. **Counting versus mass.** If FOUR gives a finite deterministic $S$ and localisation elsewhere, the continuous part vanishes. Indeed a countable subcover of regular intervals carries only pure point spectrum on a common probability-one event, and a continuous measure gives zero mass to a finite set. This argument supplies no power of $R$.
2. **Centre versus counting.** If zero is regular, a nonempty reflection-symmetric exceptional set in the middle window contains a pair. Still require an independent exclusion of further points in every window, including Hall-silent ones.
3. **Transport versus the sharp exponent.** If RANK gives $M_2(u)\sim C u^{1-a/2}$ for $0<a<2$, the time mean is asymptotic to $C T^{1-a/2}/(2-a/2)$ by integration. The [draft transport estimate](../campaign7/notes/current-transport.md) then yields every upper exponent $\beta<a/2$ with $\beta>0$. Obtaining the full $a$ from that route requires an improvement. At $a=1/3$ its choice $p=6$ gives $\beta=1/10$.
4. **Matching amplitudes.** Once full mass holds, the plateau with $B=A=P_o$ equals $D(R)$. Hence the two proposed positive leading asymptotics must have the same exponent and $A_*=\sum_j w_j$. Verify this at the plateau before comparing it with the large-$s$ limit.
