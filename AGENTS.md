# ATT Photo Cleaner - shared agent instructions

All contributors and coding agents follow this file. Keep code, communication and documentation in English. Use the same task ID through the branch, tests, log and PR.

## Start here

1. Inspect `git status --short --branch`, the diff and open work. Preserve unrelated changes. Follow the [fetch and review procedure](docs/project/github-setup.md). After **every fetch or pull**, run `uv run --locked python scripts/team_context.py` with the last reviewed SHA and planned paths when available. If offline, state that the snapshot may be stale.
2. Read [README](README.md), the latest relevant [log entries](CHANGELOG.md), [functional criteria](docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md) and [decisions](docs/source/09_Decision_and_Risk_Register.md). Latest explicit owner direction and approved decisions take precedence, then 02, then 01. Escalate unresolved conflicts.
3. Before editing, summarize what teammates changed, what it affects and what remains. Inspect every overlapping diff, changed contract and related test. Reuse existing work. The brief is an index, never a substitute for checking relevant code.
4. Pick one [task](docs/source/07_Delivery_Roadmap.md) and name its IDs, affected paths, risks and [acceptance cases](docs/source/10_Validation_and_Acceptance_Plan.md). Read additional chapters on demand. After a long session or context reset, recover the last reviewed SHA, task, decisions, pending changes and next check. Avoid replaying the entire history or reading the PDF alongside its Markdown.

## Product boundaries

- Build local desktop software. Guest access works offline. Optional Google sign-in grants neither storage access nor consent. Isolate accounts and their local review sessions. No cloud API in the MVP.
- Read only explicitly authorized roots. Never alter originals, follow unsafe links, fetch placeholders, require staging copies or upload photos or derivatives. Export original bytes to a separate new folder. Verify every output and make incomplete results explicit. Follow [sync safeguards](docs/desktop.md).
- Compare exact copies globally across A/B. Time narrows visual comparisons only. Handle missing dates and boundaries. Preserve provenance and uncertainty. One explicit decision per file across all views. Keep unreviewed files and separate corrections from exclusions.
- No ranking or automatic selection. D-11 permits synthetic preference research only. Never infer consent or preferences from retention, grouping or authentication.
- Use Python and Polars for suitable structured work. Justify exceptions. No pandas default or unapproved framework, model, threshold, scope or dependency changes.

## Finish one task

- Follow [CONTRIBUTING.md](CONTRIBUTING.md). Use a short-lived branch from verified `origin/dev`. Keep diffs focused. Do not publish, merge, change remote settings, deploy or spend without authorization. Use synthetic fixtures. Keep personal data, credentials, paths and raw logs private.
- Test behavior and failure paths. Run the locked checks. Record actual results, skipped platforms, regressions and open decisions. Never claim product readiness from a synthetic experiment.
- Add a dated entry to CHANGELOG.md for each work item. Update affected sources, tests and decision records. Require explicit approval for accepted ADRs. Follow the [handoff refresh steps](docs/desktop.md#keeping-the-handoff-current). Combine concurrent Markdown changes before rebuilding the PDF.
- **Every session ends with a summary**, including reviews and interrupted work. Give the task and revision, what changed or stayed unchanged, tests and gaps, open decisions and the next step. Keep it brief. Link the evidence instead of pasting logs. Record partial work as in progress. Read-only reviews need a reply, not a file edit. A teammate reviews before merge.
