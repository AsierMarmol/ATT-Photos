# Project change log

<!-- Add one dated item at the top. Preserve earlier entries and credit collaborators through Git history. Update requirements and decisions before rebuilding the PDF. See docs/desktop.md#keeping-the-handoff-current. -->

## v0.4.2 | 2026-12-17

### 2026-12-17 | B02 / R-08 - Require one teammate approval plus Windows and macOS checks

To prevent unreviewed merges, GitHub enforces [the same rules](docs/project/github-setup.md#merge-requirements) on PRs into `dev` and `main`.

**Checks** Verified ruleset 29830804. [PR #3](https://github.com/AsierMarmol/ATT-Photos/actions/runs/50106693372) and [PR #4](https://github.com/AsierMarmol/ATT-Photos/actions/runs/50110322509) passed both jobs. **Next** Verify all three before each merge.

## v0.4.1 | 2026-12-17

### 2026-12-17 | B02 / B14 / T19 - Resolve six pre-commit findings

To protect private drafts and credentials, the PDF uses only listed sources and Git ignores mixed-case OAuth filenames. The brief handles relative paths and stops on divergent history. Branches start from verified `origin/dev`. PR checks require a new dated entry. The synthetic study rejects conflicting answers for one revision.

**Checks** On Windows, 57 tests passed on each of Python 3.12.15 and 3.14.7. All 84 Git path checks and both synthetic probes passed. **Next** Review the proposed files before committing. Hosted checks and macOS remain pending.

## v0.4 | 2026-12-17

### 2026-12-17 | B02 - Keep agent context focused

After a fetch, [the team brief](scripts/team_context.py) highlights recent commits, log entries and overlaps. Agents inspect relevant diffs before editing and end each task with a short summary.

**Checks** Tests cover limits and overlaps. **Next** Recover older details from the log by task ID.

### 2026-12-17 | B02 - Share the team handoff

The PDF, eleven editable chapters, repository instructions, issue and PR templates and change log give contributors one starting point. Agent entry points delegate to AGENTS.md. The original unredacted binder stays private.

**Checks** The [PR workflow](.github/workflows/checks.yml) covers log entries, baseline tests, synthetic probes and PDF freshness. **Next** Confirm hosted Windows and macOS results after publication.

### 2026-12-17 | B14 / D-11 / T19 - Explore individual photo preferences

The [study proposal](docs/research/photo-preferences.md) and synthetic Polars probe distinguish explicit choices, optional reasons, ties, neither and skipped questions.

**Checks** Tests cover consent, withdrawal, revisions and separation from retention actions. **Next** Human studies, learned ranking and model selection remain open.

### 2026-12-17 | B03 / B11 / D-09 / D-10 - Adopt desktop delivery

The owner selected desktop software for local processing and folder comparison. [ADR 0001](docs/adr/0001-local-desktop.md) covers offline guest mode, optional Google identity, local folders, external drives and offline copies from sync clients. Direct provider APIs are deferred.

**Checks** The [synthetic probe](docs/evidence/desktop-probes.md) verified exact copies, collision handling and unchanged bytes. **Next** Test OS permissions, authentication, package distribution and scale.

### 2026-12-17 | B02 - Reproduce the development environment

[PR #1](https://github.com/AsierMarmol/ATT-Photos/pull/1) introduced uv, Ruff, pytest, Polars and repository checks on dev. [PR #2](https://github.com/AsierMarmol/ATT-Photos/pull/2) promoted the same files to main.

**Checks** Setup passed on Windows. **Next** Continue desktop feasibility work.

## v0.3 | 2026-12-17

The original handoff defined the browser-based scope, immutable originals, similarity evaluation, manual review and export. The v0.4 platform and access decisions supersede its browser delivery assumptions. The technical and validation details now live in the [editable chapters](docs/source/01_Project_Scope.md).
