# mc-diamond

## Verdict

REVIEW57 section 2.1, row 3a: "(7.2): diamond-norm expansion, D(h) <= h/100 for h <= 2^{-512}; weights 2p = sqrt(pi) h on four matchings" is "CORRECT"; row 3b: "Coherent probability separation (sqrt(pi)/2) h |sin(phi - phi')| within D(h)" is "CORRECT AFTER REPAIR (the reference frame must be part of the statement; repair R1)". Section 3, paragraph "7B" (line 136), steps ⟨1⟩1 to ⟨1⟩3 and the arithmetic for D(h): correct. Section 3, paragraph "7C" (line 138), ⟨1⟩1: the output entry p(1+e^{2i phi})/2 within D(h), the binary test, and the separation p|sin(phi - phi')| within D(h): "This is a statement about a protocol that includes the frame (repair R1)". Statement A10 of section 7 (line 228), final wording.

## Repairs

R1 (line 168): the link phase of a single bond is not gauge invariant and the leading map on a bond depends only on that link; the statement to record is gauge covariant: for neighbours i ~ j with link a_ji, the trace norm of Psi(E_ij) - p(E_ij + a_ji^2 E_ji) is at most D(h); the separation is then a corollary for a protocol (fix a plaquette and the gauge in which three of its sides are one; prepare (|i> + |j>)/sqrt2 on the closing bond; apply the effect (I + e^{-i theta} E_ij + e^{i theta} E_ji)/2; the acceptance probabilities at fluxes phi, phi' differ by p|sin(phi - phi')| within D(h) for the optimal theta); in the Landau gauge the same computation on the vertical bond at column x_1 gives p|sin((phi - phi') x_1)|. The node has this as part (b) (first sentence) and the corollary (e).

## Gaps

D(h) <= h/100 is proved only for h <= 2^{-512} (REVIEW57: it first holds near h = 2^{-310}). Nothing of the report's 7C beyond step ⟨1⟩1 enters this node. The "four-moment bounds of d-four-site (a)-(d) hold for the Choi entries" is the referee's wording; the node writes them out with the entries (1) of mc-channel (the transcriber's reading, remark Reading of the node).

## Checked

By hand, by the referee (line 136): constants nu <= h^{1/2}, U_h <= B_* from the s = 6/7 rows of section 3 (2.693851 c_{6/7} h^{5/14} < 1 at h <= 2^{-64}); steps 2 to 6 of d-four-site use absolute values, the site equation and (2.1) with |g|; near-centre cost 112.8 * 2 * 26244 K_* h^{3/2} < 10^7 K_* h^{3/2} recomputed; the imaginary part of the site equation times conj(u_i) gives |Im z| <= sum_{k ~ i, k != j} |u_k||u_i|; population error (at most 5.3 * 10^4 K_* h^{5/4} plus small) plus six three-site bounds (at most 916 K_* h^{5/4} + 12 h^4 + 6 B_* h^{10}) is at most beta_*; X_e^* X_e = I_e; the pinching in (|i> +- a_ji |j>)/sqrt2 is (I_e . I_e + X_e . X_e)/2; at h = 2^{-512}, K_* = 53.28 and D(h)/h <= 4 * 81^6 * 10^8 * 54.28 * 2^{-128} + ... < 2 * 10^{-17}, decreasing in h. Exact arithmetic by hand; no program.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
