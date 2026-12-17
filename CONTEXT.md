# Codex Skills — maintain one workflow

Use the [task catalog](AGENTS.md) to select a skill. Each skill is a separate pipeline. Choose the earliest affected stage and follow its checks before continuing.

## Inputs

- Working input — the requested change, the selected skill and its current Git diff.
- Reference — `_shared/contributing.md`, the applicable skill entry and its linked contracts.
- For a new step, copy the [stage template](_templates/stage-CONTEXT.md).

## Process

1. Check the working tree, active issue, affected callers and installer boundaries. Keep unrelated skills untouched.
2. Preserve the top-level skill directory, frontmatter and `agents/` metadata. The installer discovers `SKILL.md` there. Keep activation, essential guardrails and the observation footer in that entry so they apply before and after stage routing.
3. Link the workflow from `CONTEXT.md`. Use numbered stage folders for ordered work. Keep procedure details in each stage's guide and reusable material in the skill's existing references, scripts or assets. These paths stay stable for installed callers and CI.
4. Update affected links and tests together. Use [the installer checks](README.md#installer-validation) for packaging changes. Carry out the checks below from the repository root.

## Outputs

Deliver the scoped files and validation evidence through the selected project's normal review workflow. Per-run artifacts stay in the consuming project, outside the reusable skills. For status, inspect the relevant run folder's results and verdicts or the existing ledger named by that workflow. GitHub remains authoritative for issue and pull request state.

## Check

Run `python -I _tools/links.py` and `python -B -m unittest discover -s tests -p "test_icm*.py" -v`. Walk from the catalog through each changed entry to its first contract. Verify the requested behavior, including any approval boundary, against the relevant tests and installed layout. Record pass or the exact failure with the review evidence. Fix broken routes before handoff.

## Portability

The root catalog, templates and tools serve maintainers. Runtime instructions stay inside each skill because managed copies may be installed independently. The short handoff convention travels with each copy. The installer bundles sibling helpers used by the recorder and review workflows. Keep their existing locations. The [link checker](_tools/links.py) and adapted templates derive from [ICM Architect](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) under its [MIT license](_tools/LICENSE).
