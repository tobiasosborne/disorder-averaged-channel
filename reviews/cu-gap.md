# cu-gap

## Verdict

REVIEW25 summary table, target 1 (Gap measures, §3): "CORRECT", "Volume-independent local bound and absolute continuity off zero, including the stated locally finite self-adjoint realisations." Detailed audit: §1 ("§3 steps 1–3", "§3 steps 4–6", "§3 steps 7–8" and the transfer table). Accepted statement 1 of §7.

## Repairs

None required in the mathematics. The node states the two realisation conditions (CORE) and (EXT) as hypotheses on an infinite graph, as the referee's accepted statement 1 does ("either the self-adjoint finite-support core condition or the local conditional-exterior self-adjoint realisation"). The report's remark that a merely abstract self-adjoint adjacency or a merely countable graph is outside the proof is kept in the node's remark Scope.

## Gaps

- A merely abstract self-adjoint adjacency, a graph that is only countable, and an infinite-degree vertex are outside the proof (REPORT25 steps 7 and 8; REVIEW25 §1 repeats this).
- The node says that steps 1 to 8 use the proof of p-gap-measure at other parameters; the transfer table of REVIEW25 §1 records which steps are free and which changed. The "free" steps (discriminant, signed algebra, chart, determinant, scalar pole identity, resolvent convergence) were not re-derived by the node.
- The value of the atom Pi_xo and of the retained mass is not determined.

## Checked

REVIEW25 §1: the radius-two ball bound 1+q^2 and the root second moment 1+h^2 deg a; the signed difference of the root and neighbour equations, the crossed bond contributing r_b^2−1 and triangles allowed; the union of two closed stars of at most m vertices, the half-open interval argument, the choice count F; the transfer table. REVIEW25 §8: exact identities for the marked chart on a graph with a triangle and the crossed-bond monic coefficient (constants.py, identities.py), rerun by the referee. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
