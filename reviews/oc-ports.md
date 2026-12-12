# oc-ports

## Verdict

REVIEW56 section 1, component table (lines 27 to 29), round 1 of at most 2:
- Lemma 1 (ports, unitarity, formula (1), energy change, cutoff-Cauchy bound (2)): "**CORRECT**. Identities verified in exact Gaussian rationals (including coincident ports); (2) checked analytically and by 50-digit quadrature." (line 27)
- Lemma 2 (contraction resolvent circle moments): "**CORRECT**. Constant $\le 36\cdot 2^{1/4}\cdot 8 < 343 < 10^4$." (line 28)
- Averaging convention (trace integral $\le k\pi$; phase derivative): "**CORRECT**. Verified analytically and to $10^{-36}$ in 60-digit arithmetic with mixed-sign $D'(u)$." (line 29)

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). REVIEW56b section 5 item 1 (line 193) re-audits Lemma 1 steps 1.3 and 1.4 at flux zero and finds no hidden error. The summary line of the report ("This report has not been independently refereed") is superseded by these reports. Status in NODEMAP: checked.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- Nothing here is proved or claimed for the magnetic hopping $A_\phi$ with $\phi\notin\pi\mathbb Z$. REVIEW56b (lines 14 to 28 and the table of section 3, row 4) shows that Lemma 1 step 1.3 is the first step that fails there (it uses $S=S^{\mathsf t}$, i.e. reciprocity $|S_{ja}|^2=|S_{aj}|^2$); unitarity and passivity survive (row 2 of the table). This is a scope limit of the statement, not a gap in the proof at flux zero.
- The identities were checked in exact arithmetic or 50 to 60 digits on a $3\times3$ patch with five ports; the inequalities of (2) were checked analytically and, for $a_0=10^{-6}$, at two sample values of $g$ by quadrature (REVIEW56 line 208). The referee does not report an independent computation of the constant $10^5$ over all $g$.
- The referee's report says nothing separate about the reading of $\mu$ in the statement of Lemma 1 (see the node's remark Reading).

## Checked

REVIEW56 section 2 question 7 (lines 192 to 211); scripts `theory/large_t/review56_gemini_scratch/verify_identities.py` and `verify_extra.py`, run as `nice -n 10 python3 -B <path>`; zero sampling:
- exact Gaussian rationals on a $3\times3$ patch with five ports including two coincident ports at site 4: $S=S^{\mathsf t}$ and $S^*S=I$ identically; formula (1) identically when two ports (one of the two coincident ones) are removed; the before-closure trace identity and the single-removal energy change of step 1.3 for two-component data (line 196);
- 60-digit `mpmath`, same patch: $\partial_r\arg\det\mathcal L(r)=\operatorname{tr}(D'(r)\operatorname{Im}G(r))$ with both a positive ($+1$) and a negative ($-1/(2+r)^2$) diagonal derivative, error $7.04\times10^{-37}$ (line 197);
- 50-digit quadrature of the cutoff-Cauchy mean at $a_0=10^{-6}$: $|\mu|\le0.5\ll10^5$ for $|g|\ll\sqrt{a_0}$, and $|\mu|\le2.21\times10^{-4}\ll100=10^5\sqrt{a_0}$ for $|g|=2\sqrt{a_0}$ (line 208);
- constant of Lemma 2: $36\cdot2^{1/4}\cdot8<343<10^4$ (line 28).
REVIEW56b section 5 item 1 (line 193): at flux zero $p^{\mathsf t}D_f\bar p=p^*D_fp\in\mathbb R$, so the quadratic term of step 1.3 is $-|\gamma|^2(p^*D_fp)^2\le0$ and $|p^{\mathsf t}D_fD^*D_fp|\le\|D_f\bar p\|\|D_fp\|=m_a(f)$, giving $2|\mu|m_a(f)$; the Fourier-norm bound for $d_0(\alpha)$ re-checked: support in $[-4a_0,4a_0]$, $|d_0'|\le2/a_0\le10/a_0$, surviving normalisation $>1/2$, bound $<64\ll10^5$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
