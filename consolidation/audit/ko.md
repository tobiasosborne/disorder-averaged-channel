# Audit of the transcription, prefix ko (REPORT40, REVIEW40)

Sources: `theory/large_t/REPORT40.md`, `theory/large_t/REVIEW40.md` (statements A to D of section 7 and the written-out repairs of sections 2 to 5 taken as the final wording), `consolidation/NODE_BRIEF3.md`. Compared: `nodes/ko-{inner,walk,plateau,bridge,open}.tex`, `reviews/ko-*.md`, `consolidation/rename/ko.md`, `consolidation/dagrows/ko.md`, and, for the dispositions, `nodes/x-pl-ko-open.tex`. Status in `\nodehead` equals NODEMAP and dag.md for all five (accepted, accepted, accepted, accepted, open). Every `\nref` names an id of NODEMAP; the dependency list of each node equals the set of nodes cited by `\nref` in statement and proof, and equals the dagrows row. `in-ko` occurs only in remarks, so it is not a dependency. No dependency on an unrefereed node: all dependencies are accepted or input in dag.md. Nothing in an accepted node's statement lacks referee support except the item recorded under "Unresolved" 1.

## ko-inner: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| Setting, "$\mathcal S_H=\mathcal S_{H}$" | REPORT40 §2: `S=-i ad H`, `S_K=-i ad K` | tautology, no definition of $\mathcal S_H$ | C | corrected: "$\mathcal S_H$ (that is, $\mathcal S_K$ with $K=H$)" |
| Setting, "No other mode of convergence is asserted anywhere in this node" | REVIEW40 A: "In finite dimension the convergence is in norm of the maps" | the sentence contradicted part (b), which (correctly) asserts operator-norm convergence in finite dimension | C | corrected: exception added |
| step ⟨1⟩9, sub-step 2: positive output $Y$ | REPORT40 §3.2 ⟨1⟩6 (`Y`, rename table) | $Y$ is also the detector in the Setting and in (d): one symbol with two meanings in one node | C | corrected: written $\mathsf R$; rename table updated |
| remark Reading (4) | REPORT40 §3.2 ⟨1⟩5 writes `B_t(u)`, `B_\infty`; `B_*` for the generator is the referee's (REVIEW40 §2, line 50) | wrong attribution ("the report also writes $B_\ast$") | C | corrected in node and in `rename/ko.md` |
| remark Source, "not in full" | REPORT40 §2: "I consulted the local full text ..., specifically pp. 1–3, including (19)–(31)"; REVIEW40 §1: "I read the full text of the relevant sections ..., pp. 1–4, including (19)–(31)" | "not in full" is the transcriber's inference and is not in either source | C | corrected: the two sources quoted, no inference |

Checked and faithful (no difference): the Setting; displays (1), (2), (3), (4) with $C_\ast$, $\mathsf B_\ast$, $m_\ast$, $z_j$, $k_\ast$, $n\ge\max(4,D,Dh,1/h)$ and all constants of steps ⟨2⟩1–5 ($2(1+Dh^2)/n^2+2B_\ast/n^2+2B_\ast e^{-n^2/2}$; $(2n+Dh)\sqrt{k_\ast}=hz_{m_\ast+1}/2$; $1/(4hn)$; $1/(4Dhn)$; $(n+1)z_{m_\ast+1}/4$; $4\sqrt{(D+1)(n+1)}z_j^{2m_\ast+2}$; $M^l(4n/z_j)^{l-1}$; $2(Dh)^2m_\ast^3/n$; $3n+Dh\le4n$; $4\sqrt{2(D+1)}8^{m_\ast}n^{2m_\ast+1}z_j^{m_\ast+2}$; $D2^{2m_\ast}(m_\ast+1)$), (5), (6), (7) with the referee's form $(1-r)[(4DJ+\sqrt2\sigma)t+2\nu]$ and the samplewise population bound $(1-r)[(2D+\sqrt{2D})Jt+\nu]$, (8)=(7a) and its extension to $[0,T]$.

Particular points.

