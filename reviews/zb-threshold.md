# zb-threshold

## Verdict

Verdict table row 1 (REVIEW42 line 7): "1. Signed confinement and spectral type | CORRECT | Both closed half-lines, with the respective walk theorem below. The reproduction notes correct a mesh description." Section 1 (lines 25 to 48): steps 1-2, the certificate audit, the independent reproduction, step 3, steps 4-5. Accepted statement 1 (line 127): "If mu <= 2.6586513 and w >= 11.110, or if mu <= 2.662343 and w >= 11.135, then for every integer R >= 0, sup_t P_R(t) <= (4+e^{80027}) .999975^{d/2}. H is almost surely of pure point spectral type. Tomar v2, Theorem 1.1, supplies the first hypothesis; Couronne's introductory theorem in arXiv v2 and published abstract supply the second." Lines 15 to 23: both upper inputs were checked "at the full-text theorem level"; "The walk automata, Lean builds and Jensen's enumerations were imported literature results. The local reruns certify the implications from these bounds."

## Repairs

No repair of the mathematics. One correction of a description (line 29): the radial/cap mesh pair (.00025, .00012) of REPORT42 section 4 describes the run at 11.110; at 11.135 the command argument 100 gives (.001, .0005). Applied in step <2>2 of the node file and recorded in its remark Repair.

## Gaps

The walk bounds themselves are literature (`in-saw2`); the referee did not recompute the automata of Couronne and Tomar, the Lean builds or the enumerations (lines 19-23, 107). The bound of Tomar is a preprint, reported by its author as checked in exact integers and formalised in Lean. Steps 3 to 5 (finite prefactor of the walk count, exterior sum, infinite volume) were read by the referee (lines 38-48), not recomputed. The status `checked` rests on the reruns and the independent program for the signed-pivot calculation, not on any check of the walk bounds.

## Checked

Lines 107 to 109: all author certificate commands of REPORT42 section 4 rerun under nice -n 10 with single-thread libraries and no bytecode: "The two pivot outputs match all saved integer fields. The entire scalar output matches byte for byte". Lines 29 and 36 (independent reproduction): the referee wrote review42_scratch/independent.py from the paired-loss inequalities, importing no author code or saved grids; at 11.135, required loss <= .6450121, attained loss >= .6450129 on 829 accepted rectangles, tilted product strictly between .99994895006 and .99994895007 (independent11135.out); line 109, at 11.110, required loss <= .6452421, attained loss >= .6452444 on 833 rectangles, tilted product strictly between .99997379612 and .99997379613 (independent11110.out). Referee outputs of the author's certificates: review42_scratch/pivot11110.out, pivot11135.out, constants.out. Table (lines 31-34): Lambda .354854 and .355084; required loss upper .645238967 and .645018109; attained loss lower .645240382 and .645018196; accepted leaves 2170 and 3775; mu_0 alpha(h_0) upper .999923799 and .999898954; e^delta mu_0 alpha(h_0) upper .999973797 and .999948951. Line 46: the upper bound on the logarithm of the first prefactor term is 80025 at either endpoint, allowing the stated 80027. Line 19: the exact rounding comparison of Tomar's rational 105432502045487/39656386815908 < 2.6586513 was checked locally. Interval arithmetic and exact integers; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
