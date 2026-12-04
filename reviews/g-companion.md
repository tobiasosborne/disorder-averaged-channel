# g-companion

## Verdict

REVIEW7 table line 9, row "§1, marked law, identities and companion test": "Correct as written". Detailed in REVIEW7 §2, "§1.3–4, lines 46–52" (line 47).

## Repairs

None required. The referee derives the quadratic inequality X <= 2 + o(1) + sqrt(N beta X) with X = P^K_T/Pi (line 47) and confirms the distinction between nu-draws and the original ensemble; both are recorded in the Remark of the node file.

## Gaps

The criterion is a set of checkable sufficient conditions; the referee does not verify them for the lattice (a vanishing good-set defect and N beta -> 0 are not proved here; they are supplied in g-window for the axial window only). The referee states that the resolution bound on kappa is a conditional energy-integrand bound and not a gap distribution. The pencil statement (d) of the node (small ||W||, |g| ||G||) is stated qualitatively in the report and the referee does not make it quantitative here.

## Checked

Analytic checks only (line 47): sum b_k = 0 gives a negative minimizing ratio; with s = exp(log(JT) - Y) the slow side outside the band is bounded by s^2 and the fast side by 1/s; inside the band the worst pointwise error is one for Abel and at most two for sinc; the bad-set bound by partial spectral amplitude, expected squared norm at most N Pi beta. No numerical run.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
