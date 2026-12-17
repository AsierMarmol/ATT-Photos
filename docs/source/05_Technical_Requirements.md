<!-- Adapted from ATT_Project_Handoff_Context.pdf, pp. 17-19 (handoff v0.3). -->

# Technical Requirements

**v0.4 · 2026-12-17** · The owner approved [local desktop delivery](../adr/0001-local-desktop.md) under D-09. These technical constraints map to the [functional baseline](02_Functional_Requirements_and_Acceptance_Criteria.md). Implementation choices and measured targets remain open.

## System boundary

The desktop application runs the entire photo workflow offline on the user's computer. It requires no application server, listening service or remote model. Optional Google sign-in is isolated from photo processing and file authorization. The MVP reads files available locally through the operating system. D-10 defers direct integration with Google Drive to a possible phase 2 and OneDrive and Dropbox to a possible phase 3, subject to separate approvals.

| ID | Requirement | Traceability / verification |
| --- | --- | --- |
| TR-01 | Apply one read-only access policy to folder selection and drag and drop. Support local disks, external drives and available-offline content in Google Drive for desktop, OneDrive and Dropbox. Defer cloud-only items and unknown availability in managed folders with a warning. Never download silently. | FR-01/02/25, D-03/10. T01/T02/T16 cover out-of-scope paths, offline placeholders, denied or revoked access, cancellation and drive disconnection. |
| TR-02 | Input validation: typed inventory, format/decoder checks, corrupt-file and unsupported-file status, filename safety, bounded resource handling. Camera JPEG/PNG baseline; HEIC decision pending. | FR-02/03/04; media and malicious/malformed fixture tests. |
| TR-03 | Run native Python and Polars locally. Track typed nullable capture dates, provenance and quality flags with reproducible filtering, batching, joins and summaries. | FR-04/05/06, NFR-04. Compare identical fixtures and expected results across development and packaged environments under T17. |
| TR-04 | Global exact identity before visual grouping; conservative versioned detection rules and explicit ambiguity; deterministic candidate pair keys/groups. | FR-08-12,16-17; labeled fixtures and evaluation. |
| TR-05 | Keep expensive processing off the desktop UI thread. Bound batches and buffers, open files on demand, report progress and limits, allow cancellation and account for every input. | FR-03/07/25, NFR-02. Profile responsiveness, resource use and cancellation in T03/T15/T18. |
| TR-06 | Single local canonical decision per photo; review groups/categories independently of decision state; handle corrections, undo prior choices and A/B provenance. | FR-13-18; state and integration tests. |
| TR-07 | Copy original bytes into a new flat folder outside the sources. Default to a local non-synced destination. Warn and require confirmation for potentially synced destinations. Prevent overwrites and verify all outputs before reporting success. | FR-19–22, NFR-03. T11–T13 verify source immutability, content digests, counts, metadata, cancellation, collisions and partial failure. |
| TR-08 | Save decisions, corrections and pending work per signed-in account on this device. Version the schema and allow discard. Reconnect and revalidate original contents before reuse. Guest state is temporary by default. | FR-23/24, D-06. T14/T15 test restart, changed sources, interrupted writes, guest isolation and two accounts. |
| TR-09 | Allow offline guest use. Optional Google sign-in requests minimum identity permissions only. Keep credentials separate from the photo workflow. Sign-in confers no local file permissions or Drive access. | FR-23, NFR-01. Test refusal, failure and sign-out, inspect identity requests and ensure account changes hide prior work under T14/T16. |
| TR-10 | Keep photos, paths, metadata, digests, representations, selections and research feedback local. Allow only the minimum identity exchange for optional sign-in. No photo telemetry, remote inference, sync service or direct storage API. | NFR-01, D-10/11. T16 inspects network behavior and logs on development and packaged builds. T19 covers separately consented research. |
| TR-11 | Use accessible keyboard and pointer controls, readable layouts at different window sizes and display scales, clear progress, confirmations, errors and safe defaults. | FR-07/13/15/25. T18 tests task completion across the approved desktop matrix. |
| TR-12 | Reproducible development/experiment environment, pinned compatible dependencies after gate, license and model manifest, automated unit/contract/integration tests. | NFR-04, evaluation plan; dependency audit and reproducibility. |

## Nonfunctional targets (decision D-07)

| Dimension | Required outcome | Quantitative target |
| --- | --- | --- |
| **Capacity** | Representative 5,000-photo workload; above-limit handled transparently | 5,000 initial benchmark total; final A/B total/per-source and byte cap TBD |
| **Responsiveness** | No long blocking UI, real progress and cancellation, bounded memory/storage; scale and interruption handling | Time to first useful result, scan/export time, peak resources TBD by device |
| **Similarity** | Conservative classification, exact global and measured coverage | Precision/recall and grouping targets TBD |
| **Export integrity** | Every explicitly retained eligible file exported exactly once under safe name; excluded none, no changes to source | 100% in supported successful test fixture; zero unauthorized changes |
| **Privacy** | No unauthorized photo-derived network traffic | Zero |
| **Compatibility** | Windows and macOS are the first M0 candidates | OS versions, CPU architectures and packaging support await evidence |
| **Persistence** | Same-device recovery for the correct signed-in account only | Restore valid decisions or prompt for recovery on changed, unavailable or corrupt state |

Measure accuracy and responsiveness alongside processing time. Report changes in exported size separately from available source storage. Record bytes, resolution, OS, CPU, memory, disk type and runtime for each workload.

## Safety and security requirements

### Source and destination boundaries

Treat every selected file, path, extension and metadata field as untrusted. Resolve the authorized roots and reject traversal, symbolic links, junctions or other aliases that could escape them. Recheck access and identity when opening a file or creating a destination, including after a drive reconnects. If the boundary cannot be established, stop and explain the issue. Validate content type and resource limits before decoding. Display metadata as plain text.

Check availability without opening file contents or requesting previews. Defer placeholders and unknown states in potentially synced folders before probing headers, extracting metadata or hashing content. Give the user a local explanation and let them retry when the original is available offline. Recheck before export. A sync client may independently upload newly written files. Warn before any write to a potentially synced destination, including when its sync status cannot be established. Declining must create nothing.

Generate deterministic collision-safe filenames, handling reserved names, case and normalization differences. Never write into a source or overwrite existing data. Verify each retained copy against the original and the selected manifest. Keep incomplete results visibly separate from success and retry safely. Store the manifest and session data privately outside source, export and synced folders.

### Identity and offline operation

Use a maintained desktop identity flow for optional Google sign-in. Keep tokens out of code, logs, manifests and photo artifacts. Protect necessary credentials through OS facilities. On sign-out hide prior account state and prevent late results from crossing into another session. Declining or losing sign-in must preserve guest access to local workflows. D-06 covers authentication mechanics, retention, recovery and any opt-in guest persistence.

Make required runtime resources available locally before scanning. Check package integrity, licensing, model provenance and dependency behavior. Test offline without connecting real private accounts or photographs. Use synthetic fixtures for sync and identity tests. A privacy leak or original mutation blocks release.

Under D-11, use synthetic responses only. A human study requires separate approval and explicit participant opt-in. Never infer preferences or reasons from keep/exclude records or use them for automatic retraining, ranking or retention decisions.

## Constraints not selected yet

Desktop toolkit, packaging and distribution, production runtime versions, local concurrency model, metadata and image libraries, detector, acceleration, state store and sign-in implementation remain undecided. Use D-01 through D-08 and the M0 evidence to select and record them in ADRs and lockfiles. The development environment alone establishes no desktop release or performance guarantee.
