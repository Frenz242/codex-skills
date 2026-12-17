# 03_lanes — Build and challenge the lanes

## Inputs

- Working input from the preceding stage in this run, `../02_dependencies/result.md` — dependency graph and shared surfaces.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Assign each issue once. Revisit the proposed lanes from scratch before authorizing launch prompts.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`03_lanes/result.md` in the run folder holds the checked lanes with launch order and blocked work.

## Check

Repeat the concurrency review independently. Each issue must have one owner and compatible neighbors. Continue to [04_handoff](../04_handoff/CONTEXT.md) on pass.