1. Topologies. (b): weak operator topology of Hilbert–Schmidt maps, under $\nu=0$ or (6) on $L^2(\Omega;\mathfrak S_2)$, with (6) holding at almost-sure pure point type and for a free group action with finite vertex fundamental set and invariant law (so $\mathbb Z^2$, every $J,\sigma>0$, every finite graph, every finite $\nu\ge0$); operator norm in finite dimension: all as in statement A. (c): trace norm on each fixed trace-class input, under almost-sure pure point type, lattice range $\sigma/J\ge11.249903$: as in A. (d): temporal mean square (8) over $[T,2T]$ and $[0,T]$ (extended boundedly), every graph, without (6): as in A. The clause "whenever the ordinary limit of (b) holds" in (c): pure point type implies (6) (step ⟨1⟩6, sub-step 1), hence (b), so the clause is automatic and the strength of (c) is neither raised nor lowered against A. Left as it is. No other mode of convergence is asserted.
2. Sub-step ⟨2⟩4 of step ⟨1⟩9 (the explicit lower bound). The bound $4e^{-\nu}J^2/(2|\mathsf E|J^2+|\Gamma|\sigma^2)$ and its constant are in REVIEW40 §2 (line 54, "More explicitly, Cauchy–Schwarz and Jensen bound this quadratic form below by $4e^{-\nu}J^2/(2|\mathsf E|J^2+|\Gamma|\sigma^2)$") and in statement A. The expansion of "Cauchy–Schwarz and Jensen" is the transcriber's, flagged in the proof and in the remark *Supplied in transcription*, and not in either source. Supplied lines, verbatim, for the owner: "Since $\mathcal D_V$ is self-adjoint and fixes $H$, $\langle H,\mathcal D_VX\rangle=\langle H,X\rangle=\operatorname{Tr}(HX)=-2J$, so Cauchy–Schwarz gives $\|\mathcal D_VX\|_2^2\ge4J^2/\|H\|_2^2$; and $\|H\|_2^2=\sum_xV_x^2+2|\mathsf E|J^2$ has expectation $|\Gamma|\sigma^2+2|\mathsf E|J^2$, so Jensen for the convex map $s\mapsto1/s$ gives $\mathbb E\|\mathcal D_VX\|_2^2\ge4J^2/(2|\mathsf E|J^2+|\Gamma|\sigma^2)$." (I read these lines; they reach exactly the referee's constant. Whether the owner accepts an unrefereed expansion inside an accepted proof is the owner's decision; see Unresolved 2.) The factor $e^{-\nu}$ comes from the quadratic-form bound $e^{-\nu}\mathbb E\|\mathcal D_VX\|_2^2$ stated by the report and referee.
3. Part (g) against the verdict table: "(a) FALSE as a full-channel identity with a population matrix ... On general bounded-degree graphs at positive $\nu$, the unconditional temporal mean-square theorem is accepted. An unconditional ordinary limit in that generality is open." The node says: the claim is false as a full-channel identity (population formula preceded by site pinching annihilates $X=\mathsf m_{xy}+\mathsf m_{yx}$, the limit does not; counterexample a finite graph with an edge, in particular a finite open square, as REVIEW40 line 54), and on a general bounded-degree graph (d) is what is established, ordinary limit at positive $\nu$ not proved, recorded in `ko-open`. The claim quoted as $\mathbb E[\Pi_Ve^{-\nu(1-\Pi_V)}]$ is the display (1) of `x-pl-ko-open` (a). Matches; no extra assertion.
4. Source and provenance: the node says the same-site estimates are already in `cu-gap` (b)–(c) (the repair of REVIEW40 line 30), the extensions listed as in REVIEW40 line 157, and (Source remark, now corrected) the level of reading as in the two sources. "(20) to (26) give the Brownian-bridge representation" is as in both.

## ko-walk: faithful

