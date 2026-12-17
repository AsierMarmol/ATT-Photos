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

## Merge requirements

The [active GitHub ruleset](https://github.com/AsierMarmol/ATT-Photos/settings/rules/29830804) protects exactly `dev` and `main`. Use a task branch for a PR into `dev` and a separate release PR from `dev` into `main`. Both require review, including documentation changes. Direct pushes, force pushes and branch deletion are blocked. The bypass list is empty.

Before reporting a PR ready, match its base branch and latest commit to the change you reviewed. Check all three results on that PR.

| Requirement | Evidence in GitHub |
| --- | --- |
| Teammate approval | At least one teammate with write access, other than the author, has approved this PR. A review request or comment alone is insufficient. |
| Windows | `verify (windows-latest)` succeeded in GitHub Actions for the current PR revision. |
| macOS | `verify (macos-latest)` succeeded in GitHub Actions for the current PR revision. |

Both checks must come from GitHub Actions. On the PR's **Checks** tab, find the [Team checks workflow](../../.github/workflows/checks.yml) and report each job separately. A queued job is waiting for a runner. Hold the merge until both jobs succeed. Report missing, cancelled, skipped or failing jobs. Keep local results and previous PRs separate.

Recheck the approval and both jobs after any push. GitHub does not automatically dismiss earlier approvals or require the branch to contain the latest base commit. Ask for renewed review if the diff changed. Resolve conflicts and outstanding change requests before merging.

### Hand off a review

Link the PR and summarize the evidence in one line. If you cannot access GitHub, mark the relevant results unverified.

```text
PR #<number> into <base> at <SHA> | Approval <state> | Windows <state> | macOS <state>
```

Name any blocker and the next action. Only an authorized maintainer may merge. Agents need explicit permission even when all checks pass. Preserve `dev` after release.

If a job name, runner label or workflow source changes, coordinate the [required checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-status-checks-to-pass-before-merging) with the repository owner. Never bypass a rule to clear a blocked PR.
