# Plan Parallel Work — prepare launch instructions

## 7. Generate one prompt per launchable lane

Adapt prompts to the installed `process-issues` interface. Start with `$process-issues` when available, then include:

- lane name, exact issue numbers, and required order;
- instruction to follow `AGENTS.md` and the repository's Git workflow;
- instruction to inspect GitHub and safely sync the remote/default branch before editing;
- instruction to verify every hard prerequisite has reached the default branch;
- instruction to create or use feature branches and pull requests according to repository rules;
- explicit lane scope and likely components/files;
- known dependencies and concurrency considerations;
- names and issue numbers of other concurrently active lanes;
- instruction not to implement or update issues owned by another lane; and
- instruction to record/report a newly discovered cross-lane dependency and stop crossing that scope rather than absorb the work.

Use this shape and replace every placeholder:

```text
$process-issues

Work lane: <name>
Process issues <numbers> in this order: <order>.

Follow every applicable AGENTS.md and the repository Git workflow. Before editing, verify current GitHub state, fetch and safely synchronize with the authoritative default branch, and confirm all hard prerequisites are on that branch.

Scope: <owned outcome and likely components>. Known dependencies: <dependencies or none>. Concurrency: other Codex threads may simultaneously work on <other lanes/issues>; <specific overlap guidance>.

Do not implement or update work assigned to another lane. If this lane requires a cross-lane change, record/report the dependency and stop at the ownership boundary rather than silently absorbing that work.
```

## 8. Report the plan

Return these sections with concrete issue numbers and `None` where applicable:

1. **Request coverage**: map every requested item to an issue, completed work, or reasoned exclusion.
2. **Issues created or updated**: issue number, purpose, primary state, and dependencies.
3. **Dependency summary**: compact graph with hard versus soft relationships.
4. **Parallel work plan**: each lane, ordered issues, risk, expected repository area, and cross-lane overlap.
5. **Start now in parallel**: currently launchable lanes.
6. **Start later**: blocked lanes and the exact prerequisite that must reach the default branch.
7. **Concurrency warnings**: only meaningful repository-specific risks, each with a mitigation.
8. **Ready-to-paste Codex prompts**: one fenced prompt for every start-now lane and every explicitly optional `MODERATE` lane that is otherwise unblocked; label optional prompts clearly and provide no prompt for blocked work.
9. **Git/local synchronization status**: fetch/sync actions, branch and default-branch state, and any condition preventing clean synchronization.

Confirm that the final coverage ledger has no unaccounted item. Do not describe issue creation, labeling, or lane assignment as feature implementation.
