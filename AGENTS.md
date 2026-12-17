# ATT Photo Cleaner - shared agent instructions

Everyone uses English and the same task ID across the branch, tests, log and PR.

## Start here

1. Inspect `git status --short --branch`, diffs and open work. Preserve other changes. After **every fetch or pull**, [run the brief](docs/project/github-setup.md#start-a-task) with `uv run --locked python scripts/team_context.py`. Supply the last reviewed SHA and planned paths when known. Flag stale offline data.
2. Read [README](README.md), relevant [log entries](CHANGELOG.md), [criteria](docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md) and [decisions](docs/source/09_Decision_and_Risk_Register.md). Latest owner instructions and approved decisions take precedence, then 02, then 01. Escalate unresolved conflicts.
3. Before editing, inspect overlapping diffs, changed contracts and related tests. Summarize teammates' changes, impact and remaining work. Reuse existing code.
4. Pick one [task](docs/source/07_Delivery_Roadmap.md). Identify IDs, paths, risks and [acceptance cases](docs/source/10_Validation_and_Acceptance_Plan.md). Read Markdown chapters on demand and use the PDF for layout review. On resuming, recover the reviewed SHA, task, decisions, pending changes and next check from the brief and relevant sources.

## Product boundaries

- Build local desktop software. Guest access works offline. Optional Google sign-in grants neither storage access nor consent. Isolate accounts and their local review sessions. No cloud API in the MVP.
- Read only explicitly authorized roots. Never alter originals, follow unsafe links, fetch placeholders, require staging copies or upload photos or derivatives. Export original bytes to a separate new folder. Verify every output and make incomplete results explicit. Follow [sync safeguards](docs/desktop.md).
- Compare exact copies globally across A/B. Time narrows visual comparisons only. Handle missing dates and boundaries. Preserve provenance and uncertainty. One explicit decision per file across all views. Keep unreviewed files and separate corrections from exclusions.
- No ranking or automatic selection. D-11 permits synthetic preference research only. Never infer consent or preferences from retention, grouping or authentication.
- Use Python and Polars for suitable structured work. Justify exceptions. No pandas default or unapproved framework, model, threshold, scope or dependency changes.

## Finish one task

- Follow [CONTRIBUTING.md](CONTRIBUTING.md). Make focused changes on a short-lived branch from verified `origin/dev`. Use synthetic fixtures. Keep personal data, credentials, paths and raw logs private.
- Test behavior and failure paths. Run the locked checks. Record actual results, skipped platforms, regressions and open decisions. Never claim product readiness from a synthetic experiment.
- Add a dated entry per work item. Update sources, tests and decision records. Accept ADRs only with explicit approval. Combine concurrent Markdown edits before [rebuilding the PDF](docs/desktop.md#keeping-the-handoff-current).
- **Every session ends with a summary**, even if interrupted. Include task, revision, progress, evidence, tests, gaps, decisions and next step. For read-only reviews, reply without editing files.

## Before any merge

Task PRs into `dev` and releases from `dev` into `main` [require one teammate approval](docs/project/github-setup.md#merge-requirements) and two successful GitHub Actions jobs, `verify (windows-latest)` and `verify (macos-latest)`. Report the target, head SHA, approval and both results. Stop on missing evidence. Never bypass protection. Get explicit authorization to publish, merge, change remote settings, deploy or spend.
