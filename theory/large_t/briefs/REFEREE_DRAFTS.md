# Referee brief for the unrefereed drafts (campaign 3)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md` first.

Fifteen rows of `dag.md` have status `draft`: derived, never refereed, or refereed only in part. You referee
the group named in your task. For each node of your group:

1. Read the node file `nodes/<id>.tex` and its source (column "source" of its row in `dag.md`: sections of
   `theory/large_t/REPORT.md`, or manuscripts under `sessions/2026-12-04_chat_session/`, or `theory/REGISTER.md`
   and `theory/plans/*`). Where the node and the source differ, say so; the source is what was derived, the node
   is what the record states.
2. Check every statement and every step. Recompute every constant. Where a step is missing, try to supply it;
   where a statement is false, give the counterexample or the corrected statement with its proof.
   Deterministic or exact checks are welcome (save scripts under your scratch directory); sampled tests must
   be labelled as sampled. Gaussian disorder only. Two- and three-site systems only as checks of formulas.
3. Verdict per node, one of:
   - ACCEPT: every statement of the node is proved by the proof as written (list trivial repairs, if any, with
     the exact replacement text);
   - ACCEPT AFTER REPAIR: correct after the repairs you write out in full (exact statements and proof steps);
   - PARTIAL: say exactly which numbered parts are proved and which are not;
   - REJECT: with the reason.
   Be strict: a referee who accepts a wrong statement has failed; a referee who withholds acceptance from an
   unclear proof has not.
4. Do not edit `nodes/`, `dag.md`, `paper/`, `reviews/` or any report. Write only your review file
   `theory/large_t/REVIEW_D<k>.md` (k given in your task) and scratch under `theory/large_t/review_d<k>_scratch/`.
   No git commands that change the repository.

Format of the review: a table of verdicts at the top; then per node: what was checked, how, each defect with
its location, each repair written out, each constant recomputed. Your final message: the table of verdicts.
