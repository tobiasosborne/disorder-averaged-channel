# q-confinement

## Verdict

REVIEW21 verdict table (line 8), item 2, "Confinement and plateau floors": **CORRECT**. "Equations (7)–(11) and (38), with the box and distance tests in §11. The elementary floor is width-independent at every h>0. The confinement constants are width-independent in the certified range." Detailed verification: "Confinement, elementary floors, and the lattice comparison", paragraphs "§5 steps 1–4", "§5 steps 5–6" and "§6 steps 1–4" (lines 48–58); accepted statement 2 (line 179). The all-disorder part rests on Macera–Sodin Corollary 3.2, Proposition 3.3 and (27)–(28) through `in-strip`.

## Repairs

- None for this node. REVIEW21 does not request a repair of (7)–(15). The referee supplies the argument for continuity of the Lyapunov exponents and the second-moment uniformity (line 24), which the node uses in step ⟨2⟩1 of its first step.

## Gaps

- The project inputs `s-energy` (b)–(d), `s-remainder` (c), (f), `s-rate` (a), (b), `f-cut` (d), and in the certified range `h-certificate` (b), (c) and `h-spatial` (c) are stated for the lattice or for finite patches; the referee applies them to finite induced patches of the strip (lines 50, 52, 56). The node records this as a `Reading.` remark.
- The numbers N₀, g in (1) are defined by a convergent formula; a certified positive lower bound for g suffices (line 48). The Macera–Sodin constants C_LD, c_LD are never evaluated.
- The width independence is claimed only for the elementary floor (every h) and for the confinement constants at h ≤ 20/237; formulas (1), (2) are for fixed W.

## Checked

- The referee recomputed: q = 4/(.96·12^{3/4}) = 0.646253374376…; at h₀ = 20/237 the contraction 0.999886167850399…, enclosed by the checked strict upper bound .999887 of `h-certificate`; 17⁴ < e^{16}; (1+y)⁴e^{−y/2} ≤ 8⁴ with maximum at y = 7 (lines 50–58). Closed forms; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
