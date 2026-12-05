# Audit of prefix wp (REPORT55, REVIEW55): packet launches, finite-time certificate, far-energy sector

Method. The ten nodes `nodes/wp-*.tex`, the ten records `reviews/wp-*.md`, `consolidation/rename/wp.md`, `consolidation/dagrows/wp.md` and the `wp-` rows of `consolidation/NODEMAP.md` were compared with REPORT55 and REVIEW55 (both read in full; references are to sections and steps of those files; BRIEF55 is not a source). Every number of the numerics tables was compared with REPORT55 (identical). Recomputed independently: the packet decimals, `I_4`, `c_2`, `V_0` on a direct two-dimensional grid; `q(16J)`, the thresholds 15.75896759 and 15.93706432, the exact rational test `4^4 < a_0^8 (16-4 sigma)^3`, `26 e^{-15/2}`, the series sums, and `2 e^{-72/sigma^2}` against `2.74e-6`; `beta_8^2` and the four upper bounds at `w = 8`; the sign and enclosure of the `wp-selector` decomposition on a small patch; the Schur identity of `wp-far` step 1.3. The nine cited dependencies exist with statuses accepted, checked or input. Two corrections change the content of a statement (A), one of them by deleting an unsupported clause; the rest are of notation, citation and wording.

## The points of the brief

**(1) wp-plateau.** Statement and proof follow REVIEW55 section 8 row 2 (CORRECT AFTER REPAIR) and section 2 word for word, with the repair (the explicit bound on the double-counted overlap) applied. The supplied steps 1.1, 1.5 and 1.7 are routine (see table). The one-line closing of 1.7 is now explicit: `| sum |a|^2 - sum |b|^2 | <= (||a||+||b||) ||a-b|| <= 2||a-b||`. The cited parts of `p-gap-measure` and `p-pointwise` exist and are what the proof uses. The multiplier `Pi_r` is renamed `Theta_r` (the dictionary reserves `Pi`).

**(2) wp-energy.** Faithful to REPORT55 3.1 and REVIEW55 section 1. Packet constants and the window error `sqrt(eps)` / `eps + sqrt(eps)` agree; the three variances are kept apart.

**(3) wp-certificate.** The repair (section 8 row 6) is in the statement and a Repair remark. One clause of (b4), "so the bound at `s=0` is `2[sum |psi(x)|^2 g_{j(x)}(T) + k_0]`", has no support in REPORT55 or REVIEW55 and is deleted (A). The dependency on `wp-plateau` is used. The labels (6),(7) in step 1.4 are those of `ft-certificate`.

**(4) wp-far.** Constants digit-exact; `q(16J)` and the threshold recomputed; the Holder step is the referee's. The statement (b) and step 1.9 had changed the packet support set from the square `B_beta` of the dictionary (sup norm, exterior `B_{beta+d-1}`) to an `ell^1` ball (A; restored). Step 1.10 arithmetic (`2.73e-6 + 0.001652 < 0.00166`) was false as written although the conclusion holds; now `epsilon < 2.74e-6`, `epsilon + sqrt(epsilon) < 2.74e-6 + 0.0016554 < 0.00166`. Statement (c): "effect of norm at most one" replaced by "effect `0 <= D <= I`". Reserved `Pi` renamed `Y`, reserved `h` renamed `fraktur h`. Provenance corrected to verdict row 6 (CORRECT AFTER REPAIR), listed as row 7 of the section 8 table.

**(5) wp-continuum.** Faithful; the remark labelled "Not refereed" is retitled "Outside the statement" and notes that REVIEW55 section 4 step 1 reviewed the cell-average claim. Hsu and Labbe stay outside input, conditional.

**(6) wp-selector.** Faithful; interval (8) agrees with the exact-arithmetic claim; decomposition checked.

**(7) wp-queries, wp-detector.** Faithful. `wp-detector` (d): `L_f <= sqrt(2/e)/10 < 0.086` (was `<`).

**(8) wp-numerics, wp-open.** Tables identical to REPORT55; statuses numerics and open. The sentences "did not re-solve" are softened to "does not report having re-solved" (node and review record). `wp-numerics` keeps a local `Pi^{(L)}` with a superscript (see Unresolved).

