# qa-neighbourhood

## Verdict

REVIEW29 summary table, item 9 (line 17): **CORRECT refutation** (``Trace-norm neighbourhood'', REPORT29 D, summary item 6): ``Arbitrarily close comparison channels with exactly the same null line can have positive one-use coherent information and positive unassisted quantum capacity.'' Audit: REVIEW29 §7 (lines 219–236), D.1, D.2–3, D.4. Accepted statement 8 (line 279): ``The comparison need not arise from Gaussian disorder.''

## Repairs

None. The referee's bounds for the pieces of the distance ($\varepsilon/8+\varepsilon^2/256<\varepsilon/2$, $2\sqrt\beta=\varepsilon/4$, $2d\le\varepsilon/8$) are the ones used in the node.

## Gaps

REVIEW29 line 236: ``The report gives symbolic finite matrices and parameters for these checks, with no numerical disordered-lattice example in D.'' The exact check was of a two-Kraus replacer at $\varepsilon=1/2$, $\beta=1/256$ with an exterior blank (the rare prior is $512^{-512}$); ``the Gaussian mix and the entropy bounds in D.4 give the exact-kernel comparison, rather than a finite active-space check of infinite-dimensional faithfulness.'' The statement is about comparison channels; it does not determine the sign for the true Gaussian curve (line 248).

## Checked

Exact register check of the tag and environment matrix entries and of the purification overlap (REVIEW29 line 236, script `check_exact.py` in lines 254–257): ``validates the register algebra and the prior's exponent''. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
