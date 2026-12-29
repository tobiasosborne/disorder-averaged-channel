# Campaigns 7 and 8 handoff

**29 December 2026 · Work stopped at the owner's request.** This checkpoint preserves the research since `515c7c5`. All new arguments are unrefereed. The four main targets remain open. The [result graph](../dag.md), paper and ledger are unchanged.

The [Campaign 8 plan](../theory/large_t/campaign8/PLAN.md) records the assignments and how to compare the results. The four reports are unfinished. Read their scope and stopping notes before using any claims.

| Saved draft | What remains unresolved |
|---|---|
| [UPPER](../theory/large_t/campaign8/proofs/UPPER.md) and [clipping checks](../theory/large_t/campaign8/checks/UPPER/clip.py) | Decay of the total plateau inside the remaining windows, including all continuous mass. |
| [CENTRE](../theory/large_t/campaign8/proofs/CENTRE.md) and [plaquette check](../theory/large_t/campaign8/checks/CENTRE/plaquette.py) | A localisation test at zero. The current and Fermi estimates still have a missing power. |
| [FOUR](../theory/large_t/campaign8/proofs/FOUR.md) | An upper count that also excludes failures invisible to the Hall jumps. |
| [RANK](../theory/large_t/campaign8/proofs/RANK.md) | The four independent spectral functionals at the actual energies, their weights, the instantaneous scaling limit and the moment law. |

**Interruption in FOUR.** The saved draft ends at §7. Both polynomial error estimates needed to use its counting test remain open. The last progress report suggested a possible reduction to size $O(R\log R)$ for the pointwise escape test. That lead is unverified. The run was cancelled during shutdown.

The preceding work is indexed in the [Campaign 7 results](../theory/large_t/campaign7/RETURNS.md). The [reading copy](../theory/large_t/campaign7/reading-copy.pdf) covers Campaign 7 only. The [restart plan](attack-plan.md) and [finite tests](finite-window-tests.md) describe the starting point.

# Campaign 6 handoff

**28 December 2026 · Research stopped at the usage limit.** The four-response conjecture remains open for the square lattice with flux $2\pi/3$, nearest-neighbour hopping and iid Gaussian disorder of strength $1/5$. Everything in [Campaign 6](../theory/large_t/campaign6/) is an unrefereed working draft. No claim has been promoted into the [result graph](../dag.md), paper or ledger.

## What survived

The [plan](../theory/large_t/campaign6/PLAN.md) defines the model, probes and conjecture. The [log](../theory/large_t/campaign6/LOG.md) records how the first 18 attempts were compared. The [adviser’s notes](../theory/large_t/campaign6/ADVISER.md) give the last saved cross-checks and alternatives. The [working questions](../theory/large_t/campaign6/synthesis/RESEARCH_NOTES.md) are earlier leads.

| Commit | Contents |
|---|---|
| `8bd291e` | Baseline before Campaign 6 |
| `a76e135`, `ba400b9` | Plan, briefs and first-round source proofs A–I |
| `b4f3c4f` | Last push before interruption, including PHASE, HALL and FINGERPRINTS |
| `b554148` | Ten follow-up drafts J–N, eight synthesis drafts, four partial internal reviews, the updated adviser file and earlier working questions |

All 23 outstanding runs reported a quota failure. Each left material on disk. A completed proof step or an executive summary inside a recovered file does not establish that the author finished checking the chapter. Recovery preserved the mathematical text, with minor whitespace cleanup. No new proof attempts were commissioned.

## Reading the claims

**Hall changes and escape.** [HALL §§1–4](../theory/large_t/campaign6/synthesis/HALL.md) proposes net changes $+1,-2,+1$ across the three certified windows and the plateau bound

$$
 P_R(\infty)\ \ge\ \frac{2}{125\,\max(R,55000)^2}.
$$

[HALL1](../theory/large_t/campaign6/reviews/HALL1.md) reconstructs the signs. [HALL2](../theory/large_t/campaign6/reviews/HALL2.md) checks the coefficient arithmetic. Both stopped mid-review. Their source snapshots differ from the committed chapter only by a final blank line. The middle change could be concentrated at one energy. The count of four isolated transitions and the exclusion of additional exceptional regions remain open. The escape bound includes any continuous mass.

