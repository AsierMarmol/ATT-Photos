<!-- Revised from the v0.3 handoff, pp. 30–32. The original PDF remains a historical snapshot. -->

# Validation and acceptance plan

Version 0.4 · 17 December 2026

[ADR 0001](../adr/0001-local-desktop.md) sets the platform direction. This matrix connects the [functional baseline](02_Functional_Requirements_and_Acceptance_Criteria.md) to repeatable tests. T01–T18 cover the desktop workflow. T19 is a separate research protocol. Thresholds, OS versions and workload limits remain open under D-01 and D-07.

## Traceability matrix

| Test ID and scope | Scenario and expected result | Requirement |
| --- | --- | --- |
| T01 Input permissions | Select and drop equivalent local, external and available-offline folders. Deny, cancel and revoke permission. Include links or junctions that leave the authorized root. Only eligible, authorized files are read. Cloud-only and uncertain items are deferred with an explanation. No silent download. | FR-01, FR-25, NFR-01/03, D-03/10 |
| T02 Inventory and formats | Mix JPEG/PNG, extension mismatches, unsupported and corrupt files, EXIF orientation, unusual paths, unknown dates and a date filter. Reconcile inventory, skipped and deferred counts. Test HEIC separately pending D-02. | FR-02/04, TR-02 |
| T03 Capacity | Run the proposed 100/500/1,000/5,000 total workload with varied bytes and resolution. Include an over-limit case. Show responsive progress and all outcomes without silent truncation. | FR-03/07, NFR-02 |
| T04 Temporal candidates | Compare sorted and unsorted inputs, window boundaries, bursts, missing and edited times and timezone offsets against an unrestricted baseline. Measure missed pairs. | FR-05/06, NFR-04 |
| T05 Global exact matches | Match byte-identical files across and within A/B despite different names or timestamps. Reject the same filename with different bytes. | FR-08/16, FR-21 |
| T06 Modified and near matches | Evaluate resize, compression, crop, edit, bursts, repeated shots and hard negatives from different events. Report precision, recall and grouping errors by relationship, retaining uncertainty. | FR-09/10/11, FR-16 |
| T07 Group chaining | Test A–B and B–C similarity with unrelated A–C, plus overlapping exact and visual groups. No blind transitive merge or double counting. Corrections leave retention unchanged. | FR-11/13/14/15/22 |
| T08 Screenshot review | Use mixed photos, screenshots and hard negatives. Exercise both keep and exclude in a dedicated view and a duplicate group. Enforce one decision per file and no automatic exclusion. | FR-12/13/22 |
| T09 Manual review | Keep one, several or all, undo an exclusion, detach a group member and revisit a decision. Unreviewed items remain retained, selection counts reconcile and the app never chooses a favorite. | FR-13/14/15, FR-19 |
| T10 A/B comparison | Compare local against removable and synced folders. Include internal and cross matches, unique photos, uncertain matches and inaccessible counterparts. Keep unresolved cases separate. Verify consolidated and explicitly selected A-only/B-only outputs. | FR-16/17/18 |
| T11 Safe export | Reject source overlap, including aliases. Default to a new local folder outside sync roots. Warn and require explicit confirmation before any potentially synced write. Test name collisions, traversal and reserved names. Verify each retained ID exactly once, no excluded files, byte and metadata equality, and unchanged sources. | FR-19/20/21, NFR-01/03 |
| T12 Export failure | Simulate insufficient space, revoked permission, a removed disk, a destination conflict, refused sync confirmation, cancellation and source replacement. No writes on refusal. Report partial failures accurately and allow safe retry without overwriting files. | FR-19/20/21, NFR-03 |
| T13 Statistics | Reconcile eligible, skipped, deferred, retained and excluded files by unique ID across all views. Verify byte totals. Explain reduction in exported size without claiming freed source storage. | FR-15/22 |
| T14 Account and session | Complete offline guest analysis, comparison and export. Cancel or fail optional Google sign-in. Test two identities, sign-out and restart. Restore only the correct account’s local decisions and corrections. Revalidate changed, missing and reconnected sources. Test discard, damaged state and storage failure. Guest state is temporary by default. | FR-23/24, NFR-01/03, D-06 |
| T15 Cancel and interrupt | Cancel each active stage. Exercise worker failure, app restart, sleep/wake, disconnection and stale results. Stop new work, report the outcome and recover safely without changing originals. | FR-07/24, NFR-02/03 |
| T16 Privacy | Observe app traffic, file access and logs throughout both modes. Guest work requires no network. Only explicitly requested identity operations may transmit minimal account data. No Drive scopes, app-managed transfers, remote inference, sensitive logs or private repository artifacts. Distinguish sync-client traffic from app traffic. | NFR-01, FR-01/23, D-10 |
| T17 Polars and reproducibility | Compare the development environment and packaged desktop build against known typed date, null, join, pair and summary results. Record runtime, dependencies and configuration. Use Polars for suitable structured operations. | NFR-04, FR-04/05/06/22 |
| T18 Usability and accessibility | Complete both desktop workflows with keyboard and pointer, including a picker alternative to dropping folders. Check focus, readability, progress, cancellation and error feedback. Measure completion and effort against a matched manual task. | FR-25, NFR-02, 02 success measures |
| T19 Preference research only | Test opt-out, explicit preference, ties, skipped response, optional reasons, withdrawal, reset and account separation. No collection by default. A choice, reason or refusal must leave similarity scores, groups, display order, keep decisions and export unchanged. No uploads, implicit labels or automatic learning. | D-11, FR-13/14/19, NFR-01 |

