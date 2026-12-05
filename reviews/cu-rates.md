# cu-rates

## Verdict

REVIEW25 summary table, target 9 (Spatial envelopes and Abel rate, §§8.1, 8.3): "CORRECT AFTER REPAIR", "The estimates stand. Restrict the open fixed-disorder equality claim to dimensions D >= 2. The chain rate is already in the record." Audit §5 (scope repair, "§8.1 steps 1–3", "§8.1 steps 4–6", "§8.3 steps 1–4", "§8.3 step 5", transfer table). Accepted statement 9 of §7.

## Repairs

Scope repair (REVIEW25 §5): the open claim of equality r_- = r_+ at fixed disorder is restricted to D >= 2; on the chain u-rate (b) gives r_- = r_+ = -log(2Mh Lambda) at every h > 0, and its expansion (c) the same leading strong-disorder terms with a sharper remainder. The universal enclosure (8.1) needs no chain theorem, so no change to the inequalities or their proof was needed. The node's (a) says only the enclosure and that equality is not asserted; the remark Repair records this.

## Gaps

- Outside acceptance and not in the statement: the sharper finite-h bound of a-bracket steps 1 to 4; the compact positive-tau bound of a-abel-rate (f) (t-rate (a) in dimension D); the minimising-energy formula; general fixed-h equality of the plateau envelopes in D >= 2 (the zero-width comparison is one-sided). The higher-dimensional transfer of these is unchecked and supplies no input to (1) or to the fixed-width rate.
- In (c) the confinement regime is read as D = 3, 0 < h <= h_0 (the cubic certificate), where the report says "the certified regime of §4"; this reading is the transcriber's and does not strengthen the statement.
- The proofs of b-upper, b-shell, b-walk, b-lower, a-slab, a-abel-rate and a-width are reused at the new geometry (remark Transfer); the transcriber wrote "of b-walk" where the report writes only "step 2" etc.

## Checked

REVIEW25 §5 and §8: the segment log-height Jacobian and anchored form, and the endpoint inverse under the column-row shear, checked by exact identities (identities.py); the elementary inequalities were verified as arithmetic ("valid at the stated threshold and increasing in margin"); the checkerboard-symmetry argument for the upper bound at very small h (every hypercubic dimension). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
