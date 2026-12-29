# Sync After Merge — report synchronization

## 5. Handle repository-file changes

Normally change no repository files beyond the safe Git synchronization. If repository policy stores issue metadata in a tracked file and reconciliation genuinely requires editing it, follow the repository's branch and pull-request workflow. Do not create a feature branch or pull request merely to record that synchronization ran.

## 6. Report completion

Give a concise report with:

- local branch/state before and after synchronization;
- authoritative remote/default branch and the commit now synchronized locally;
- relevant merged PR numbers, titles, and merge commits or URLs;
- issues changed and the exact body, dependency, label, native Status and Type, checklist, comment, or closure changes, including skipped or unverified fields;
- issues now ready to work on;
- issues still waiting on merge and the exact PR, branch, implementation, or dependency awaited;
- issues needing human review and the exact action required;
- issues still blocked and each remaining blocker;
- stale or conflicting workflow labels corrected;
- open feature-branch integration needs, divergence, local changes, permission failures, or other conditions preventing a complete clean sync.

Say explicitly when no local or GitHub changes were necessary. Do not describe newly ready issues as implemented or fixed.
