# i-memory

## Verdict

REVIEW18 summary table (line 11), item 5: "**CORRECT**. Equations (13) and (19a), with the latter uniform in length. The normalized bulk coefficient at fixed $U/J$ is $\sqrt\pi$." This node holds equation (13); \S4 $\langle1\rangle1$ (line 63): "This proves (13), including the optimizing value of $\epsilon$ and its uniform $o(1)$ for any $0\le\tau<1$. There is no condition on the spin sector, the initial state, or the couplings far from $i$." Accepted statement 5, first half (REVIEW18 \S6, lines 112-116).

## Repairs

None required. The second half of item 5 (the autocorrelation (19a)) is recorded in \texttt{i-channel}, not here (its proof uses the channel estimates); this changes only the placement of a statement the referee accepted.

## Gaps

- No all-time statement: the all-time extension would need conserved local approximants (REPORT18 \S13, third item), not supplied.
- No localization input is used.

## Checked

- Line 63: $[\mathcal D,\Gamma_j]=\Omega_j\Gamma_j$ with $h\Omega_j=v_l-v_r+u(n_{l-1}-n_{r+1})$; the Ising term on the exchanged bond vanishes on the two exchanged configurations; "All possible shifts on the incident bonds give at most six intervals of length $2\epsilon$ tested against $f(0)$"; $[-T_j,n_i]=\Gamma_j-\Gamma_j^*$ cancelled by the commutator with $-T_j/\Omega_j$; correction norm at most $2h/\epsilon$; residual at most $20h/\epsilon$; replacing the two endpoint observables costs $4h/\epsilon$; exceptional set: difference of projections has norm at most one.
- Exact script (REPORT18 \S12 item 4) re-run: signs and spectator shifts on all 384 oriented hopping transitions of a seven-site chain (line 84). Identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
