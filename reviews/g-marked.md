# g-marked

## Verdict

REVIEW7 table line 9, row "§1, marked law, identities and companion test": "Correct as written". Reason given: "They follow from the spectral expansion, scalar spectral averaging and the partial-amplitude Cauchy–Schwarz bound." Detailed in REVIEW7 §2, "§1.1–2, lines 33–44" (line 45).

## Repairs

None required. The referee adds elaborations only (line 45): formula (2) of the report is understood where Π>0; the Jacobians dv_o/dE=D(r) and |dv_x/dr|=|g|/r^2, with b_j^2=r^2/D(r)^2 in the first substitution, give precisely |g|/D(r); η=1/(2S) because the squared damping of the time amplitude is e^{-2ηs}. They are recorded in the Remark of the node file.

## Gaps

The report's arguments for items 1 and 2 are two or three sentences (expand the squared amplitude; spectral averaging at the root; change of the remaining endpoint potential to r). The referee supplies the Jacobian bookkeeping but no separate derivation of the identity for the infinite-volume pure-point case beyond summability by Cauchy–Schwarz on the endpoint masses.

## Checked

Nothing was rerun for this node. The referee's auxiliary run (review7_scratch/check.py, check.out; REVIEW7 line 19) evaluated the bridge series and the static coefficient, enumerated small path counts and read saved diagnostic arrays; none of these tests the identity directly. The report's independent 64,000-strip diagonalization agrees with the marked-sampler plateau (see g-strip).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
