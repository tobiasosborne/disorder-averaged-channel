# df-clock

## Verdict

REVIEW54 verdict row 5, "CORRECT AFTER REPAIR": "The real per-field columns enclose cosine readouts. A single field can have a non-real Fourier transform. The eight cases use two seeds. The directed check below supplies the missing imaginary components, and the paired collision uncertainty is supplied below. Ensemble means have sampled status." Section 5 steps 1 to 3 and 5 to 7 and statement 5 (first half) of section 7.

## Repairs

(1) Real-component wording for the per-field columns (the referee's "Replacement wording"): the columns give the real cosine component of the quenched Abel landing transform; at self-inverse frequencies this is the full real transform; elsewhere the real interval is combined with the imaginary interval labelled Im(i:j) in review54_scratch/directed.csv to give a complex rectangle; "A real interval alone would be false as an enclosure of this complex number." (2) The cut norm is at most sqrt(2) for the actual square cut (the report's 4 is also valid), so G = (sum ||C v_j||^2)^(1/2) + sqrt(2) E. (3) The strict upper endpoint for Abel(C) is 1 - lambda (1 - lambda vartheta) 7 vartheta^3/48, which implies the report's weaker published endpoint. (4) The paired jackknife for C(p^lambda) (omitted in stats.out) is supplied; see df-numerics.

## Gaps

The intervals are for eight particular fields (two seeds, four radii) with their rounded inputs, valid for every exterior; they say nothing about the Gaussian mean. The arithmetic model (round-to-nearest binary64, gamma_m bounds, N <= 1e5, k <= 6000, a + b + 4 + max|V| <= 100, one BLAS thread) is an a posteriori floating-point argument: "The author's calculation is a padded floating residual certificate". The values labelled patch_center in the CSV are rounded approximations. Ensemble means from the clock estimators have sampled status.

## Checked

Directed-rounding verification by the referee (verify_step.c with floating contraction disabled and dynamic rounding enabled; fields_directed.py with exact rational postprocessing, exact decimal clock rates, the exact number of missing bonds for the cut norm): every assertion passed for all 104 published field/rate/readout intervals, each tested for containment in the printed interval; the original fields.py replayed at rate one reproduced both archived rows. Read analytically: the Gram identity (cross sum 2b/(2b + i(e - f))), the stack-error telescoping, the clock-space Duhamel estimate, the trace-distance argument, the Jensen lower and the short-time upper bounds. The directed example: seed 54501, rate 1, q = (pi/16, 0): real [0.97335502, 0.97403233], imaginary [-0.00891224, -0.00823492].

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