All of (8) to (12) are identical to REPORT40 (8)–(13) and statement B, including $c_\ast=4/\pi^2$, $K_c=[2(C_c/12+B_c)c_\ast^{-3}+(C_c/2)c_\ast^{-4}+2C_c/\pi^2]/(4\pi)$, the error $K_c/(m_cs)^3$, the error $(2C_c+K_c+3a_c/2)p_\ast$ for $p_\ast=z/m_c\in(0,1]$, the contrast error $|\epsilon|^3/[m_c^2(1-|\epsilon|/m_c)]$ for $|\epsilon|<m_c$ uniformly in $z\ge0$ ($z=0$ a limit in positive Laplace frequency), $m_c\ge1/(1+2\mathsf q)$. (10): $I_c(0)=m_c^{-1}[A_c/2+2B_c(1/2-2/\pi)]$ identical in report, referee and node. With $m_c=1,A_c=8,B_c=2$, $C_c=12$: $I_c(0)=6-8/\pi$, memory amplitude $12/(8\pi)=3/(2\pi)$, static expansion $1-2\mathsf q+(6+8/\pi)\mathsf q^2$, mean rate $12\mathsf q^2$, remainder $2\cdot8^j\sqrt{(2j+1)!}\,\mathsf q^{j+1}$, $j\ge0$: all identical to REPORT40 §4 ⟨1⟩5 and statement B. The memory-density leading term $(A_c+2B_c)/(8\pi m_c^2s^2)$ is as in B. Part (e) says that claim (b) of `x-pl-ko-open` is proved for the two-hop bond walk only and that the microscopic diffusivity assertion and the window at $\sigma/J=2.309$ are not proved: matches verdict row 2 and REVIEW40 line 84. The node says nothing is taken from arXiv:1809.04341: consistent with REPORT40 §2 ("the random-conductance expansion [is a] project result") and no citation of the paper in §4. Not refereed material inside the statement: none.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| none | | | | |

## ko-plateau: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (f) (1), "with a bound not uniform in the volume" | REPORT40 §5 ⟨1⟩3 and REVIEW40 line 101: "The sample lower bound need not be uniform in the disorder" | the source says the lower bound is not uniform in the disorder; non-uniformity in the volume is not said | C | corrected: "with a sample lower bound not uniform in the disorder" |

Checked and faithful: (a) $\mathcal T_{a_0}\ge a_0^2/[a_0^2+(2DJ)^2]I$, strong decrease to $\Pi_V$; (b) the form, $\Pi_V[I+(\lambda-1)\Pi_V]^{-1}=(\lambda+\mathcal K_V)^{-1}\mathrm{proj}_{\mathsf S_V}$ (14); (c) bounded inverse iff $\Pi_V\ge cI$, with the necessity direction from REVIEW40 line 99; (d) finite Gaussian graphs and the clean $4\times4$ torus, multiplier $a_0^2/(a_0^2+4J^2)$, excess $4J^2/a_0^2$, mode $(\pi/2,0)\in\ker\Pi_V$; (e) $\eta=s/2$, $r_\ast=J(\eta/16)^2$, $a_\ast=r_\ast\sqrt{\eta/8}$, $T_\ast=\log(8/\eta)/a_\ast$, $m_0=\lceil\max(8eJT_\ast,\log_2(64/\eta),1)\rceil$, $\alpha=\eta/(16T_\ast)$, and (15) $\ge\frac12\operatorname{erf}(\alpha/(\sqrt2\sigma))^{(2m_0+1)^2}$, the sub-step constants ($\eta/8$, $\eta/4$, $3\eta/8$, $5\eta/8$, $(4JT_\ast)^m/m!\le2^{-m}$, $8\cdot2^{-m_0}+2T_\ast\alpha+e^{-a_\ast T_\ast}$). Part (f) against the verdict row: "(c) FALSE as a bounded whole-space inverse limit in arbitrary volume, and false as an ordinary whole-space resolvent for arbitrary real samples ... The ordinary whole-space strong-resolvent formulation on the Gaussian lattice is an injectivity question": the node's (1), (2) and last sentence say exactly this; counterexample is the clean even $4\times4$ torus of REVIEW40 line 101. The remark *Scope* says §5 makes no use of the source paper: REPORT40 §5 has no citation of it.

