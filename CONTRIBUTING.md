# Contributing to ATT Photo Cleaner

These rules apply to teammates and coding agents. Use English for project files, commits, issues and reviews. Read [AGENTS.md](AGENTS.md) for the order of authority and [the desktop baseline](docs/desktop.md) for shared product boundaries.

## Plan a change

1. Pick a [backlog item](docs/source/07_Delivery_Roadmap.md) or an agreed issue. Identify the relevant [FR or NFR](docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md), [decision](docs/source/09_Decision_and_Risk_Register.md) and [acceptance scenario](docs/source/10_Validation_and_Acceptance_Plan.md).
2. Check `git status --short --branch`, existing implementations, tests and open work. Coordinate files and shared interfaces before starting. Preserve other contributors' changes.
3. State what will change, what is out of scope and how to verify the result. For a substantial technical choice, copy the [ADR template](docs/adr/template.md) to a numbered file. Record alternatives and evidence. Update the register after explicit approval.

## Branch and commit

Use a short-lived branch for each task and separate working directories for concurrent agents. Follow the [fetch and review procedure](docs/project/github-setup.md#start-a-task) first. With a clean tree, branch directly from the freshly fetched and verified `origin/dev`. This preserves local `dev` and keeps any extra local commits out of the new branch.

```sh
git switch --no-track -c spike/d-03-desktop-access origin/dev
```

Use `<type>/<id>-<short-description>` when practical. Other examples include `feature/fr-04-metadata`, `test/fr-21-export` and `docs/b02-onboarding`. Make small commits with an imperative summary and the relevant ID, such as `test: cover filename collisions (FR-21)`. Use `feat`, `fix`, `test`, `docs`, `chore` or `spike` as appropriate.

## Protect private data

- The GitHub repository is public. Share the sanitized current handoff, Markdown, instructions and change log. Keep the v0.3 archive private. Review [the GitHub guide](docs/project/github-setup.md) before publishing.
- Keep personal media, private datasets, real filenames, paths, EXIF, hashes, thumbnails, embeddings, manifests, decisions, preference labels and reasons outside Git. Keep them out of logs, tickets, notebook outputs, screenshots and CI artifacts.
- Use small synthetic fixture generators. Publish only reviewed, anonymous aggregate measurements with provenance. Do not scan personal folders, access a real Google account or test a sync provider without separate authorization.
- Treat selected and dropped source folders as read-only. Defer cloud-only files. An account login never grants access to local paths or Google Drive. Test guest behavior and same-device account isolation separately. Keep preference research voluntary and independent of retention and export.
- Store secrets outside the project. Never embed credentials or service secrets in desktop packages. Review example configurations, staged files and earlier commits. Avoid force-adding ignored files. [Git ignore rules](.gitignore) cannot detect sensitive content inside an allowed file.

## Check your work

Use [the documented environment](README.md) from the repository root in PowerShell or a macOS shell. Stage only reviewed files with `git add -- <paths>`.

```sh
git status --short --branch
git diff --cached --stat
git diff --cached --check
git diff --cached
uv lock --check
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest -q
uv run --locked python scripts/check_repository.py
```

The repository script checks representative paths and flags tracked files that match repository or checkout exclusions. Review file contents and history separately.

Include focused tests with behavior changes. Use clear names, typed interfaces and short docstrings for public behavior and invariants. Handle cancellation and recoverable errors explicitly. Use Python and Polars for suitable tabular work. Document exceptions and justify new dependencies with compatibility, license and version evidence.

For M0, record OS, hardware, runtime, fixture, source and destination types, expected result, observed result and limitations. Separate cold and warm runs. Mark unavailable checks **Not run**. Require real platform evidence for compatibility claims.

## Keep the handoff current

Every work item needs a dated entry in [CHANGELOG.md](CHANGELOG.md). Use the [entry format and PR base check](docs/desktop.md#write-and-verify-a-change-log-entry) before rebuilding the handoff. Keep both contributors’ Markdown changes during conflicts, then regenerate the PDF once.

## Review and integrate

- Use the [issue templates](.github/ISSUE_TEMPLATE/) and [PR template](.github/pull_request_template.md). Open task PRs into `dev` and release PRs from `dev` into `main`. Include scope, changed behavior, privacy impact, acceptance evidence, local results and remaining risks.
- Ask a teammate with write access to review privacy, original-file integrity, failure handling and acceptance criteria. Escalate unresolved scope or architecture questions to the team.
- Follow the [merge requirements](docs/project/github-setup.md#merge-requirements) on both branches. Verify one teammate approval and successful Windows and macOS jobs in [GitHub Actions](.github/workflows/checks.yml) on this PR. A review request or local test result alone is insufficient.
- Resolve conflicts on the task branch with the affected contributors. Compare both versions, retain intended changes, rerun checks and request renewed review. Never discard work or force-push to resolve a conflict.
- The authorized maintainer integrates approved PRs. Agents need explicit authorization for remote operations, merges, changes to repository settings or deployment.