**(9) Statuses, dependencies, local letters.** Heads equal NODEMAP and `dag.md`: `wp-energy`, `wp-plateau`, `wp-certificate`, `wp-detector`, `wp-selector`, `wp-queries`, `wp-continuum`, `wp-far` accepted; `wp-numerics` numerics; `wp-open` open. `\nref` citations of statement and proof equal the head list for all ten nodes (checked by script). `rename/wp.md` gained `Theta_r`, `Y`, `fraktur h` and the square `B_beta`.

## Supplied passages

| node, location | passage | printed / routine / new | new mathematics? yes/no |
|---|---|---|---|
| wp-plateau, step 1.1 | translation and Fourier setup of the kernel | routine algebra from the definitions | no |
| wp-plateau, step 1.5 | splitting of the momentum-transfer sum | routine; verified | no |
| wp-plateau, step 1.7 | `|sum|a|^2 - sum|b|^2| <= 2||a-b||` | one-line Cauchy-Schwarz, now written out | no |
| wp-certificate, step 1.4 | labels (6),(7) of `ft-certificate` | citation only | no |
| wp-far, step 1.3 | Schur identity for the deleted operator | routine; verified | no |
| wp-far, step 1.10 | the rational test and the decimals | printed in REVIEW55 section 6; recomputed | no |
| wp-selector | positive-height decomposition sign | routine; verified on a small patch | no |

None of the supplied passages is new mathematics.

## Per-node corrections

| location | source | what differed | severity | action |
|---|---|---|---|---|
| wp-certificate (b4) | REPORT55 3.2, REVIEW55 section 8 row 6 | clause "so the bound at s=0 is 2[...]" not in sources | A | deleted |
| wp-far (b), step 1.9 | REPORT55 3.6; dictionary `B_R` | `ell^1` ball in place of the sup-norm square | A | restored `B_beta`, `B_{beta+d-1}` |
| wp-far step 1.10 | REVIEW55 section 6 | `2.73e-6` and `0.001652` false as written | C | `2.74e-6`, `0.0016554` |
| wp-far (c) | REPORT55 3.6 | "effect of norm at most one" | C | "effect `0 <= D <= I`" |
| wp-far | dictionary | reserved `Pi`, `h` | C | `Y`, `fraktur h` |
| wp-far provenance | REVIEW55 section 8 | row numbering | C | corrected |
| wp-plateau | dictionary | reserved `Pi_r` | C | `Theta_r` |
| wp-plateau 1.7 | REVIEW55 section 2 | closing inequality implicit | C | written out |
| wp-detector (d) | REPORT55 3.3 | strict `<` for `L_f` | C | `<=` |
| wp-continuum remark | REVIEW55 section 4 | label "Not refereed" | C | retitled, note added |
| wp-numerics remark, reviews/wp-numerics.md | REVIEW55 section 6 | over-strong negative | C | softened |
| rename/wp.md | brief | missing rows | C | added |

## Unresolved

1. `wp-numerics` uses a local `Pi^{(L)}_{psi,f}` (open-square diagonal ensemble), a reserved letter with a superscript. Left: it is local, sampled, labelled in the rename table, and used in no statement of an accepted node.
2. `nodes/test.sh wp` reports "undefined references/commands: 2"; these are font-shape warnings of the class (Commissioner bold), the same as in other prefixes, not references of the wp nodes.

## Counts

Displays compared: all numbered displays of REPORT55 3.1 to 3.6 (displays (1) to (12)) and the tables of sections 4, 7 (numerics). Corrections: A 2, B 0, C 10 (listed above). `nodes/test.sh wp`: COMPILED, no overfull box wider than 5 pt, no missing characters. `tools/dag.py check`: passed, 0 errors.

## Owner's decisions (2026-12-05)

- Both severity-A corrections stand: the unsupported clause of wp-certificate (b4) is deleted; wp-far (b) and
  step 1.9 use the dictionary's square `B_β` again.
- No supplied passage is new mathematics. No supplemental referee report is commissioned for this prefix; no
  status changes.
- The application of wp-continuum to the mollified white-noise operator stays in a remark as an outside input
  (Hsu–Labbé, as the referee reports it; not read in the project); the limit of the lattice family is open.
- The local `Π^{(L)}` of wp-numerics stays (sampled, local, used in no accepted statement).