## ko-bridge: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| Setting, "maximum degree at most a finite $D\ge1$" | REPORT40 §2 (finite $D$); $D\ge1$ appears only in REVIEW40 line 124 for the lower bound | hypothesis $D\ge1$ imposed on all parts | C | corrected: $D$ finite; part (e) needs an edge and takes $D\ge1$ |
| (e), second sentence | REVIEW40 line 134: "Its positive real zeros are discrete for each $N$ and their union over $N$ is countable. Thus the channels differ for every $N$ at each fixed $a>0$ outside that countable set." | quantifier order: node had a countable set depending on $N$; the referee has one countable set (union over $N$) valid for every $N$ | C | corrected to the referee's order: "for each fixed $b\in(0,1/2]$ there is a countable set of values of $a>0$ outside which the channels differ for every $N\ge1$" |
| step ⟨1⟩5, sub-step 4 | same | not marked as a claim of the referee's text outside list D | C | added: "this claim is in the referee's text and not in the list D of §7" |
| remark Repair, last sentence ("The report's statement (g) ...") | REPORT40 §6 has no statement (g); the consistency with the accepted fixed-path asymptotic is the referee's, REVIEW40 line 118 | wrong attribution | C | corrected to the referee's statement and place |
| remark Source, "not in full" | as for ko-inner | inference not in the sources | C | corrected: the two sources quoted |
| remark Check, "(18)–(20) are proved for every bounded-degree graph with an edge or without" | REPORT40 §6; REVIEW40 line 124 (lower bound requires an incident edge) | overstated for (19), a lower bound that needs an edge and a range | C | corrected |

Checked and faithful: (16); (17) with $2m/[N(N+1)]+(4m^2-2m)/[(N+1)^2\delta_\ast]$ and the factor $b/(2\pi^2)$; (21), (22); close hops: $S_N\le2/N^2$ against $4/(\pi^2N)$, ratio $\pi^2/(2N)<1/2$ for $N\ge10$, $b=N$: $e^{-2/\pi^2}$; (18) $4b(1+\log N)(2L+4L^2)e^{2L}/(\pi^2N^2)$ (every $N\ge1$, every matrix unit, volume-free; not asserted in induced trace norm); (19) $ab/(96\pi^2N^2)$ for $0<b\le1/2$, $0<a\le[4608D^2(1+\log N)]^{-1}$, $N\ge1$, with intermediate constants $1/[2(N+1)^2]$, $4b/(2\pi n)^2$, $b/(3\pi^2N^3)$, $1/(8N^2)-1/(27N^3)>1/(16N^2)$, $ab/(48\pi^2N^2)$, $(u+u^2)e^u-u\le3u^2$ for $u\le1/3$, $48bD^2a^2(1+\log N)/(\pi^2N^2)$; (20) $\min\{2,4(2Le^L)^{1/2}(\pi/b)^{1/4}\}$ for $b>0$, $N\ge0$, with $Le^L\sqrt{\pi/b}$, $2Le^L\sqrt{\pi/b}$, and the sufficient $b\ge\pi[4\sqrt{2Le^L}/\varepsilon]^4$. The remark *Scope* restates the `o-truncation` bound $\min\{2,4b(L+2L^2)/(\pi^2N)\}$ and $ab/(10\pi^2N)$ for $0<a\le10^{-5}$, $0<b\le1$, as in REPORT40 §6 ⟨1⟩5 and REVIEW40 line 136. Part (g) against the verdict row 4: "(d) FALSE as a uniform per-hop rule or an exact channel replacement, and false as a universal linear-in-$b$ necessity": the node's (1), (2), (3) correspond. The source of the representation: the node says the bridge representation is Kurečić–Osborne's (20)–(26), (27)–(29) expansion, (30)–(31) Lindblad approximation, and that the residual-mode formula, per-mode compensation error and comparison bounds are project work; REPORT40 §2 says "per-mode compensation error ... are project results", REVIEW40 §1 "the residual-mode formula follows directly from finite Gaussian characteristic functions and a summable hopping expansion". Matches.

## ko-open: faithful

Odds: (a) 55%, (b) 40%, (c) 55%, (d) 60%, attached to the sentences marked Conjecture, as in REPORT40 §8; the targets and the obstruction wording match §8; the referee's lines quoted in the provenance are verbatim (lines 7, 8, 105, 145 of REVIEW40). The claim in the remark *Relation* that `o-open` (a) has estimate 55% for $\sigma/J\ge11.85$ and (b) 40%: checked against `nodes/o-open.tex`. The node's display numbers (18), (20) of `ko-bridge` and (15) of `ko-plateau` are the node numbers (rename table).

## Review records

`reviews/ko-*.md`: the line numbers of REVIEW40 cited (rows 7, 8, 9, 10; sections 2: 22–60, 3: 62–84, 4: 86–105, 5: 107–145; statements 161, 181–201, 203–219, 221–245; lines 20, 30, 32–36, 54, 60, 99, 101, 103, 105, 118, 122, 124–134, 136, 138, 145, 149–157) were compared with the file; all agree. The verdict quotations agree with the verdict table except for the position of the bold markers on "(a)", "(b)", "(c)", "(d)", which are inessential. No review file needed a change.

