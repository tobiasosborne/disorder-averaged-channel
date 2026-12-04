# M19_extrapolation — memory-kernel / transfer-tensor and signal-processing extrapolation in time

Idea. Exact (or certified) short-time data are cheap (M04, M09, short MC). Many communities extend
such data to long times: transfer-tensor method (Cerrillo & Cao, PRL 112, 110401 (2014)), numerically
"exact" memory kernels (Nakajima–Zwanzig with kernel extracted from short-time dynamics; Shi–Geva;
Kelly–Montoya-Castillo–Markland), linear prediction (as used for DMRG time series: White & Affleck;
Barthel–Schollwöck–White), Padé / Padé–Laplace and continued-fraction terminators (recursion method),
harmonic inversion / filter diagonalisation / matrix pencil, Borel–conformal resummation of the exact
Taylor series (M04 has 22–34 exact coefficients; the function is entire of exponential type
<= 2(4+W/2)), dynamic-mode decomposition. The sweep found none of these applied to quenched-disorder
averages, where the "bath" is static (infinite memory): the averaged channel is not a semigroup.

Tasks
1. Build the training data: averaged populations P(x, t | 0) (and whatever extra the method needs:
   averaged coherences, the full translation-covariant averaged superoperator on a small set) for
   t <= T_train, from `bench/common/anderson.py` with enough samples that noise is not the limitation
   (or from M04's exact series where they converge). Try T_train in {1, 2, 4, 8}.
2. Implement at least: (a) transfer tensors / discrete-time memory kernel on the population
   sub-space and on an enlarged space including nearest coherences; (b) linear prediction;
   (c) Padé / conformal-Borel on the exact series; (d) one of harmonic inversion / matrix pencil / DMD.
3. Predict P_esc on the grid for t up to 64 (R = 0, 3; R = 10 if feasible) and compare with the
   reference. Report error vs prediction horizon t / T_train by regime (weak / mid / strong W).
4. Memory: measure how the extracted memory kernel / transfer tensors decay with lag for each W.
   For static disorder the kernel is expected NOT to decay (localisation = infinite memory): quantify,
   and relate to P_esc(inf) < 1. Is there a W-dependent memory time beyond which truncation is safe?
5. Error control: does any of these come with a bound? (E.g. a rigorous statement of the form
   "if the kernel is zero beyond lag tau then …" plus an a-posteriori test.) Do the internal
   indicators (stability of prediction under change of T_train / model order) track the true error?
6. Verdict by regime, and the best achievable horizon multiplier t_pred / T_train at 1e-2 accuracy.

Read first: M08 (TCL/NZ perturbative kernels), M04, M03 (Haydock terminators), M06.
