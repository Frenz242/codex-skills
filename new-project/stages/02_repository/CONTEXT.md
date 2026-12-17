# 02_repository — Establish repository ownership and workflows

## Inputs

- Working input from the preceding stage in this run, `../01_scope/result.md` — approved scope, existing Git state and repository choices.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Determine whether Git applies. Resolve the authoritative remote and permissions before bootstrap, branch changes or workflow configuration.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_repository/result.md` in the run folder holds the repository identity, branch and workflow configuration with any pending approvals.

## Check

Check local ownership and remote identity before writing. Verify each applicable GitHub setting or identify the precise blocker. For a local project record which steps do not apply. Continue to [03_structure](../03_structure/CONTEXT.md) on pass.
