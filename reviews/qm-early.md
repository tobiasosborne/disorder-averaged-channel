# qm-early

## Verdict

REVIEW39 summary table, item 4 (D) (line 10): **CORRECT** (``Whole-plane early-time obstruction and positive unassisted capacity in a joint $h,s$ range''). Audit D.1 to D.3 (lines 69--77): $T^*T=(2/3)I_2$ on $\mathrm{Sym}^3\mathbb C^2$; $b_0\le3(1-g_s)/2+24hs$, $q_0\le16h^2s^2$; $w_0\ge5/8-12\cdot2^{-64}-8\cdot2^{-128}>0$ at $h=2^{-64}$, $0<s\le1/2$; the loss $2(2\log2+3)\sqrt{hs}<10\sqrt{hs}$ and the condition $1600hs\le g_s^4$; ``These examples vary $h$ as $s$ increases'' (line 77). Accepted statement 4 (line 157).

## Repairs

None required. The node writes the referee's intermediate inequalities (1) ($24hs$ and $16h^2s^2$) in step $\langle1\rangle2$; the report states only the consequences $b_0\le3/8+12h$, $q_0\le4h^2$ for $s\le1/2$, which are those of the accepted statement.

## Gaps

No statement at a fixed $h$ for large $s$: the condition $1600hs\le g_s^4$ fails for large $s$ at a fixed $h$, and the early range is the single value $h=2^{-64}$, $0<s\le1/2$. The qualitative persistence of positive $Q$ near zero hopping already follows from `j-zero` and continuity (REVIEW39 novelty paragraph, line 143).

## Checked

The referee reran `theory/large_t/scratch39/check_exact.py` (it checked the early witness inequalities and the Bell bound) and confirmed independently, by a full occupation-basis calculation, the restricted Bell spectrum $0,0,2/3,2/3$ (lines 135--141). Exact algebra; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- QM2: (a) and (b) are true for all h, s > 0 (the referee rederived both). The opening scope sentence of the statement was replaced by the referee's: (a), (b) for all h, s > 0; (c) at h = 2^{-64}, 0 < s ≤ 1/2; (d), (e) under 1600hs ≤ g_s^4.
