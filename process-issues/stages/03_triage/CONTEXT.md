# 03_triage — Select eligible issues and review work

## Inputs

- Working input from the preceding stage in this run, `../02_intake/result.md` — issue list, branches, dependencies and open PR feedback.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Recheck live issue state and open review work, including dependencies and branch ownership, before admitting a candidate.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`03_triage/result.md` in the run folder holds the eligible scope, exclusions, pending feedback, blockers and native field inventory, verified changes and gaps.

## Check

Account for every open issue in the permitted metadata scope, including skipped fields. Verify dependencies, existing work and eligibility against live state before allocating any slot. Continue to [04_claim](../04_claim/CONTEXT.md) on pass.
