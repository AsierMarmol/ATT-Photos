# GitHub setup and branch checks

## Clone and verify

With Git and [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, run these commands in PowerShell or a macOS terminal.

```sh
git clone --branch dev https://github.com/AsierMarmol/ATT-Photos.git
cd ATT-Photos
uv sync --locked
uv run --locked pytest -q
uv run --locked python scripts/check_repository.py
```

See [README.md](../../README.md) for the full check sequence.

## Start a task

In an existing checkout, inspect the branch, worktree and remote first.

```sh
git status --short --branch
git remote get-url origin
git branch -vv
```

Verify that `origin` points to the intended repository. When authorized to fetch, record the last reviewed `origin/dev` SHA first. Replace `REVIEWED_SHA` with that commit and use your planned paths. Omit `--since REVIEWED_SHA` on your first review. Use `.` for the whole repository.

```sh
git rev-parse --verify origin/dev
git fetch --no-tags origin refs/heads/dev:refs/remotes/origin/dev
uv run --locked python scripts/team_context.py --since REVIEWED_SHA ./apps/desktop ./tests
```

Run the brief after every fetch or pull. Keep the previous SHA when resuming or after pulling, even if HEAD moved. Without `--since` the comparison starts at the common ancestor of HEAD and the last fetched dev. If the fetch or comparison fails, stop and inspect the references and both histories. A missing, divergent or rewound history needs review before choosing a new baseline.

The brief reads local references and shows up to five first-parent commits, three shared log entries and six overlapping paths. It flags case variants for Windows and macOS. Inspect all overlaps with `git show` and `git diff`. Coordinate unpushed work through issues and PRs.

Preserve uncommitted changes. With a clean tree, verify the freshly fetched `origin/dev` commit matches the one you just reviewed. Start the task branch directly from it.

```sh
git rev-parse --verify origin/dev
git switch --no-track -c spike/d-03-desktop-access origin/dev
```

This keeps local `dev` intact even if it has extra commits. The new branch has no upstream until publication. Never reset a teammate’s work or force-push.

## Verify the PR scope

Before publishing an authorized feature PR to `dev`, inspect every outgoing commit for sensitive files, including files removed in later commits.

```sh
git fetch --no-tags origin
uv run --locked python scripts/team_context.py --since REVIEWED_SHA .
git log --stat origin/dev..HEAD
git diff --check origin/dev...HEAD
git diff origin/dev...HEAD
```

Publish only the reviewed task branch. For a release PR from `dev` to `main`, compare the remote branches directly.

```sh
git log --oneline origin/main..origin/dev
git diff --stat origin/main...origin/dev
git rev-parse origin/dev
```

Confirm the tested commit, target branch, [hosted checks](../../.github/workflows/checks.yml) and [teammate approval](../../CONTRIBUTING.md) before merging. Report local and hosted results separately. Preserve `dev` after release.
