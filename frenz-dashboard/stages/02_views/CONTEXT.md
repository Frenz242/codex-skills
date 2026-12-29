# 02_views — Choose measures and views

## Inputs

- Working input from the preceding stage in this run, `../01_brief/result.md` — dashboard brief and source data.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Inspect the grain and coverage before specifying metrics. Map each metric to a chart, comparison and date control.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_views/result.md` in the run folder holds the view list with denominators, date scope, missing-value handling, host constraints, renderers and reasons for exceptions.

## Check

Trace each proposed view to a question and reconcile its totals against the source. Continue to [03_interaction](../03_interaction/CONTEXT.md) on pass.
