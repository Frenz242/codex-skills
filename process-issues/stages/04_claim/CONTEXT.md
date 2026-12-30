# 04_claim — Group and claim work

## Inputs

- Working input from the preceding stage in this run, `../03_triage/result.md` — eligible scope, lane order and remaining capacity.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Reserve capacity and check for concurrent ownership before creating a branch or resuming a verified existing PR and posting the claim.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`04_claim/result.md` in the run folder holds the branch, claimed issues and ownership.

## Check

Confirm the branch exists before claiming issues and verify exclusive ownership and scope limits. Continue to [05_verify](../05_verify/CONTEXT.md) on pass.
