# Campaign log and restart notes

**Recovery, 28 December 2026.** Work stopped at the usage limit. The [handoff](../../../docs/handoff.md) indexes the saved drafts and records where the checks stopped. Treat the plans and suggested follow-ups below as historical. No run was resumed during recovery.

This is a research workspace on top of 8bd291e. Nothing in this directory has been promoted into the graph. Use [the plan](PLAN.md) for the conjecture, [the common brief](briefs/COMMON.md) for the proof standard and [REVIEW58 §6](../REVIEW58.md) for the primary certified inputs. Read [PENDING5](../../../consolidation/audit/PENDING5.md) before relying on transcriptions.

## First round, 27 December 2026

All nine pairs of independent attempts were commissioned on GPT-6.3 Astra at extra-high reasoning effort. One file per attempt in proofs/. Each brief names the two competing methods. The first letter names a problem, the digit a method. For comparison, give priority to unconditional claims for the fixed magnetic Gaussian model, then to quantified implications with genuinely independent hypotheses, then to sharp obstructions. Check both proofs and record disqualifying gaps. A selected author can merge useful arguments from both attempts. The source attempts remain available as drafts. An internal challenge is separate from the owner-selected referee of a new report.

| Brief | Primary question |
|---|---|
| [A](briefs/A.md) | Does all site mass remain in the atomic plateau? |
| [B](briefs/B.md) | How many distinct transition energies are forced by the Hall information? |
| [C](briefs/C.md) | Can the inverse-square lower bound be improved? |
| [D](briefs/D.md) | Why should two endpoint marks factorise? |
| [E](briefs/E.md) | Do distinct energies give independent local spectral densities? |
| [F](briefs/F.md) | What determines the time scale and the full moment hierarchy? |
| [G](briefs/G.md) | Is the rank predicted by the Hall staircase identifiable or even correct? |
| [H](briefs/H.md) | Can the current estimates give a power gain? |
| [I](briefs/I.md) | Can one obtain a joint scaling law from finite systems or positive spectral measures? |

The lead proof explores local spectral conditioning at a fixed energy and its relation to the two endpoints. Check each mass, scale, and order of limits separately. In particular a positive lower bound on escape including continuous spectrum does not certify the same size of the atomic response. The conjecture requires the infinite plane, followed by either the instantaneous joint limit or the plateau first and the spatial limit second.

## Primary sources available locally

The December 4 scratch checkout retains the two papers listed in [the local reference guide](../../../refs/README.md) under its refs/ directory and the Becker–Yang manuscript under its theory/large_t/review58_scratch/web/ directory. The [September 23 OpenAI manuscript](https://github.com/openai/math/tree/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026) takes a real hopping matrix and a uniform single-site law. Its repeated use of transpose symmetry, including in its scattering argument, prevents direct application here. It is an idea source only. No PDFs from that checkout are redistributed. The two magnetic proofer reports after REVIEW58 are research leads subject to the status qualifications in the common brief.

## Recovery

Start with the plan. Consult the brief for a given problem, read each saved source proof and its own summary, then any synthesis and challenges. Preserve partial work as such if a run was interrupted. In each proof separate imported facts, new derivations, assumptions, and examples outside the model. The project graph remains the authority for accepted and checked results. Re-run tools/dag.py check at the project root and compare a fresh emit in a disposable copy if needed. No site sampling or eigenvalue fits are required.

## First selection and follow-up questions

Two independent oriented calculations in B give the same cut signs. B1 was selected for the Hall synthesis because it also converts the magnitude of the index into an escape coefficient. B2 keeps a separate diagnostic for the central split and a count based on finite tests. E1 was selected for the common fingerprint argument because its estimates concern sharp spectral intervals, including at a prescribed energy. The analytic smoothing result in E2 has a distinct range of applicability.

A conditional route through an energy pinned at one site is now the focus of [J](briefs/J.md). Its two tasks are the reality of the limit in probability and divergence of the squared column at a *fixed* Hall energy. A separate pair [K](briefs/K.md) attacks the exact diffusive clock after a proposed improvement of the sufficient time window in H2. Read [the scientific adviser's note](ADVISER.md) alongside the attempts for the critical dependencies.

## First round complete

The 18 source attempts are in proofs/. They remain unrefereed. The current composition choices and the main reasons follow.

| Pair | Choice for composition | Reason |
|---|---|---|
| A | A2 | Explicit equivalences on finite squares that detect continuous mass. Check the sharper exterior estimates of A1 alongside them. |
| B | B1 | Exact sign and a quantitative bound charging the absolute size of a Hall change. B2 supplies a separate transport test. |
| C | C1 | Consequences of saturation for the localisation of individual atomic states and the timing of higher moments. Compare with C2 on resonances. |
| D | D2 | The fixed-energy change-of-root argument reaches individual times as well as the plateau. D1 adds uniform sharp shells and a finite test. |
| E | E1 | Pointwise estimates and separation on sets of strictly positive spectral weight. E2 also treats analytic spectral smoothing. |
| F | F1 | An individual-time rate conditional only on a plateau upper power. Retain the moment transfer arguments of F2 where justified. |
| G | G2 | Full operator models testing the proposed equality. Incorporate G1's restrictions on what can be reconstructed. |
| H | H2 for lower bounds, H1 for the independent upper bound | Sparse spectral clusters and the dyadic current drop attack different sides. |
| I | I1 | Transfer between finite scales and the infinite plane. Combine with positive gap tests in I2. |

The first new follow-up pairs are [J](briefs/J.md), [K](briefs/K.md) and [L](briefs/L.md). They target the one-site physical criterion, the exact diffusive window, and a possible magnetic phase ambiguity in an energy-conditioned law. The local sign question is substantive because the field prevents a reduction to real eigenfunctions.

The small [H1 symbolic and rational checks](checks/H1/algebra.py) replayed successfully. The prescribed result graph remains at 567 nodes. These checks do not replace a mathematical audit.

## Fixed-energy revision and the first assembled chapters

The proposed implication in [PHASE](proofs/PHASE.md), Theorem 12, now works with arbitrary shrinking widths and two independent Fourier twists. The proof uses phase uniqueness at nonreal flux, two-site transversality, conditioning at the root and a zero-one law. The local assumptions are singularity on disorder fields and infinite norm after tuning. Distinguish both from the spectral type on energies. The proof also needs the separate scalar (12) and (13). A challenge to the singularity and extremality conditions is in [M](briefs/M.md). [N](briefs/N.md) tests whether the spatial or dynamical assumption can force the infinite norm condition.

The first two assembled chapters are [HALL](synthesis/HALL.md) and [FINGERPRINTS](synthesis/FINGERPRINTS.md). HALL §4 proposes an escape coefficient of $2/125$, with the same radius threshold as A10. FINGERPRINTS §§1–3 give pointwise spectral densities at every real energy and a fixed set of probes which work on sets of explicitly bounded below integrated density of states. The latter is not a result at the actual transition energies. Independent challenge notes will be tracked separately. All new derivations remain unrefereed.
