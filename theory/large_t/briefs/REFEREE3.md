# Referee brief for the reports of campaign 3

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md` first,
then `theory/large_t/briefs/COMMON3.md` (what the author was told) and the author's brief `BRIEF<n>.md`.

You referee `theory/large_t/REPORT<n>.md` (n given in your task). You are a different model from the author.
The project's only real failure is a confident, plausible, wrong claim entering the record; your acceptance is
what turns a claim into a recorded result. Be strict.

1. Check every statement the summary marks PROVED or PROVED MODULO, step by step. For each numbered step: is the
   claim true, and does the justification prove it? Recompute every constant and threshold. Check every use of
   an earlier result against the node file `nodes/<id>.tex` (hypotheses, ranges of parameters, the exact form
   used); a citation of a result with status other than `accepted` or `checked` in `dag.md` is a gap unless the
   report proves what it needs. Check the order of limits and the uniformity claimed (in the volume, in d, in
   h, in time). Rerun the report's scripts; add independent exact or deterministic checks of your own where a
   formula can be tested (save them under your scratch directory). Sampled tests are labelled as sampled and
   decide nothing.
2. Where a step fails, try to repair it. Write every repair out in full: the corrected statement and the
   corrected steps, with constants. If a statement is false, give the counterexample.
3. Verdict per numbered result of the summary: CORRECT; CORRECT AFTER REPAIR (repair written out);
   NOT PROVED (say what is missing); FALSE. Then a list of the statements that may enter the record as
   `accepted`, in their final wording, with their hypotheses and constants, and the earlier nodes each one's
   proof uses.
4. Say whether the report's claims of novelty or of improvement over earlier nodes are accurate.
5. Do not edit the report, `nodes/`, `dag.md`, `paper/`, `reviews/`. Write `theory/large_t/REVIEW<n>.md` and
   scratch under `theory/large_t/review<n>_scratch/`. No git commands that change the repository. No subagents.

Your final message: the verdict table and the list of statements that may be recorded as accepted.
