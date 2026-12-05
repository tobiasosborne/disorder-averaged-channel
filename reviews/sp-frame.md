# sp-frame

## Verdict

CORRECT for the identities and bounds. REVIEW45 verdict table, row 7 (line 15): "CORRECT for the identities and bounds. NUMERICS for the occupations | Include the sample count with each quotation of occupations or derived dimensions." Section 6 (lines 111 to 139), steps 5 to 7. Accepted statement 7 (section 9, line 233): "For $\sigma>0,t\ge0$, a history with dwell $l_x$ has Poisson occupation of mean $\sigma^2(l_x-s_x)^2$ in the displaced basis. For the actual joint state $U_t(v)\delta_o$, the exact displaced mean is $n(s_x)=n(\mu_x)+\sigma^2(s_x-\mu_x)^2$, with $\mu_x=\int_0^tp_u(x)\,du$ and $n(\mu_x)\le\sigma^2\mu_x(t-\mu_x)$. After the squeeze $e^{4r}=1+4n(s_x)$, keeping $D\ge1$ levels has discarded squared norm bounded by $(\sqrt{1+4n(s_x)}-1)/(2D)$. The midpoint and Abel-mixture upper bounds are in 6.7. Earlier nodes used: none."

## Repairs

None required. The sampled occupations of the report's summary item 7 are not in this node; they are in sp-numerics, with the sample count (32 draws) on each, as the referee requires.

## Gaps

The one-site identities and bounds "do not measure the intersite Schmidt ranks or a truncation's actual required dimension" (section 6 step 7). Not refereed: the sentences on adding discarded vector norms "as in BRIEF43" and on the preservation of intersite Schmidt ranks by a site-wise change of basis. The agreement with the dwell operator of the concurrent REPORT43 is not used: "this proof takes no result from it" (step 6).

## Checked

Hand verification in section 6 steps 5 to 7 (lines 125 to 139): the Poisson law of the displaced basis, the six-level sufficiency ("At mean one, the tail from level 6 is at most $e^{-1}7/(6\cdot6!)<10^{-3}$. This verifies the six-level sufficiency without using sampled histories"), the exact displaced mean (completing the square), the squeezed mean $\sinh^2r+e^{-2r}n(s_x)$ and its minimum $(\sqrt{1+4n(s_x)}-1)/2$, the Abel-mixture bound $\delta+(\sqrt{1+(\sigma T)^2}-1)/(2D)$. The referee reran the frame program (32 draws; aggregates reproduced to floating-point roundoff); that belongs to sp-numerics.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (steps 1 to 3, tail from six < 10⁻³, Duhamel variance bound, squeeze on the whole clock interval): CORRECT; no change.
