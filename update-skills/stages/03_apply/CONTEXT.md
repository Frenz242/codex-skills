# 03_apply — apply approved actions and verify active files

## Inputs

- Working input — `../02_review/result.md`: exact human approvals, manifests and pinned source trees.
- Reference — `guide.md` and only the owning installer's documented application procedure.

## Process

1. Follow the [apply guide](guide.md), rechecking every approved identity before writes.
2. Use the owner-supported pinned installation path and preserve prior versions/local work.
3. Reinventory active paths and compare all approved files after installation.

## Outputs

`03_apply/result.md` lists updated, installed, current, refused, skipped, failed and unverified copies, exact revisions, verification and reload requirements.

## Check

Compare active resolved files to approved candidate manifests, verify removals and ensure all unapproved copies remain unchanged. A second read-only comparison must report successful copies current. Record per-copy `check.md` and exact failures; never claim success from an installer exit alone. Return to the [observation footer](../../SKILL.md#post-run-observation).
