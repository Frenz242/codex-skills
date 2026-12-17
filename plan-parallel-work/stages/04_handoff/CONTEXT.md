# 04_handoff — Prepare launch instructions

## Inputs

- Working input from the preceding stage in this run, `../03_lanes/result.md` — checked lanes and current issue states.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Generate one bounded prompt for each launchable lane, then give the owner a consolidated view of blockers.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`04_handoff/result.md` in the run folder holds the lane prompts and planning report.

## Check

Check each prompt against the exact eligible issues in order. Exclude blocked lanes from launch instructions. Finish through the [skill entry](../../SKILL.md#post-run-observation).
