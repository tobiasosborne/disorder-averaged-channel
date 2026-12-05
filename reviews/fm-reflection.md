# fm-reflection

## Verdict

Verdict table row 2 (REVIEW47 line 8): "2 | CORRECT | Raw uniform geometric contraction is false. Matching-seam relaxation has the stated uniform factor. The finite-time field sensitivity is distance dependent." Section 2 "Scattering and site sensitivity", steps 1 to 6 (lines 34 to 56). Accepted statement 2 (line 192), "Accepted, matching-seam reflection": "For physical ports in finite patches the loss is 4bW^*R_b^*R_bW, strict on injective port maps. Raw uniform geometric contraction under Gaussian disorder is false. Matching seams, with one internal port per site, have the star product and the inverse truncation bound (1/sqrt2+J/b)[1-b/(J+2b)]^{k/2} in section 2, independent of N,E,v. The single marked root bound is this inverse error divided by 2b for the launch column, with squared intensity cost e_k(2/b+e_k). The ambient scattering mixed-moment counts are given in section 2, with no necessary-rank assertion. No earlier node is needed. The derivative estimate 2 sigma min{|t|,J^j|t|^{j+1}/(j+1)!} for escape at j=||y-o||_inf follows from ft-positivity (a), with ft-costs (d) the existing finite-difference version."

## Repairs

None required. The referee adds to the report: that the identities hold for repeated external ports with S=I on ker W and that W_i is injective on a matching seam also where an external port shares a site (step 1, line 36); the constants 2(M/sigma)(1+log(sigma/b))+1/sigma and the lower bounds of the one-site Green moments (step 2, line 38); the relative-tolerance form k >= 2(J+2b) b^{-1} log(1/eps_rel) and the orders 65, 168, 575 at absolute error 0.01 (step 3, line 45); and the explicit Duhamel derivative bound sigma min{|t|, J^j|t|^{j+1}/(j+1)!} (step 6, lines 51 to 56). The node follows these forms.

## Gaps

The counts of the ambient scattering mixed moments (node part (f)) are upper counts before restriction to the realized law ("no necessary-rank assertion", line 192); they are not lower bounds on any rank. The factorial site-sensitivity bound is a finite-time bound and does not determine the rank at the small benchmark widths (REPORT47 section 11, second bullet). The marked root bound (part (e)) requires the joint law of the marked transmission factors and the scattering matrices (line 47). Repeated tree levels need a separate pullback or transport estimate (line 49). The referee cites ft-positivity (a), proof step <1>1, as the proof of the half-plane factorial bound and ft-costs (d) as the existing finite-difference version; the node cites ft-positivity as a dependency and ft-costs (d) as a comparison.

## Checked

No script is reported by the referee for this node. The referee verified the identities and estimates in the text of section 2 (lines 36 to 56). The floating-point checks of the author's section 10 (star identity and relaxed norm bound on a rectangle, errors below 1.2e-15 in Frobenius norm) were rerun by the referee as part of the numerical replay (REVIEW47 line 177, "the banded, scattering and interpolation checks"), and the referee's own uncompressed eight-level tree (line 150) checks the star algebra in floating point: these are identity checks, not proofs of the inequalities.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
