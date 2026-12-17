# 01_review — Assess evidence

## Inputs

- Working input from the run root, `request.md` — explicit scope, selected skills and authorized history.
- Reference for this step, `guide.md`.

## Process

1. For a dry run use read-only operations throughout, including handoffs and observations. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Run the read-only review first. Separate repeatable findings from isolated events and attribute each to its owner.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`01_review/result.md` in the run folder holds the sanitized findings with counts, counterexamples and ownership.

## Check

Verify each finding against current behavior and label coverage gaps before selecting an action. Continue to [02_decide](../02_decide/CONTEXT.md) on pass.
