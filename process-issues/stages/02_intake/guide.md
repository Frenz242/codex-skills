# Process Issues — reconcile the inbox

## 3. Import and synchronize the TODO inbox

After creating or relabelling an issue, [mirror its native fields](../../references/issue-board.md). Always continue to the triage sweep, even with no inbox.

1. Look only for `TODO-INBOX.md` at the repository root. Its absence is valid; record zero imports and synchronizations, then continue.
2. Before importing new entries, reconcile every checkbox entry ending in `(GitHub issue #123)` or the legacy `(imported as GitHub issue #123)` marker. Query the exact issue. Before replacing or compacting the TODO item, compare all descriptive continuation lines, acceptance criteria, dependencies, and other useful context owned by that item with the issue body and comments. Add only unique, relevant context to the canonical GitHub issue using the repository's normal issue format. Compact the TODO entry only after that transfer succeeds; if the issue update fails or ownership of the continuation text is ambiguous, leave the complete TODO item unchanged and report the synchronization failure. Then replace the complete item with one concise line using the issue's current canonical title:

   ```markdown
   - [ ] <canonical GitHub issue title> (GitHub issue #123)
   ```

   Use `- [x]` only when completion is supported by more than the issue's closed state. Inspect `stateReason`, closing references, comments, linked pull requests, and [completion evidence](../../references/integration-branch.md#completion-and-sync). For implementation work, verify the outcome reached the integration branch and any separately required destination. When an issue was closed as a duplicate, retarget the TODO marker to the unambiguous canonical issue and synchronize against that issue; if the canonical issue is unclear, leave the TODO unchecked and report it. Keep the TODO unchecked and report it when an issue was closed as not planned, invalid, or otherwise without evidence that the tracked outcome was completed, unless explicit repository policy says the TODO should be retired. A reopened issue is unchecked. An open pull request, `agent:waiting-on-merge`, completed branch, or claimed implementation is not completion. Preserve the item's indentation, list nesting, all unrelated headings, notes, entries, and surrounding formatting. If the issue cannot be retrieved, leave the entry unchanged and report the synchronization failure rather than guessing. Reconciliation must be idempotent and must not duplicate entries or markers.
3. Review the remaining untracked, unchecked entries. Import only entries that describe an actionable, repository-scoped change. Leave headings, context notes, checked untracked entries, and vague ideas unchanged.
4. Before creating an issue, search open and closed issues with `gh issue list` or `gh search issues` using distinctive title terms, error messages, component names, and acceptance criteria. Also search relevant open pull requests and branches that may already implement the work.
5. Treat an entry as a duplicate when an existing issue covers the same desired outcome and material scope, even if wording differs. Do not create another issue. Preserve unique useful inbox context in the canonical issue before compacting the TODO item, retarget the marker to that canonical issue, and determine its checkbox state using the evidence rules in step 2 rather than open or closed state alone.
6. For a new issue, preserve useful context from the inbox in GitHub: reproduction steps, actual and expected behavior, logs, screenshots or links, environment details, acceptance criteria, dependencies, and limitations. Do not invent missing facts. Choose the most appropriate `type:*` and priority labels; add `agent:ready` only when the item is sufficiently clear, safe, and unblocked.
7. Follow the closest applicable repository issue template when creating the issue and preserve its required sections.
8. Only after issue creation succeeds, replace the complete original inbox item with the concise canonical title format from step 2. Keep it unchecked because importing means tracked, not completed. The GitHub issue becomes the permanent source of the full description and acceptance criteria.

An issue is eligible for `agent:ready` only when the available information is enough to determine:

- the current behavior or present state;
- the desired behavior or outcome;
- the affected area or component;
- the material acceptance criteria; and
- how the result can be tested or verified.

Not every issue requires formal reproduction steps, but bugs should normally include them when reasonably possible. Do not invent missing product requirements. Apply `needs:decision` when a missing fact could materially change the implementation.
