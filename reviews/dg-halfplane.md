# dg-halfplane

## Verdict

REVIEW52 (referee gpt-6.2-astra, author gpt-6.2-sol, one round): verdict row 1, "CORRECT": "Exact relaxed images, uniform norm forgetting, relative path-length contraction, unique stationary law for the fresh-layer kernel, and the clean symbol. Only the driving layers are iid." Statement 1 of section 6 is eligible; the proof steps 1-7 are in section 1. The relaxed-image formula and the weighted proof are the REVIEW51 section 1 argument specialised to this geometry; the infinite-port degeneracy is handled directly (section 1.5).

## Repairs

None. The referee states no repair for this row.

## Gaps

None recorded for this node. Only the driving layers are iid (the referee's scope); the set estimate (5) and the Lipschitz form of the forgetting bound, which NODEMAP's row does not list, are in this node because dg-corners, dg-ranks, dg-cylinder and dg-sweep use them; they come from the same section 1 proofs.

## Checked

The clean calculation of section 1.7 was reproduced exactly by the referee's script at rational decaying roots; the two imaginary-part identities were checked on a noncommuting singular-coupling example; the author's direct dense code checks and 12 sine integrals passed. These are identity and constant checks (closed-form or exact rational computation), which is the ground for the status checked. REVIEW52 \S1.7 derives the clean symbol independently by a whole-line column and the method of images, without the surface recursion; the "12 sine integrals" and the "direct dense code checks" are the author's (REVIEW52, paragraph "Reproduction": "The author's checks through radius 320, direct dense code checks, and 12 sine integrals also passed"), not the referee's, and "through radius 320" belongs to the cut distances of dg-corners. Not reproduced exactly: the exact image (3), the diameter and Lipschitz bounds (4), the set estimate (5), the length contraction, measurability, stationarity, uniqueness and covariance; the referee read them analytically.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
