# 04_deliver — Build and validate the dashboard

## Inputs

- Working input from the preceding stage in this run, `../03_interaction/result.md` — interaction plan and target project.
- Reference for this step, `guide.md`.
- For Fluent implementation and checks, `../../references/fluent-foundations.md`.
- For the dashboard's persistent records, `../../references/component-history.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Build against the actual project stack. Check the same selection at desktop and mobile widths and inspect empty and error states.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`04_deliver/result.md` in the run folder holds the dashboard or plan, verification results and limitations. For builds and revisions link the dashboard's persistent component history and counts.

## Check

For builds, exercise the applicable scenarios on the actual dashboard, compare displayed values with their source and [reconcile component counts](../../references/component-history.md#recount-and-check). For plans, walk the proposed decisions and identify checks that require implementation. Finish through the [skill entry](../../SKILL.md#post-run-observation).
