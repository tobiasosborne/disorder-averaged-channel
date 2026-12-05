# Notation of n-exp2 (source EXP2.md)

EXP2.md follows the dictionary except for the points below. No symbol is renamed in the node file other than as stated.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P_{d-1}` (the sup-norm escape probability at distance d; table label "P") | "$P$ at distance $d$", in the dictionary $P_{d-1}$ | population outside the centred square of sup-norm radius $d-1$ | the report's table indexes the observable by $d$; the dictionary's $P_R$ has $R=d-1$; the node says so once |
| $Q_d(\infty)$ of a finite patch | $Q_d(\infty)$ "the plateau averaged over the fields", finite patch | $\sum_i b_i^2$ summed over the half-plane, averaged over fields | the dictionary's $Q_d(\infty)$ is on the lattice; the node says it is the finite-patch value |
| $W_x=\sigma v_x/J$, $E_i$ in the code meaning $E_i/J$, $y_f=\log(JT_f)$, $(r,k)$, $q_{\rm rect},q_{\rm end}$ | $W_x$ and $q$'s are not used; $y_f$ and $(r,k)$ kept | local notation of the report | not needed beyond words |
| $\bar Q_d(T)$ for the ordinary window | $\bar Q_d(T)$ | as the dictionary | no change |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| Design, step 1, display of $\bar p_T(x;v)$ | n-exp2 | (1) |
| Summary table, "Plateaux and crossings", "Distance laws", profile table, "Ordinary and tilted sampling comparison", "Finite-volume and finite-time checks", "Checks and reproducibility" | n-exp2 | tables of (a), (c), (d), (e), (f), (g); Check remark |

## Readings of the transcriber

- That the primary fields at $\sigma/J=12$ and $24$ are the path-and-endpoint draws is read from the report's field counts ($7{,}232=3\cdot320+7\cdot896$ and $8{,}960$) and its run commands; the report's table does not say it in one sentence.
- The report quotes the bridge constants $1.07094201,\dots,1.87015702$ "from the series in `w-window`"; the node says they are quoted from EXP2 and does not check them.
- (Audit, campaign 3.) The run-command counts for the tilted and endpoint-only blocks are per stratum; the node's last remark records the recount (4,736 additional fields = 1,408 ordinary + 3,328 endpoint-only). The phrase "initial precision sequence ... the disjoint set d = 4, 5, 7" of the report is read as the precision-eligible distances from 4 with d = 6 left out.
