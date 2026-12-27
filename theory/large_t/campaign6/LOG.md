# Campaign log and restart notes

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
