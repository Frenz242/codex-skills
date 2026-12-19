# 01_inventory — account for installed copies

## Inputs

- Working input — `request.md` at the run root: scope and host/project metadata.
- Reference — `guide.md` and [source mappings](../../references/sources.md).

## Process

1. Follow the [inventory guide](guide.md), discovering actual host roots before scanning.
2. Resolve copies, aliases, installer ownership and source evidence without altering installations.
3. Pin available upstream revisions and record per-copy gaps.

## Outputs

`01_inventory/result.md` contains roots checked, every copy and resolved destination, method, source/subtree evidence, revisions and unresolved cases.

## Check

Account for every discovered copy, including broken/inaccessible aliases. Write a per-copy `check.md` verdict. Continue eligible copies to [review](../02_review/CONTEXT.md); failed copies remain untouched.
