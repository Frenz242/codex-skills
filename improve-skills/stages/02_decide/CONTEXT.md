# 02_decide — Choose and evaluate an action

## Inputs

- Working input from the preceding stage in this run, `../01_review/result.md` — verified findings and evaluation baseline.
- Reference for this step, `guide.md`.
- Reference before changing a skill, `../../references/evaluation-and-publishing.md`.

## Process

1. If the user requested a dry run, keep all actions and reporting read-only. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Choose the existing-skill, new-capability or no-change path. Compare against held-out evidence before recommending any change.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_decide/result.md` in the run folder holds the evidence-based disposition, holdout results or a human decision request.

## Check

Match each disposition to the applicable evidence threshold and reject changes that weaken safeguards. Finish through the [skill entry](../../SKILL.md#post-run-observation).
