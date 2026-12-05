# ch-plateau

## Verdict

REVIEW27 summary table, item 2, "Sharp plateau equivalent": **CORRECT**. Scope: "The bounds (6) and the strictly positive coefficient (13), with the boundary-series truncation estimate." Detailed verification: §2 "§5 ⟨1⟩1" to "§5 ⟨1⟩4–5" and §6. Accepted statement 2 (REVIEW27 §7): "With β=2Mh Λ(0), (6) holds from d_0(h,1/2), and Q_d(∞) ~ 𝔠_h β^{d−1} d^{−2} at fixed h>0, with 𝔠_h = 8πh Z_0 ⟨C_s a_0,H⟩²_{Π_0}/[(1−β)v_h^{3/2}√κ_h] > 0. The boundary series has L¹(t dΠ_0) truncation error at most C_d G_r² D/√N after its N-th term for N ≥ ⌈2D⌉."

Second referee (REVIEW27b), §(a), (b), (c): REVIEW27b summary table, item 2, "Sharp plateau equivalent": **CORRECT**. Decisive check: "The physical denominator gives the soft-killed kernel exactly. The boundary series and killed local limit give (13), with a finite positive pairing."

## Repairs

None required.

## Gaps

- The arithmetic of 𝖢_tr is not displayed in the report (the sum Σ_{j>N} j^{−3/2} ≤ 2/√N is the transcriber's); unrefereed.
- The numerical value of 𝔠_h is not an output of the proof. The independent floating-point transfer calculation (REVIEW27 §6) has no interval certification; its digits are uncertified (REVIEW27: "The mesh normalization is used to check the prefactor after factoring out this large base effect"; base, truncation and extrapolation uncertainties are substantive, REVIEW27b Comparison item 5).
- No finite-distance error bound for the equivalence is proved (see `ch-open`).
- The node restates the boundary function and the analytic family of `ch-local` (a) because the proof of `ch-local` and the construction share the same step; the Placement remark says so.

## Checked

- The author's exact script `theory/large_t/scratch27/check.py` (the chart Jacobian, 78 Schur cofactors on a rational 13-site interval, the two-lead denominator (9), the rank-one shear derivative): rerun by the referee; identities only.
- The referee's independent transfer calculation at h = 1000/2309 (REVIEW27 §6), with mesh and truncation variation; its table is reproduced in the node; the second referee found its coordinate change valid (REVIEW27b Comparison item 5). Floating point; not a certificate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