## Test layers and fixtures

- **Unit and contract tests** cover typed inventory, date/null normalization, stable IDs, pair uniqueness, digest equality, grouping edges, decision state, provenance, safe naming, byte reconciliation, persistence schemas and worker messages.
- **Integration tests** carry independently verified fixture data through analysis, review, export and resume. Simulate identity changes, permission errors, storage failures and placeholder states before testing actual clients.
- **Desktop acceptance tests** exercise a packaged build on each proposed OS. Use authorized test identities and synthetic data for provider checks. Never test on personal folders or intentionally fill a real disk. Use synthetic destinations outside shared storage for failure tests.
- **Model evaluation** follows the [held-out protocol](04_Data_and_Model_Evaluation_Plan.md). Keep [preference research](../research/photo-preferences.md) separate. Synthetic study data tests the method only.

## Desktop and workload matrix

| Environment | Coverage required before claiming support |
| --- | --- |
| Windows desktop | T01–T18 as applicable on the agreed OS build, including drive letters, case collisions, junctions and removable volume changes. |
| macOS desktop | T01–T18 as applicable on the agreed OS build and processor architecture, including folder permissions, aliases, file name normalization and removable volumes. |
| Google Drive for desktop, OneDrive and Dropbox | Repeat T01, T02, T10–T12, T14–T16 on each claimed OS/client combination. Include locally available, cloud-only, unknown, changed and disconnected files. Use provider-approved test setups. |
| Optional research environment | T19 with synthetic responses first. Human data requires a separately approved consent and retention protocol. |

For every run record date, OS build, hardware, runtime and package versions, commit, configuration, client version if relevant, account mode, synthetic fixture ID, input count and bytes, resolution/format/date mix, expected and actual output, pass/fail/not run, and limitations. Separate cold and warm starts, analysis and export. Record peak resources, time to first useful result and cancellation latency. Share only reviewed aggregate evidence. No private paths, identifiers, per-photo records, tokens or raw network captures in shared reports.

## Release gate

- Map FR-01 through FR-25 and NFR-01 through NFR-04 to evidence. Resolve unsupported cases explicitly with the team before claiming coverage.
- Evaluate the frozen detector on held-out data against agreed targets. Preserve user review of uncertain matches and retain unreviewed files.
- Test the approved 5,000-photo workload and resource limits on each supported desktop configuration under D-01 and D-07. Never extrapolate between devices or from small workloads.
- Block release on unauthorized access or transfer, any mutation of an original, cross-account exposure or a false report of successful export. Reconcile each verified output against the confirmed selection.
- Demonstrate offline guest use, optional account access, same-device recovery and accessible workflows. Include reproducible instructions, measured results, limitations, approved demo data and team sign-off in the academic submission.
- Keep T19 outside MVP acceptance. Any user-facing preference model requires a separate decision and evidence.

**Evidence status** — The development smoke tests exercise tooling and synthetic rows. End-to-end desktop scenarios and human preference studies remain **not run**. A partial experiment cannot close an entire scenario.
