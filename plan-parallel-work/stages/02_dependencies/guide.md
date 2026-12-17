# Plan Parallel Work — trace dependencies and overlap

## 3. Record workflow state and dependencies consistently

Use repository conventions first. When the repository uses the `process-issues` lifecycle, keep at most one primary state:

- `agent:ready`: actionable now and available for an agent to begin;
- `agent:in-progress`: an agent is actively investigating, implementing, or testing;
- `agent:waiting-on-merge`: agent implementation is complete and only completed work reaching the default branch remains;
- `agent:blocked`: implementation cannot begin or continue because of an unresolved prerequisite; and
- `agent:needs-review`: agent work is complete and a specific human review, approval, test, or action remains.

Never assign `agent:in-progress` merely because planning or issue creation occurred. Mark a newly planned issue `agent:ready` only when every hard prerequisite has reached the default branch. Use `agent:blocked` when another issue still needs implementation or its required change has not reached the default branch. Do not use `agent:waiting-on-merge` for work that has not been implemented.

Prefer GitHub native dependencies or sub-issues when the repository uses them. Also maintain a concise human-readable section when needed for portability and auditability:

```markdown
## Dependencies
- Blocked by #30 (hard; must reach the default branch): shared schema
- Blocks #32
- Related to #29 (soft ordering only): adjacent cleanup
```

Distinguish hard blockers from convenient or soft ordering. Keep reciprocal `Blocked by` and `Blocks` references consistent when editing both issues is appropriate. Include the exact issue or pull request and the condition that resolves a hard blocker; do not rely on title similarity. Record lane assignment and likely component/file scope in the issue only when repository convention supports that metadata.

## 4. Analyze likely implementation overlap

Inspect enough architecture, project structure, relevant implementation, tests, configuration, manifests, and generated outputs to predict ownership. For every proposed issue, identify likely components/files, shared contracts, and whether it can start from current default-branch state.

Build a dependency graph and classify each relationship as hard or soft. Pay special attention to foundational changes such as shared abstractions, data models, schemas, API contracts, directory restructuring, dependencies, and common helpers. Create and sequence a foundational issue when dependents cannot safely start from current default branch.

Evaluate cross-issue overlap in:

- source files, modules, classes, functions, tests, and fixtures;
- interfaces, APIs, schemas, migrations, shared types, constants, and data models;
- routing, registries, central configuration, CI/build files, manifests, lock files, versions, and package metadata;
- generated files, snapshots, documentation indexes, and other shared artifacts; and
- semantic behavior where one change could invalidate another agent's assumptions or tests.

Classify concurrency risk as `SAFE`, `LOW`, `MODERATE`, `HIGH`, or `NOT PARALLEL-SAFE`. Recommend concurrent start only for `SAFE` or `LOW`. Present `MODERATE` as optional only with a specific warning and mitigation. Sequence `HIGH` and `NOT PARALLEL-SAFE` work.
