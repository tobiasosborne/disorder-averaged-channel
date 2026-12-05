# mm-spectrum

## Verdict

Verdict table row 3 (REVIEW46 line 9): "3 | CORRECT | Gaussian influence operator with specified Lebesgue measures, two distinct spectral limits, joint-domain bounds and exact signed grid count." Section 2 (lines 39 to 78): item 1 (line 41, "Section 4, steps 1-3": (4), (5), the two limits, the prolate comparison), item 2 (line 49, "Steps 4-5": joint domain, volume, (6) to (8), (7a)), item 3 (line 63, "Step 6": the exact count and the table at N = 317). Accepted statement 3 (line 191): "Under scaled Euclidean Lebesgue measure on the intervals and zero-sum dwell windows, accept (4)-(8), including (7a), the volume and the normalization in 2.1-2. In particular the long-window leading coefficient is (2/pi) sigma min(T_1,T_2) sqrt(2 log(1/epsilon)) per site at fixed normalized tolerance, with the separate fixed-window law in 2.2. The exact signed count is (9) or its deconvolution in 2.3. These are influence-kernel and address results. No earlier-node spectral or counting estimate is needed. The domain uses the elementary occupancy characterization in item 1."

## Repairs

None required (verdict CORRECT). The referee's specifications are carried in the statement: the counting convention (singular values strictly above epsilon sqrt(2 pi), 0 < epsilon < 1, in scaled coordinates, physical threshold epsilon sqrt(2 pi)/sigma, line 47); the two regimes are separate (lines 47, 61); and the mesh m = round(2.309 t) of the table is the report's coarse convention: "No integer-grid theorem picks this mesh as an accuracy threshold" (line 70), so the bit counts carry no probability-accuracy guarantee (statement part (g)). The node's remark "Correction of the binomial count" records the referee's and report's finding that the binomial count quoted in the author's brief counts one histogram and that the count of differences is given by the exact formula.

## Gaps

(i) The bounds concern the Lebesgue influence operator; "the walk measure has face contributions, including atoms, and signed hopping contractions" (line 61), so no singular value of a full process tensor is bounded. (ii) The leading coefficient is asymptotic in a = sigma min(T_1,T_2) at fixed tolerance, with no bound on the longer-to-shorter ratio and, for the second limit, under a/sqrt(log(1/epsilon)) -> infinity (line 47); the fixed-window regime has only an order, not a coefficient. (iii) The counts (6), (7) are address counts of unconstrained grids, not rank bounds and not precision statements; they include no coefficient precision (line 78). (iv) No ordinary prolate basis diagonalises the convolution (line 47); the sine and periodic Fourier modes are comparison functions. The sharp frequency-cut equation was checked only at the formula level (DLMF 30.15.3).

## Checked

Lines 68 and 178: the referee's independent evaluation of an equivalent single sum, B(m)^2 = sum_j [C(j) - C(j-1)] B(m-j) and C(m) = sum_i (-1)^i binom(N-1,i) B(m-i)^2; independent.py checks the histogram deconvolution against direct enumeration for 1 <= N <= 5, 0 <= m <= 4, and obtains the larger counts by exact integers. Table (lines 72 to 78) for N = 317, J = 1, sigma = 2.309 and m = round(sigma t): t = 6, m = 14, log2 C = 159.909547, bits 160 and 177 (with two ordered heads, dense N^2 C); t = 64, m = 148, 768.281716, 769 and 785; t = 1000, m = 2309, 1984.400760, 1985 and 2002; single-histogram log counts 80.381888, 414.455059, 1387.058640. The output file independent.out prints the same values. The report's own script reproduced (9) for N = 2, 3, 4, m <= 4 and C_N(1) = 1 + N(N-1) (REPORT46 section 8 check 1) and the referee reran it (line 178). Floating point appears only in the displayed logarithms; the bounds (1) to (5) of the node (REPORT46 (4) to (8), (7a)) are analytic inequalities and were read, not computed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6c (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6c.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below. MM2: CORRECT for every admissible radius. The statement is unchanged. In proof step ⟨1⟩10 sub-step 4 the first sentence (the division of the Gramian quadratic form by the square of the product, applied out of order) was replaced by the referee's text with $B^2=(m-1)!\varpi_m[(2m-1)/(2r_*)]^n[3\max(1,r_*^{-1})]^{2(m-1)}$ and the chain $c^*G_mc\ge e^{-nr_*^2}\|p\|^2\ge e^{-nr_*^2}/B^2$; Reading (ii) gained the referee's clarifying sentence on the radii of (3) and (5). Status unchanged (accepted).