**One response per energy.** [PHASE Theorem 12](../theory/large_t/campaign6/proofs/PHASE.md) proposes a conditional transfer from scalar escape to every local coherent probe, for single times, time windows and the plateau. It requires infinite norm of a pinned solution, singularity of the conditioned law on **disorder fields**, concentration (12) and scalar limits (13). Concentration already implies full mass. Using the theorem to infer full mass without establishing that input would be circular. Four positive weights and four independent functionals would still be needed for rank four.

[PHASE1](../theory/large_t/campaign6/reviews/PHASE1.md) covers the phase argument and root changes. [PHASE2](../theory/large_t/campaign6/reviews/PHASE2.md) covers the plateau implication and boundary comparison. These checks are partial. [LEAD](../theory/large_t/campaign6/proofs/LEAD.md) gives the underlying probe and mask estimates. [FINGERPRINTS](../theory/large_t/campaign6/synthesis/FINGERPRINTS.md) gives candidate separating probes on positive-mass sets. Separation at the proposed transition energies remains open.

**Limits of the conjecture.** [RANK](../theory/large_t/campaign6/synthesis/RANK.md) and [G2](../theory/large_t/campaign6/proofs/G2.md) describe auxiliary models with four unit jumps and response ranks 1, 4 and 8. Their long bonds put them outside the fixed Hamiltonian. Hall data alone would thus be insufficient in that wider class.

## Where the interrupted work ends

| Sources | Last material on disk and limits |
|---|---|
| [J1](../theory/large_t/campaign6/proofs/J1.md), [J2](../theory/large_t/campaign6/proofs/J2.md) | Tests for a real boundary value and for divergence of the squared resolvent column at a fixed energy. Neither test is settled at the proposed centres. |
| [K1, Theorem 10](../theory/large_t/campaign6/proofs/K1.md), [K2, Theorems 8 and 11](../theory/large_t/campaign6/proofs/K2.md) | Two approaches to shifted time intervals of length proportional to $R^2$. K2 proposes a mean escape floor of order $1/(R^2\log R)$ with a very large time constant. The logarithm remains. |
| [L1](../theory/large_t/campaign6/proofs/L1.md), [L2](../theory/large_t/campaign6/proofs/L2.md) | Magnetic phase recovery under the pinned law. L2 Proposition 16 gives a counterexample to extending uniqueness to arbitrary formal solutions. |
| [M1](../theory/large_t/campaign6/proofs/M1.md), [M2](../theory/large_t/campaign6/proofs/M2.md) | M1 Theorems 3 and 6 claim finite **complex** limits in probability at each fixed energy and a graph or equivalent-product alternative for the field law. This leaves the branch at each critical energy undecided. M2 stops after the resampling bound in Proposition 2. |
| [N1](../theory/large_t/campaign6/proofs/N1.md), [N2](../theory/large_t/campaign6/proofs/N2.md) | N1 reaches Corollary 3 on extracting annular mass. N2 reaches Theorem 2 on energy variation and an Abel tail. Neither completes the implication from positive transport to a nonregular column. |

The other interrupted chapters cover [mass](../theory/large_t/campaign6/synthesis/MASS.md), [inverse-square saturation](../theory/large_t/campaign6/synthesis/SATURATION.md), [factorisation](../theory/large_t/campaign6/synthesis/FACTORISATION.md), [moments](../theory/large_t/campaign6/synthesis/MOMENTS.md), [time windows](../theory/large_t/campaign6/synthesis/WINDOWS.md), [scales](../theory/large_t/campaign6/synthesis/SCALES.md) and [current](../theory/large_t/campaign6/synthesis/CURRENT.md). The current chapter ends at §3. The longer calculation is in [H1](../theory/large_t/campaign6/proofs/H1.md).

**Ideas mentioned at interruption only.** The adviser suggested factoring analytic moments of Cayley transforms to identify the conditional root law. The saved adviser file ends before that argument. M1 contains a separate written derivation of a related alternative. N2 mentioned a possible threshold at $a=\sqrt{2}$, and the windows synthesis mentioned a stronger small-gap current bound. Neither appears as a finished argument in the corresponding file.

## Verification boundary

The graph check passed for 567 nodes. Regeneration in a disposable copy reproduced the graph, ordering, route files and closure. Only the build date differed. The existing [H1 symbolic and rational checks](../theory/large_t/campaign6/checks/H1/algebra.py) passed. These checks cover bookkeeping and selected algebra. Formal review under the [project rules](../CLAUDE.md) is outstanding. For prior magnetic inputs use [REVIEW58 §6](../theory/large_t/REVIEW58.md) with the [pending transcription audit](../consolidation/audit/PENDING5.md).
