# 02_review — explain changes and obtain approval

## Inputs

- Working input — `../01_inventory/result.md` and pinned source trees for eligible copies.
- Reference — `guide.md` and [comparison helper](../../scripts/compare.py).

## Process

1. Follow the [review guide](guide.md) and inspect the actual full-tree differences.
2. Describe impact, risks, source and exact proposed revision per copy.
3. Ask the user which specific updates or missing skills to approve; wait before any dependent mutation.

## Outputs

`02_review/result.md` holds per-copy comparison evidence, proposed actions and the user's exact selections or pending/refused status.

## Check

The human explicitly approves each action against its source, copy and reviewed revision. Record the decision and agent `check.md`; pending/refused copies do not proceed. Send only approved actions to [apply](../03_apply/CONTEXT.md).
