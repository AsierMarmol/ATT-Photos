<!-- Adapted from ATT_Project_Handoff_Context.pdf, pp. 20-22 (handoff v0.3). -->

# Proposed Technical Design

**v0.4 · 2026-12-17** · The owner approved [local desktop delivery](../adr/0001-local-desktop.md) under D-09. The following component and data contracts are candidates for M0/M1 review. Toolkit, packaging, concurrency model and CV dependencies await evidence.

## System architecture

One desktop application runs the photo workflow locally. Guests can complete both modes offline. The UI coordinates file access, analysis, review and export. Each component below is a responsibility within the application. No listening service or remote compute is required.

```text
Folder picker or drop → authorized roots A/B → read-only local input
                                                  ↓
                                      Python/Polars inventory
                                                  ↓
                                 global exact + visual candidates
                                                  ↓
                              CV comparisons → groups and screenshots
                                                  ↓
Guest or optional Google identity → account scope → review decisions
                                                  ↓
                                     confirmed export manifest
                                                  ↓
                               separate folder of verified originals
```

**Network boundary.** Only optional Google sign-in may exchange minimal identity data. This grants no Drive permissions or local file access. Open locally available files through the OS, including external disks and available-offline content managed by Google Drive for desktop, OneDrive or Dropbox. There is no direct provider API or sync operation in the MVP. Under D-10, phase 2 may investigate direct Google Drive integration and phase 3 may investigate OneDrive and Dropbox. Require separate authorization and privacy review before introducing either.

**Execution.** Keep decoding, hashing and analysis off the UI thread. Compare local worker options during M0. Bound queues, buffers and preview caches and support cancellation. Keep references to originals for export. Never load the entire collection into memory or require a duplicate input directory.

## Proposed components and responsibility boundaries

| Component | Responsibility and outputs |
| --- | --- |
| **UI / session controller** | Offer guest mode, optional sign-in, folder picker and drop, mode selection, start, cancel, progress, group and screenshot review, corrections, summary and export. Keep CV logic separate. |
| **Source adapter** | Bind IDs A/B to authorized roots, check containment and offline availability before content access, open local originals read-only on demand and report skipped or deferred items. Never fetch placeholders. |
| **Inventory/metadata** | Stable local file IDs, content digest, nullable capture timestamp, offset/confidence, dimensions, orientation, source. Decode using specialist library; Polars typed table. Preserve originals. |
| **Candidate generator** | Global exact digest groups; sorted temporal windows with overlap, missing/changed date fallback; unique ordered pairs with reason/provenance. Polars expression-based operations when feasible; avoid dense matrix. |
| **CV adapter** | Working-image orientation normalization; feature extraction and pair scoring; cached bounded derived data; model/version config; separate screenshot classification. No aesthetics/ranking. |
| **Group builder** | Distinguish E/M/N/uncertain label, avoid unsafe transitive merging for visual groups, deterministic IDs and correction reconciliation; per-source overlap states. |
| **Review state** | Canonical keep/exclude/unreviewed per file; unreviewed retained by default; review status per group, corrections independent, summary and filtered views. |
| **Session persistence** | Keep guest work temporary by default. Save signed-in review state privately by account and device. Version the data, require reconnection and digest validation, support discard and keep originals out of session storage. |
| **Export adapter** | Freeze the confirmed selection, validate a separate target, warn about possible external sync, generate collision-safe names, copy original bytes and report verified success or explicit failure. |
| **Metrics/evaluation** | Count eligible/skipped, group categories, unique/excluded/retained bytes, pair counts, local timing; aggregate safe metrics only. |
| **Auth adapter** | Offer optional Google identity and sign-out. Expose account scope to session management. Keep tokens out of the photo pipeline. Never request storage permissions. |

## Logical data contracts (proposal)

Define types before parallel implementation. Store only locally except account ID in auth systems. ID values must be opaque to UI, independent of file name and stable for a local session; duplicates may share digest but must remain distinct file records. Full digests are private local data. External export names are mapped deterministically; do not use a raw untrusted path.

| Entity | Minimal fields |
| --- | --- |
| `Collection` | collection_id, label A/B, local root reference, permission status, scan scope, inventory count, coverage (complete/incomplete), status. |
| `Photo` | photo_id, collection_id, local_ref, original_name, relative_path if authorized, availability (local/deferred/unknown), size_bytes, declared/detected_media_type, width/height, orientation, capture_raw, capture_normalized nullable, offset/confidence/provenance, content_digest nullable, inventory_status, error_code. Fields requiring unavailable bytes remain unknown. |
| `CandidatePair` | pair_id / ordered (photo_id_low, photo_id_high), candidate_reason (exact/time/fallback), source relation, optional time_delta; unique unordered pair. |
| `Match` | pair_id, relationship (EXACT/MODIFIED/NEAR/UNCERTAIN/NONE), similarity_score nullable, score semantics and detector_version, explanation category; no automatic deletion. |
| `Group` | group_id, photo_ids, relationship category, uncertainty/review_state, group_version. Exact groups are equivalence classes; visual grouping constraints validated. A photo may be in multiple review views; decision remains singular. |
| `PhotoDecision` | photo_id, state UNREVIEWED/KEEP/EXCLUDE, updated_at, local session ID, actor user; no automatic EXCLUDE. Corrections can detach a photo without changing decision. |
| `LocalSession` | session_id, guest or opaque account scope, device-local identifier, schema/config version, sources, inventory/match summaries, decisions, corrections, status, last_saved. Guest state lives in memory by default. |
| `ExportManifest` | export_id, mode CONSOLIDATED/A_ONLY/B_ONLY/CLEAN, retained IDs, intended output names, expected bytes/digests, write/verify status, error and final counts. Local record; folder contains retained photos only, manifest separate if exposed. |

