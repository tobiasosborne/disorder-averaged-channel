# fm-tree

## Verdict

Verdict table row 1 (REVIEW47 line 7): "1 | CORRECT | The joint product-law merge, sup-norm closure estimate, transport estimate and load readout hold on physical block responses." Section 1 "Product tree, marks and errors", steps 1 to 5 (lines 15 to 32). Accepted statement 1 (line 191), "Accepted, finite-block law": "On finite open patches with independent site Gaussians and a finite list of shifts at heights of modulus at least b>0, keep the joint marked compressed resolvents within each block. The independent product law pushes forward by g -> (I+gV)^{-1} g with restriction to the parent's sites. The maximum operator-norm Lipschitz factor is (1+||V||/b)^2, giving (1+J/b)^2 for a matching seam. Positive recombination on m real tests including 1 uses at most m candidates. The parent test charge is r+2a+(1+a) sum_i e_i under the sup-norm pullback hypothesis in section 1. The Wasserstein charge is r_transport+(1+||V||/b)^2 sum_i w_i. A physical mean exterior-load error w_Sigma costs at most (b^{-3}+2||C||^2 b^{-5}) w_Sigma in unit-source intensity. The merge and error proof is direct. The conversion to the physical clock uses a-slab (a), and tn-cut (a,b) and mm-spatial (a,f) are antecedents reproduced as needed."

## Repairs

None required (verdict "CORRECT"). The referee's forms are used in the node: the inverse identity I-g_V V=(I+gV)^{-1} and the factorization g_V-g'_V=(I+gV)^{-1}(g-g')(I+Vg')^{-1} (step 2, lines 19 to 23; node step 2), the telescoping proof of the charge (step 3, line 25; node step 4), the Wasserstein charge (step 4, lines 27 to 30; node step 6), and the load estimate with the common core and dissipativity (step 5, line 32; node step 7). The referee's remark that for all bounded measurable tests the contraction is in the full variation norm (no factor 1/2) is kept in the Scope remark.

## Gaps

The pullback defect a (the hypothesis of (2)) and the transport residual r_transport are not estimated anywhere: "Exactness for a finite set of tests by itself gives no small value of r_transport" (REPORT47 section 3, step 5), and the experiment of fm-numerics does not certify one. The positive marked-crossing statistic E[a a^* 1] has possibly non-unit matrix mass (line 32), and at unequal energies the mark product is generally a complex cross form: no positivity is asserted. The comparisons tn-cut (a,b) and mm-spatial (a,f) were not re-proved by this report; only the conversion to the physical clock uses a-slab (a) (node step 8).

## Checked

Nothing was computed for this node; the referee reports no script. The proofs are algebraic identities and estimates read by the referee.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