## Cross-references to other reports

None in the form "REPORT2 (10)". The report cites nodes by id (`o-inner`, `o-walk`, `o-inverse`, `o-truncation`, `o-counterexamples`, `x-pl-ko`, `cu-gap`, `p-gap-measure`, `z-threshold`, `x-am-strong`, `p-pointwise`, `o-open`); each id exists. The proof of ko-inner cites `o-inner` (3), (4), steps 2–4 and `p-gap-measure` (3), steps 4, 5, 7 as the report does; I did not recompute those displays (they are in nodes of other prefixes).

## Unresolved

1. `ko-bridge`, part (e), second sentence and step ⟨1⟩5 sub-step 4 (countable exceptional set of $a$). It is stated as the referee states it (REVIEW40 line 134) but it is not in the referee's list D of section 7, which gives only the lower bound (19) "refuting exact averaged-channel equality". Whether it may stand in an accepted statement is the owner's decision; I have marked the origin in the proof.
2. `ko-inner`, step ⟨1⟩9 sub-step 4 ("Supplied in transcription"): the three lines quoted above are the transcriber's; the bound they prove is the referee's. If the owner wants the proof to contain only referee-supplied text, replace the lines by the referee's phrase.
3. `ko-inner` (c): the clause "whenever the ordinary limit of (b) holds" is the transcriber's reading, harmless as argued (pure point type implies (6)); the referee writes no such clause. Left in place.
4. `x-pl-ko-open.tex` (not a ko file, untouched): its Disposition remark refers to "`ko-bridge` part (g)", "`ko-plateau` its part (f)", "`ko-walk` part (e)", "`ko-inner` part (g)"; all exist.
5. `tools/dag.py check` reports errors only on prefixes cx and zb (missing node files, review files, dependency lists); none on ko. `nodes/test.sh ko` prints COMPILED (29 pages), no missing characters, no overfull box wider than 5 pt; its "undefined: 2" count is two LuaLaTeX bold-font-shape warnings, not references.

## Counts

Displays and formulas compared: 48 (ko-inner 14: (1)–(8), $C_\ast$ and constants of ⟨2⟩1–5; ko-walk 10; ko-plateau 7; ko-bridge 13: (16)–(22) and the intermediate constants of step ⟨1⟩5; ko-open 4 odds).
Corrections: severity A: 0. Severity B: 0. Severity C: 12 (ko-inner 5: tautology, modes sentence, symbol clash, attribution of $B_\ast$, level of reading; ko-plateau 1; ko-bridge 6: $D\ge1$, quantifier order and provenance of the countable set (2 edits), attribution of the fixed-path consistency, level of reading, overstated check sentence) and 2 in `consolidation/rename/ko.md` (symbol $\mathsf R$, attribution of $B_\ast$), counted with the ko-inner items above.
Left: 3 (Unresolved 1 to 3).

## Owner's decisions (2026-12-05)

- Unresolved 1 (`ko-bridge` (e), the countable exceptional set): kept in the statement. The sentence and its
  proof are the referee's own (REVIEW40, the paragraph after the display of the lower bound, "For each fixed
  b ∈ (0, 1/2] … outside that countable set"); under `NODE_BRIEF3.md` a repair written out by the referee is
  part of the refereed source. The node marks that it is outside the referee's list D.
- Unresolved 2 (`ko-inner` step ⟨1⟩9 sub-step 4, three lines for the constant 4e^{−ν}J²/(2|E|J²+|Γ|σ²)): kept
  under its heading *Supplied in transcription*; sent with the supplied passages of the other campaign-4
  transcriptions to one supplemental referee pass (`REVIEW_T6`).
- Unresolved 3 (`ko-inner` (c), the clause "whenever the ordinary limit of (b) holds"): left; it is implied by
  the hypothesis of (c) and is marked as a Reading.

## After REVIEW_T6a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| KO1 | `ko-inner` step ⟨1⟩9 sub-step 4 | CORRECT | nothing |
| KO2 | `ko-bridge` (e) | CORRECT | nothing |
