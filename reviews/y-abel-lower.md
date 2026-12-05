# y-abel-lower

## Verdict

REVIEW19 summary table (line 7), item 1: "**CORRECT**". Detailed verification: \S2 (lines 55-67), paragraphs "§4 ⟨1⟩1" (line 57), "⟨1⟩2" (lines 59-63, items ⟨2⟩1 to ⟨2⟩3), "⟨1⟩3–4" (line 65), "⟨1⟩5–6" (line 67). Accepted statement 1 (REVIEW19 \S7, line 145): "the Abel floor (8) holds on the lattice, for all integers $d\ge1$" at $0<h\le\exp[-\exp(10000)]$, with $p=\sqrt\ell$, $a=\ell^{-2}$, $k_0=\lceil100p\rceil$, $\Delta=\ell-8x$, $\zeta=e^{-10\ell^{3/2}}$ and the explicit $c_-$ of (5); dependencies (the relevant part of the list "b-inputs (a)–(c), the proofs of b-upper, b-shell and b-walk at the verified parameters"): the proofs of b-shell and b-walk.

## Repairs

None required. The referee's explicit values are written into the node: $\chi_k=(32h^2/a)(4h/a)^k$, $he^\Delta=\ell^{-8}$, $4he^\Delta/a=4\ell^{-6}$, $hq=\ell^{-4}$, $4hq/a=4\ell^{-2}$, $\zeta<h^2$.

## Gaps

- `b-shell` and `b-walk` are stated for $p=\ell^{1/8}$, $\alpha=e^{-\sqrt\ell}$, $\Delta_*=\ell-4\sqrt\ell$; the referee checks their proofs at the present parameters (REVIEW19 line 3 and \S2 line 59), but there is no separate referee report on those nodes at the new parameters.
- The Abel width $\zeta/2$ is fixed and depends on $h$; the node proves a lower bound at that one width. The comparison with the plateau and the distance threshold are in `y-comparison`.
- The REPORT19 step ⟨1⟩6 (quantifiers) is not in this node.

## Checked

- Shell sizes $2d+4k$ and the exponent $4k_0d+8k_0^2+4k_0$; $\log(a/(4h))=\ell-2x-\log4\ge.9\ell$, $k_0-3\ge90p$, $\log(4h/\zeta)\le10W$ (lines 57, 65).
- $96h^2\ell^2\le\ell^{-8}$; error row and column sums at most $3\ell^{-4}+98h^2\ell^8\le\ell^{-2}$; $128h^2a^{-2}(1+z)/(1-z)^3\le v_*$ with $z=4\ell^{-6}$; $\int_0^\infty\log(1+g/u^2)\,du=\pi\sqrt g$ (lines 61-63).
- $\Delta/W<1/\sqrt\ell$, $\operatorname{sinc}(\pi\Delta/(2W))\ge1-\pi^2/(24\ell)\ge1-1/\ell$ (line 65); the constant of (5) is exactly the product of the strip probability, deletion comparison, chart probability and squared resolvent, times $\zeta^2$ (line 65).
- Per-step loss $\le(9x+6)/\ell\le12x/\ell$; the inequalities hold already for $\ell\ge10^8$ and the increment inequality for all $x\ge10000$ (line 67). At $x=10000$ the loss is at most $120000\,e^{-10000}$ (line 139).
- Exact-arithmetic identities of `b-walk` (anchored gradient determinants, telescoping metric determinant) were checked in the earlier reviews; identities only. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
