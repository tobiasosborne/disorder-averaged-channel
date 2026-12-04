# f-cut

## Verdict
Accepted. REVIEW3 table line 3: "section 8 source response, concavity, curvature and (24): Correct as written. The positive curvature measure has mass at most n_D." Line 4: "(25), absolute sample interference, and multiple cuts: Correct as written." Line 5: "passage of the deterministic-cut bound to the lattice: Correct as written." Line 6: "radius-10 escape, factor two and benchmark constants: Correct as written." Line 7: "(26) and improved strong-disorder Cesaro rate: Correct as written." Text: section 1 (lines 37-49).

## Repairs
None required. The referee records details (curvature measure may have a singular part, the conditional density bound sqrt(n_D) times the sup norm of rho_sigma, the two squared integrals in (25), the identity I_{B^c}(t) = -I_B(t), the two spatial errors for the improved rate) that are kept in the remark Check.

## Gaps
- The bound concerns deletion of cross-band interference only (line 47: "the negative band still evolves within its spectrum"); closely spaced levels on the same side of all cuts are not treated (see f-target).
- The passage to the lattice is for deterministic energy cuts; it "requires no infinite-volume interpretation of a fixed-index cut" (line 45).
- The improved Cesaro rate is conditional on the refereed truncation of REPORT2 (node s-cesaro) in its certified regime, "in particular sigma/J >= 17.40"; it is not a statement at the benchmark.

## Checked
Line 47: "At the specified ratio the coefficient is 16.627045108... in units of 1/(JT). The three reported upward roundings are valid." The referee ran no sampling (line 33) and did not rerun the report's 9x9 finite-difference check of the curvature identity. By reading: concavity of the rank-k and positive-contraction variational problems, Rayleigh-Schrodinger second derivative, the Fubini and null-set arguments for simple charts, Cauchy-Schwarz for (25), strong resolvent convergence with zero spectral mass at a deterministic endpoint, the checkerboard conjugation, and the N-1 index cuts for (26).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
