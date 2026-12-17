## Purpose and scope

<!-- Link the issue, cite relevant B, FR, NFR, D or T IDs and explain what changed and why. -->

## Verification

<!-- List the commands or manual steps, environment, expected outcomes and actual results. Identify failed or skipped checks and why. -->

## Privacy and source integrity

<!-- Describe any changes to file access, export, storage or network traffic. Explain how you checked that originals stay unchanged and photo data stays local. -->

## Review notes

<!-- Flag blockers, shared contract changes and decisions that need team approval. Link relevant records and evidence. -->

- [ ] I checked the diff and attachments for secrets, private media and photo-derived data, including feedback and account identifiers. Any screenshots use synthetic fixtures.
- [ ] I checked my new dated CHANGELOG.md entry against the PR base with `scripts/check_changelog.py`. It includes task IDs, rationale, tests, gaps and next step.
- [ ] I updated affected tests, Markdown and decisions and ran `uv run --locked python scripts/build_handoff.py --check`.

## Before merging into dev or main

<!-- Check this PR's latest revision on GitHub. Leave pending items unchecked. -->

- [ ] A teammate with write access approved this PR.
- [ ] GitHub Actions passed `verify (windows-latest)`.
- [ ] GitHub Actions passed `verify (macos-latest)`.
