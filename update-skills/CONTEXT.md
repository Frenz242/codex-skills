# Update Skills — review approved upstream changes

Keep the [entry safeguards](SKILL.md) active. This is a three-step ICM pipeline built with ICM Architect: inspect, obtain a human decision, then apply and verify.

| Stage | Job |
| --- | --- |
| [01_inventory](stages/01_inventory/CONTEXT.md) | Account for copies and reliable upstream sources |
| [02_review](stages/02_review/CONTEXT.md) | Explain pinned changes and obtain specific approval |
| [03_apply](stages/03_apply/CONTEXT.md) | Apply only approved actions through their owners |

Mirror these stages in a private local run folder outside installed skills and synced storage. The first input is `request.md` at that run root. Each step writes `result.md` and an agent `check.md` beginning `pass` or `fail: <reason>`. Reference paths resolve beside the contract; working paths resolve in the mirrored run. Record per-copy verdicts, so a failure does not block independent copies. A person supplies approvals; an agent check cannot substitute. Never put local inventory, paths or approval records into reusable source mappings.
