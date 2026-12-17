# Desktop workflow and team handoff

The [scope](source/01_Project_Scope.md), [functional criteria](source/02_Functional_Requirements_and_Acceptance_Criteria.md) and [decision register](source/09_Decision_and_Risk_Register.md) govern the product. [ADR 0001](adr/0001-local-desktop.md) records the platform change. These are intended workflows. Only the [isolated probes](evidence/desktop-probes.md) have evidence so far.

## What the user can expect

1. **Enter as a guest or sign in with Google.** Guests can work offline without a provider account. Explain that guest work is temporary before they begin. Keep signed-in review sessions on this device under the verified account. Switching users hides saved work. Never attach a guest's decisions to a new account implicitly.
2. **Choose Clean or Compare.** Select or drop one existing folder per collection. A drop uses the same validation as the picker. Show the selected roots and request confirmation before scanning. Report inaccessible items separately. Do not follow links outside the authorized roots.
3. **Check availability.** Use local files, removable disks and available-offline copies in Google Drive for desktop, OneDrive or Dropbox. Where availability is uncertain, defer the item before opening it. Explain how to prepare an offline copy and retry. Do not request cloud credentials, follow shared URLs or initiate bulk downloads.
4. **Review.** Compare exact bytes globally, narrow expensive visual work with metadata and evaluate fallback candidates. Allow multiple retained photos and corrections. Unreviewed files stay retained. An uncertain cross-folder match never counts as confirmed absence.
5. **Export.** Verify a new folder separate from both inputs. Prefer a local destination outside synced folders. If a folder may sync, explain that the provider could upload the copies and request explicit confirmation or another location. Never direct private working data there. Revalidate source bytes and report any incomplete output. Exclusion leaves originals untouched.

## Identity and cloud storage are separate

For M0 use synthetic accounts and no live tokens. For a future Google desktop integration, use the system browser, authorization code flow with PKCE and an established identity library. Validate issuer, audience, expiry and nonce. Identify the local owner by verified issuer and subject. Ask only for necessary identity claims. Do not store tokens in source, environment examples or photo state. Test sign-out, expiry, cancellation and reconnection without exposing another session.

[Google's desktop authorization guide](https://developers.google.com/identity/protocols/oauth2/native-app) and [OpenID Connect guidance](https://developers.google.com/identity/openid-connect/openid-connect) inform this design. Sign-in grants no Drive permissions. Evaluate direct Drive access in phase 2 and OneDrive or Dropbox in phase 3 only after a new review. No cloud API or provider compatibility claim is implied today.

Use provider-specific offline controls for [Google Drive](https://support.google.com/drive/answer/2375012?hl=en), [OneDrive](https://support.microsoft.com/en-us/onedrive/save-disk-space-with-onedrive-files-on-demand-for-windows) and [Dropbox](https://help.dropbox.com/sync/access-files-offline). A selectable filename alone is insufficient proof that the original bytes are local.

## Keeping the handoff current

Use [AGENTS.md](../AGENTS.md) for all agents and [CONTRIBUTING.md](../CONTRIBUTING.md) for the team workflow. Pick an ID from the [backlog](source/07_Delivery_Roadmap.md). Coordinate shared interfaces before editing. End each task with a dated entry in [CHANGELOG.md](../CHANGELOG.md) covering the ID, outcome, reason, tests, gaps and next step. Keep entries newest first. Preserve other contributors' entries. Record scope or contract changes in the register and an ADR with explicit approval.

### From fetch to handoff

| Moment | What to communicate |
| --- | --- |
| Start or resume | Last reviewed revision, relevant teammate changes, overlapping files and the acceptance case you will verify. |
| New upstream work | Recheck every affected contract and prior decision. Explain whether it changes your plan. Keep local work intact. |
| End or pause | Task, revision, outcome, evidence, untested paths and next action. Identify any changes still present only in the working tree. |

Use the [briefing commands](project/github-setup.md#start-a-task) to find new work. For a long-running task put the last reviewed SHA and the pending check in the task entry. The next contributor can use that SHA to resume. Keep private details out of summaries.

### Write and verify a change log entry

Group related edits in one entry under the current version. Use a distinct heading, a real date and a task ID or issue number. Preserve earlier entries in order. Record corrections in a new entry. Link longer evidence separately and summarize milestones without replaying the full history.

```md
### YYYY-MM-DD | B02 - Short title

What changed and why. Link the affected code, decision or evidence.

**Checks** Actual results and gaps. **Next** What remains.
```

Run `uv run --locked python scripts/check_changelog.py origin/dev` for a feature PR. Use `origin/main` for a release. CI compares the new entries with the PR base. Reviewers check the accuracy of the evidence.

### Regenerate the shared PDF

Review the contents of every changed input. The generator reads only the paths in `HANDOFF_SOURCES` in [build_handoff.py](../scripts/build_handoff.py). Add a new chapter or ADR there only after reviewing it for publication. Keep private notes outside those files.

Update the editable Markdown first. To start a new handoff revision add a heading like `## v0.5 | YYYY-MM-DD` above the previous release. Refresh the PDF from the repository root with the following commands. Only the build command needs ReportLab. It runs in an isolated environment and may need a package download.

```sh
uv run --no-project --with reportlab==4.4.10 python scripts/build_handoff.py
uv run --locked python scripts/build_handoff.py --check
```

Check the contents, links and page breaks visually. Include the sources, log and regenerated [handoff](../ATT_Project_Handoff_Context.pdf) in the same PR. When changes overlap, integrate both sets of Markdown and rebuild once. Never resolve a PDF conflict by discarding a contributor's source changes. Keep the historical unredacted archive, real photos, labels and credentials private.
