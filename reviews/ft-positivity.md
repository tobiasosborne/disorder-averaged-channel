# ft-positivity

## Verdict

Verdict table row 4 (REVIEW30 line 10): "4. Positive-measure obstruction and cost comparisons | **CORRECT AFTER REPAIR** | Record the two precise measure obstructions and the sufficient bounds for specified algorithms. The finite-cubature arithmetic completion in (g) makes its in-principle claim effective." Section (g), "§3.4 step 4" (line 109) and the paragraph on the signed representation (line 111). Accepted statement 3 (line 145): "Positive-measure obstruction. For the same launch and square on the Gaussian infinite square lattice at any $J,\sigma>0$, neither a direct cosine transform of a finite positive measure nor a direct $1-\cos(J|t|\omega)$ transform of a positive measure represents the instantaneous escape, even on a neighbourhood of time zero. Proof uses strict positivity from z-finite-time (a) and the half-plane estimate proved in (g). The signed representation is from p-gap-measure (c)."

## Repairs

The repair of row 4 for this node is the precise formulation of the two obstructions (line 109): for a finite nonnegative Borel measure $\mu$ a cosine representation gives $\mu(\mathbb R)=P_{10}(0)=0$; for a nonnegative Borel measure with $P_{10}(t)=\int(1-\cos(z\omega))\,d\mu$ for sufficiently small $z>0$ the mass at zero does not contribute and "no finite second moment is assumed"; the proof of the half-plane estimate $\|\Pi_{\ge j}U(z)\delta_o\|\le z^j/j!$ (compression to the half-plane, entrance block of norm 1, induction from the total norm bound 1) and Fatou's lemma are the referee's. Applied in `ft-positivity` (a) to (c) and the remark `Repair.`.

## Gaps

No computation supports this node. "Neither obstruction makes a claim about all conceivable moment or Padé bounds" (line 111). The generality in $J,\sigma$ rests on the strict positivity of the accepted `z-finite-time` (a) (line 109: "Strict positivity of escape for every $z>0$ follows from z-finite-time (a), or the farther-column argument in (c)").

## Checked

Line 109: the half-plane induction and Fatou argument, read; $P_{10}(t)\le4z^{22}/(11!)^2$ from the four half-planes at distance 11; Fatou applied to $(1-\cos(z\omega))/z^2$ gives $\int\omega^2/2\,d\mu=0$. Line 111: the signed gap representation, in $\sigma$-units the cosine transform of $\delta_0-\sum_{x\in B_{10}}\mathcal D_{xo}$, with total signed mass zero, is consistent; the return measure is positive and the current measure is positive, different spectral measures. No numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
