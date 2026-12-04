# k-entropy

## Verdict

REVIEW8 table: line 19 (row "§1.1 and F1.1, finite-dimensional layer cake and entropy commutator"): "Correct with a stated repair"; line 20 (row "§1.1, exact scope of the cited literature theorems"): "Unproved" ("The supplied note gives a finite-dimensional layer-cake statement and a summary of Stottmeister, but leaves the original kernel and unbounded-log domain hypotheses and the general hockey-stick conventions unchecked."); line 21 (row "F1.1–3, entropy reduction, threshold bound, (10), and global rate"): "Correct as written" ("The potential layer cake accounts for both signs, and occupation-weighted Cauchy–Schwarz and trace regularization give the local and global bounds."); line 22 (row "F1.4, logarithmic entropy envelope and uniform strong-disorder bound (11)"): "Correct as written" ("Position dephasing and a classical exponential reference state give (11), and the reviewed REPORT4 tail is summable at and above 11.85."). Detailed review: REVIEW8 §4 (lines 99 to 108) and §6 (lines 138 to 152).

## Repairs

One repair (table line 19; lines 100 to 108, 138): state the positive-definiteness hypothesis for the logarithm (or restrict to the support), and identify the finite-dimensional layer cake as the external input. Applied in `k-entropy`: the external input is stated in finite dimension with B positive definite or log B on its support, the regularization B + epsilon I is carried out in step <2>2 of step <1>3, and the remark `Repair.` records it.

## Gaps

Literature scope (table line 20; lines 99 to 101): the original kernel and unbounded-logarithm domain hypotheses of Stottmeister's theorem, the general hockey-stick conventions, and the reciprocity under swapping arguments (which needs a trace correction) were not checked. The report needs only the finite-dimensional inequality; the referee derives it independently from the finite-dimensional layer cake as quoted (lines 101 to 106) and shows the constant one is sharp for the abstract inequality (line 108). The original theorems were not independently checked. No entropy growth law, saturation time, monotone growth or logarithmic asymptotic is proved (line 152); REPORT5's law concerns populations in windows.

## Checked

Lines 101 to 108: independent derivation of ||[A, log B]||_1 <= h_2(p) from the finite-dimensional layer cake (integration in t of D log[q sigma_0 + tA](A), change of variable, centering and trace Cauchy–Schwarz, integration of min(1, 1/r)/(q + p r)); sharpness example B = diag(1 - delta, delta). Lines 138 to 150: commutator equation, sign classes, regularization r_eps h_2(p_s/r_eps), centering, energy conservation E||H delta_o||^2 = sigma^2 + 4 J^2, interaction-picture envelope, trace-norm differentiability and removal of the regularization. Line 152: coth(a/2) = 1 + 2/(e^a - 1) <= 1 + 2/a; summation of the REPORT4 tail. No numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
