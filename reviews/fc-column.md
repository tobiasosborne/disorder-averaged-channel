# fc-column

## Verdict

REVIEW38 verdict row 9 (line 19), "**CORRECT**" ("Fresh-column recursion and endpoint 0.009849552720"); section 5 steps 1 and 2 (lines 127 to 139). Statement for the record 7 (line 215): "**Checked, fresh-column bound.** The nonnegative Volterra comparison with the subunit-at-short-lag kernel of section 5 gives $0\le P_{10}(t)\le0.009849552720$ for $0\le z\le239/64$, on width-$1/128$ time cells. It uses the infinite-space bounded-hopping construction of `ft-certificate` (a), with the boundary Duhamel and conditional return estimates proved in section 5. The single-column path argument of `z-finite-time` (a) is a precursor. `ft-positivity` supplies the stronger ceiling mentioned there."

## Repairs

None required. The referee writes the kernel as $k_j(v)=\min(1,D+(1-D)(e^{2v}-1)+c^2v^2/2)$ (line 137), which equals the report's $\min\{1,1-(1-D)(2-e^{2v})+c^2v^2/2\}$; the node uses the referee's form in the statement and the report's in the mesh step.

## Gaps

The referee's proofs of the Duhamel and conditional return estimates (lines 129 to 137) were read; they are part of the refereed source. The assignment of the boundary constant ($c=1$ at a one-sided boundary, $c=\sqrt2$ in the full plane) to the single steps is not spelled out by either source; the node reads it from `virgin.py` (see the node's remark "Reading"). The recursion is "a dephasing-sensitive positive recursion" and the earlier `ft-positivity` ceiling through 239/64 is 0.009739640983206642 (line 139).

## Checked

Line 139: "`virgin.py` replayed exactly. The independent computation replaces decimal exponentials by rational Taylor intervals and accumulates the lag discounts from the constant-one kernel on the full square. Both give 9849552720 upper units of $10^{-12}$ at cell 478, i.e. $z=239/64=3.734375$, and 40693872816 units at $z=4$, after multiplying the final half-plane bound by four." The independent script is `independent_aux.py`; its output contains "independent Volterra: 478 9849552720 10288642752 40693872816". Line 153: the scalar replay passed the "Volterra recursion". Not recomputed independently: the kernel estimates (read).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
