<!-- Revised from the v0.3 handoff, pp. 11–13. The original PDF remains a historical snapshot. -->

# Feasibility assessment

Version 0.4 · 17 December 2026

[ADR 0001](../adr/0001-local-desktop.md) sets the direction for a local desktop application. Test Windows and macOS first. The exact supported versions, packaging, UI framework, processing model and capacity remain open. The Python development environment and native Polars smoke test are available. End-to-end desktop feasibility is **not yet verified**.

## Questions that gate the MVP

| Capability | What could fail | What would establish feasibility |
| --- | --- | --- |
| Local folders, drag and drop and external drives | A link escapes an authorized root, a disk disconnects or two paths point to the same folder. | Compare the picker and drop inventories. Reject unsafe paths, never follow a link outside the root, and reconnect only after revalidating the source. |
| Desktop sync folders | A visible file may need a download, or a provider may replace it during a scan. | Use synthetic fixtures with Google Drive for desktop, OneDrive and Dropbox. Check availability before opening files. Defer cloud-only or uncertain entries and explain how to make them available offline. |
| Local Python and Polars | A packaged dependency fails to load, large batches block interaction or interprocess copies exhaust memory. | Compare typed inventory, date grouping, joins and counts with known fixture outputs. Verify startup, cancellation and responsiveness on each proposed desktop build. |
| Local CV and formats | Decoder support, orientation, memory and model licensing may differ. | Use known JPEG and PNG originals. Separately evaluate HEIC/HEIF with approved fixtures, including preview, metadata and byte-preserving export. Measure a simple visual baseline on CPU before considering acceleration. |
| Folder export | Paths overlap, file names collide, free space runs out or a desktop sync client publishes a copy. | Create a separate folder outside all inputs. Default to a local destination outside sync roots, warn before a potentially synced export and require explicit confirmation. Verify all bytes and counts. |
| Guest mode and Google sign-in | Account access becomes a prerequisite for local work, or saved decisions leak across users. | Run a complete guest flow offline and test two separate local account histories. Google sign-in grants neither folder access nor Drive permissions. |
| Local recovery | A detached disk returns under a different name, stale state is applied or a changed source is trusted. | Test restart, permission loss, changed content, corrupted state and reconnection. Require a rescan or explicit recovery on mismatch. |

### External boundary

A user authorizes a folder for the app. A desktop sync client may separately control which files are available or where exported copies travel. Do not equate visibility in a picker with local availability. Test the app and provider processes separately and disclose uncertainty. If a safe preflight is unavailable for a provider and OS combination, mark it unsupported and escalate D-03. Do not trigger a download to check availability. Keep session records, derived data and caches outside sync folders.

Only minimum identity information may leave the app through an explicitly initiated Google sign-in. MVP processing uses neither cloud storage APIs nor remote inference. D-10 reserves direct provider integrations for later review. External file access, a remote service or a hidden account requirement cannot substitute for a failed local test.

## Compare desktop implementation options (D-04)

| Candidate | Reason to test | Main cost to measure |
| --- | --- | --- |
| Desktop UI with a bounded background thread | Few components and little data copying | UI latency under CPU-heavy work, cancellation and decoder failures |
| Desktop UI with a local worker process | Isolate expensive operations and failures | Process startup, packaging, memory duplication and stale results |
| Embedded UI with a private local bridge to Python | Reuse UI components if justified | Distribution size, bridge permissions, startup and integration complexity |

Use the same fixtures, hardware and locked analysis dependencies for each candidate. Keep file access behind explicit source and destination adapters. Exchange bounded progress and review records. Do not require a listening service. Select the simplest candidate that meets agreed safety and responsiveness criteria after recording evidence.

## M0 experiments and exit criteria

Start with synthetic data and separate source and output fixtures. Test normal paths first, then failures. A command-line experiment provides evidence only for the operations it exercises. It cannot certify the desktop UI, a provider integration or a complete scenario in [the acceptance plan](10_Validation_and_Acceptance_Plan.md).

| Spike | Procedure and evidence | Gate |
| --- | --- | --- |
| S0 Environment | Record OS build, CPU architecture, RAM, free disk space, runtime, lockfile revision and packaging method. Launch in a fresh test profile. Record first and subsequent starts. | Reproducible launch and evidence per target. Agree the validation matrix under D-07. |
| S1 Source | Select and drop equivalent A/B folders. Include local, removable and available-offline sources, denied access, links, nested folders, placeholders, malformed files and EXIF edge cases. Verify inventory and skips against the fixture. | Zero out-of-scope reads, writes or automatic downloads. Resolve format, permission and recursion behavior under D-02, D-03 and D-08. |
| S2 Runtime | Run native Python and Polars on the same typed fixture from a development environment and a packaged build. Compare dates, nulls, joins and counts. Exercise progress, cancellation and restart during work. | Expected outputs, bounded resources and an interactive UI. Record feasibility by runtime option under D-04. |
| S3 Analysis | Stream global exact checks across A/B. Compare temporal candidates and a cheap visual baseline on labeled examples with unknown, edited and boundary times. Include unrelated lookalikes. | Correct exact groups. Record candidate counts, coverage and misses separately. Keep D-05 open until [model evaluation](04_Data_and_Model_Evaluation_Plan.md). |
| S4 Export | Copy retained originals to a new folder. Test equal names, hidden path aliases, synced destination warnings, cancellation, disk shortage and unexpected source changes. Check pre/post source digests and each output. | Every successful output reconciles with the selection. No overwrites or source changes. Report incomplete attempts and safe retry paths under D-03. |
| S5 Session | Run offline as a guest. Test sign-in success, refusal, outage and account switching with simulated identities first. Close and reopen an account session, reconnect sources, alter a fixture and discard saved state. | No migration of temporary guest work without consent. Isolated local recovery per account. D-06 covers retention, durable guest sessions and authentication details. |
| S6 Scale | Increase the proposed fixture size from 100 to 500, 1,000 and 5,000 total files. Vary bytes, resolution, source types and the A/B split. Measure time to first review, stage times, peak memory, disk use, responsiveness and cancellation latency. | Record failures and repeatability before agreeing on D-01 and D-07 limits. A 5,000-total run cannot establish capacity for 5,000 per source. |

### Evidence record

For each spike record the date, operator, build or commit, platform, fixture ID and size, procedure, expected and observed behavior, units, result (pass, fail or not run), limitations and decision implications. Separate cold and warm runs. Mark unavailable measurements explicitly. Test real provider clients or sign-in only with approved test accounts and synthetic data. Limit shared evidence to reviewed aggregate results. Keep credentials, paths, file hashes, user choices and network captures private.

Block a release on any source mutation, unapproved transfer, cross-account exposure or false success. If a platform or provider fails, record the gap in the [decision register](09_Decision_and_Risk_Register.md) before revising scope. Personal preference research (D-11) is separate from this gate.

## References for test preparation

- [Google Drive offline files](https://support.google.com/drive/answer/2375012?hl=en), [OneDrive Files On-Demand](https://support.microsoft.com/en-us/onedrive/save-disk-space-with-onedrive-files-on-demand-for-windows) and [Dropbox offline access](https://help.dropbox.com/sync/access-files-offline) inform the fixture matrix. Test actual clients before claiming support.
- [Polars temporal grouping](https://docs.pola.rs/user-guide/transformations/time-series/rolling/) and [lazy execution](https://docs.pola.rs/user-guide/lazy/using/) inform S2 and S3.
- [Apple HEIF media](https://support.apple.com/es-es/116944) informs D-02. Preserve bytes as received and record any limitations of the supplied source.
