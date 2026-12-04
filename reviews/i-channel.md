# i-channel

## Verdict

REVIEW18 summary table (lines 11-12), items 5 and 6: "**CORRECT**. Equations (13) and (19a), with the latter uniform in length. The normalized bulk coefficient at fixed $U/J$ is $\sqrt\pi$" and "**CORRECT**. Equations (14)-(19), with diamond error $o(h)$ uniformly on the stated interval and uniformly in length, for all $U$." Detailed: \S4 $\langle1\rangle2$ (lines 65-67: populations), $\langle1\rangle3$ (line 69-74: locality and the commutator recursion), $\langle1\rangle4$ (lines 76-78: coherences, diamond error, window exponents), $\langle1\rangle5$ (line 80: autocorrelation, bulk value $2\pi/(2\sqrt\pi)=\sqrt\pi$). Accepted statements 5 (second half, lines 117) and 6 (lines 118-130).

## Repairs

None required. The corollary (e) is placed in this node and not in \texttt{i-memory}, as NODEMAP lists it, because its proof uses the estimates (3) and (4); the dependency runs from this node to \texttt{i-memory}.

## Gaps

- No all-time reduced channel and no positive-density plateau (line 78: "The radius and the population error grow with $a$, and the estimates give a finite window"). The report's third item "what to do next" ($Jt=h^{-1/3}$) is open.
- No many-body localization input is used (lines 65, 78).
- Earlier drafts \texttt{x-ic-xxz} and \texttt{x-am-strong} are precursors only (line 86); their estimates are not premises.

## Checked

- Line 65-67: on $g>w$, the samplewise bound $[(4+20a)h/g]^2$ and the incident-bond bound $8h^2/g^2$, six shifted differences, tails $2/w$; active event: rectangles $2w\delta/\pi$, "allowing two incident bonds, four tests, nine shift pairs and a cost of two gives $288w\delta/\pi$"; $\|F\|\le4h/\delta$, $\|[B',F]\|\le40h/\delta$, $\|VF\|\le16h/\delta$, Duhamel bound $(8+56a)h/\delta$; $S\le2a^2$ and $S\le4\pi f(0)h$; "For $h\le1/4$ this strength is in $[0,1]$."
- Lines 69-74: the commutator recursion, at most six supports at the first step and seven afterwards, $14$ per ordinary step, $k_c=\lfloor(L_c-4)/4\rfloor$, $96(32a)^m/m!$, independence of $U/J$ and $\sigma/J$.
- Lines 76-78: charge-one coefficient $e^{-a^2/(2nh^2)}$, $(2n)^2a^2/2$, $2e^{-h^{-2/3}/(2n)}$, $|d_i|(1-\sqrt{1-S})\le2a^2e^{-a^2/(2h^2)}\le4h^2$; $k_c\ge200(1+a+\ell)$, $n\le2003+2000(a+\ell)$, $\eta_c\le192(32ea/k_c)^{k_c}\le192h^{100}$ using $32e/200<e^{-1/2}$; the powers $4/3-2\tau$, $25/24$, $31/24-\tau$, $23/12$.
- Exact script (REPORT18 \S12 items 4, 5) re-run: spin commutators on 384 transitions, identity at $t=0$, preservation of the product state, $U=0$ reduction (line 84). Identities, deterministic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