Keep temporary previews and embeddings bounded and private. Persist signed-in session state in a local, non-synced location scoped to the OS user and the app account. Save the schema, detector configuration and group membership alongside decisions. Hide prior work on sign-out. Never migrate guest decisions into another session silently. Require reconnection and source verification before reusing decisions. If identity cannot be verified or the input or model changed, stop reuse and ask for rescan or explicit reconciliation.

### Research boundary (D-11, T19)

Use synthetic responses only until a human study is separately approved. Any future experiment requires explicit opt-in for on-device preferences and optional reasons. Keep these records separate from `PhotoDecision`, account data and exports. A keep/exclude action or correction supplies no preference label. Never retrain automatically, rank production results or change a user's selection.

## Core processing flow

1. The user selects or drops one folder or A/B. Apply the same root checks in either case. Refuse traversal and unsafe symlinks, junctions or aliases. Before opening content, inspect local availability without forcing a sync client to retrieve bytes. Warn and defer cloud-only files and ambiguous managed entries. Show unsupported and unreadable files separately. Allow retry after the user makes the originals available offline.
2. Read metadata and compute exact digests in bounded batches. Retain global exact detection across authorized available inputs independent of name or time. Confirm byte equality for exact matches. Validate type and date quality in Polars and sort known dates. Show unknown dates explicitly when using a date filter.
3. Generate unique candidate pairs from overlapping time ranges; evaluate fallback candidate strategy on undated/modified metadata. Build expensive features once per image when feasible; cache in bounded local workspace. Use orientation-corrected, downsampled analytical copies only.
4. Score visual candidates with a versioned method, group conservatively and surface uncertain pairs. Derive overlap, A-only, B-only and unresolved categories from evidence and provenance. If part of the opposing collection is unavailable, flag incomplete coverage and keep unconfirmed absence unresolved.
5. Render thumbnails and file details on demand; review and correct groups, screenshots and overlaps. Store a single user decision per photo. Compute summary from unique IDs, not number of group memberships.
6. Freeze selected export manifest. Defaults: all eligible unreviewed files retained in Clean/Consolidated; A/B-only output includes only explicitly confirmed missing selection. If uncertainty unresolved, show it separately and do not claim confirmed uniqueness.
7. Default to a new local folder outside synced areas and both sources. Reject paths resolving into either source. If a separate sync client might upload the output or status is uncertain, warn and obtain explicit confirmation before writing anything. Declining leaves the destination untouched.
8. Recheck availability, authorization and file identity at copy time. Choose safe flat names and create each file without overwriting existing data. Stream original bytes, verify individual digests, counts and totals against the manifest and display complete or incomplete status. Offer safe retry for interruptions. Never use previews as substitutes.

## State and recovery

The proposed normal sequence is IDLE → SELECTED → INVENTORY → ANALYZING → REVIEW → EXPORTING → COMPLETE. Handle CANCELLED, PERMISSION_REQUIRED, SOURCE_CHANGED, RESOURCE_LIMIT, SCAN_FAILED and EXPORT_INCOMPLETE explicitly. Only mark an export COMPLETE after every selected original verifies. Keep deferred and skipped input counts visible even after an export.

Cancellation stops scheduling work and releases transient buffers without modifying originals. After sleep, restart or drive disconnection, recheck permissions and source identity. A path or drive letter alone is insufficient proof. On a changed fingerprint, invalidate affected matches and decisions until the user can reconcile them. Sign-out closes access to private state and invalidates pending account-specific events.

**Proposed worker messages:** START(session/config), CANCEL(job), PROGRESS(stage, processed, total, status), RESULT(job, inventory/groups/metrics), ERROR(job, code, recoverable). Pass bounded transfer objects or references rather than full image arrays; handle stale job IDs and out-of-order results. Only applicable if chosen worker/runtime supports them.

## Architecture gate

Run [M0 S1–S6](03_Feasibility_Assessment.md) on Windows and macOS with synthetic fixtures before committing to a production stack. Check startup, packaging, Polars parity, local image processing, cancellation, private session recovery, byte-preserving export, offline operation and resource use. Compare feasible options using the same inputs. Record evidence, limitations, approved versions, licenses and consequences in follow-up ADRs. D-04 and D-05 remain open.
