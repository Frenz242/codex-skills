# Plan Parallel Work — build and challenge the lanes

## 5. Construct work lanes

Treat an issue and a lane as different concepts. Assign each issue to exactly one lane. Let one lane contain one issue or several closely related issues that one Codex thread should process sequentially.

For each lane, record:

- lane name and exact issue numbers;
- required issue order;
- likely components/files;
- hard and soft dependencies;
- concurrency risk and rationale; and
- likely overlap with every other lane.

Keep independent work in separate lanes when it can productively run in parallel. Keep tightly coupled work together or sequence it. Do not group unrelated issues merely to reduce prompts, split tiny naturally related changes into separate lanes, or create a lane for currently completed work.

Separate lanes into:

- **Start now in parallel**: every hard prerequisite is on the default branch and cross-lane risk is `SAFE` or `LOW`;
- **Optional concurrent start**: `MODERATE` risk with an explicit mitigation; and
- **Start after prerequisite merge**: any hard dependency or unsafe foundational work remains.

Do not produce a start-now prompt for a blocked lane.

## 6. Perform an independent concurrency check

Review the proposed graph and lanes again from scratch before finalizing them. Ask whether two agents could:

- modify the same important file, shared fixture, generated artifact, manifest, lock file, central configuration, or GitHub issue;
- change or rely on the same interface, schema, data model, migration order, or behavior;
- invalidate each other's tests or require a merge order;
- independently refactor the same shared code; or
- conceal a cross-lane dependency.

Correct the plan when risk appears: move issues, combine lanes, add a preliminary foundation phase, sequence work, or downgrade the recommendation. For `MODERATE` risk, state the exact collision and mitigation. Do not leave a known `HIGH` risk in the concurrent set.

Before GitHub mutation, re-read every affected issue and pull request to avoid overwriting concurrent changes. After mutation, verify the resulting body, labels, dependencies, project fields, and issue number, then rerun the coverage and concurrency checks.
