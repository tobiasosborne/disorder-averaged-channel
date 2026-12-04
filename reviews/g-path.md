# g-path

## Verdict

REVIEW7 table line 10, row "§2, step law, rate bound, transfer rate and CLT": "Correct as written". Reason: "The reference product retains its stated scope, and the transfer calculation is at marked energy zero with the specified conditioning." Detailed in REVIEW7 §2, "§2.1–3, lines 56–76" (lines 49 and 51) and "§2.4–6, lines 78–93" (lines 53 and 55).

## Repairs

None required. The referee's qualifications are recorded in the node's Scope remark: (3) applies to the isolated path only; the lattice per-step expansion follows separately from (6) and REPORT2 (14); equality of the two exponential rates would need an upper bound uniform in energy (line 55).

## Gaps

Not refereed in the sense of a full re-derivation: the Bessel and Gamma integrals, the Hilbert–Schmidt estimates and the arcsine series are checked by reading, not by an independent numerical evaluation. The referee does not test (5a) numerically. Equality of the rates of I_{d,path}(0) and of the energy-integrated path is explicitly not established; neither is a lattice rate formula or a lower bound for the lattice by the isolated path.

## Checked

Analytic re-derivation by reading (lines 49-55): path chart with one-term signed cofactor, the weight omega = e^{s_d}/sum e^{2 s_i}; sign sum giving the coshes (bijection of ratio signs with first sign and consecutive sign products); mass one of the reference law via the Bessel integral after u=2y; maximal inequality bounds numerator at least e^{-2 sqrt(d v_h)} and denominator at most (d+1) e^{4 sqrt(d v_h)}; the printed (log 2 - gamma)/(2 ell) correction; block lower bound; Schur equation giving Lambda/K_0 -> 1 then K_0(Lambda - K_0) -> pi^2/8. The referee's auxiliary run evaluated the bridge series and static coefficient but did not check (5a) (REVIEW7 line 19).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
