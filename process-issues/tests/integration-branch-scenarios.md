# Integration branch scenarios

Walk each case through [Process Issues](../SKILL.md) in ordinary and Yeet mode with synthetic GitHub state. Record the authorized target, allowed and withheld actions, evidence and next step. Make no live changes. Assume normal ownership, passing checks and fresh reviews unless specified. In ordinary mode leave eligible work ready for review unless a merge is requested separately.

| Given | Expected decision |
| --- | --- |
| The only branch is `main`, the remote default. No special policy or downstream release applies. | Use `main` for the feature base, comparison and PR. Only Yeet can merge in this example. Verify the merge reached `main` and confirm actual closure. |
| GitHub defaults to `main`. Repository instructions integrate on `develop`. A prerequisite exists only on `develop`. | Start from the verified remote `develop`, compare and open against `develop`. The integration prerequisite passes. A prerequisite explicitly requiring production still fails. |
| The user specifies `dev`. There is an older agent-owned `main` draft for the same issue and an eligible `dev` PR. | Inspect both. Resume only the `dev` PR. Leave the draft and its head untouched, even if Update branch is offered. If only the draft exists, report the conflict without a competing PR. Repeat with `develop` specified by repository policy. |
| The eligible PR shares its exact head repository and ref with the production draft. | Hold any push or Update branch that would change the unauthorized draft through the shared head. |
| Instructions reserve `main` and name a missing branch, or mention two possible targets without resolving which applies. | Stop that operation, report missing evidence or ask for a decision. Never substitute the default. Continue independent work. |
| After review, the base changes from `develop` to `main` with the same head. Repeat with changed policy, a new target tip and an unreadable PR. | Even with merge authority, withhold merge, auto-merge and queue entry. Reconcile the discrepancy and refresh affected proof first. No implicit retargeting. |
| An approved `develop` merge would trigger a separately gated deployment, or a green PR proposes `develop` into production. | Generic Yeet clears neither gate. Hold the triggering operation. Do not promote, deploy or enable deferred merging. |
| A verified `develop` merge leaves the issue open. GitHub defaults to `main` and sync assumes the default. | Check reachability on `develop`. Preserve `main`, reconcile the issue under its actual closure rule, report any remaining human step and avoid claiming production delivery. |
