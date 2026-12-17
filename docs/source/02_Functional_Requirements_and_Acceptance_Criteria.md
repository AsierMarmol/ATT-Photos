<!-- Adapted from ATT_Project_Handoff_Context.pdf, pp. 3-10 (handoff v0.3). -->

# Functional Requirements and Acceptance Criteria

**Project:** Intelligent Photo Cleaning & Management

**Course:** Advanced Tech Track (ATT) — Master in Business Analytics & Data Science

**Team** · IE University ATT Photo Cleaner project group

**v0.4 · 2026-12-17** · Active requirements reflect the owner's [desktop decision](../adr/0001-local-desktop.md) and D-09 through D-11 in the [decision register](09_Decision_and_Risk_Register.md). Feasibility and release acceptance remain pending.

## 1 Product definition and scope

The project will deliver a privacy-first desktop application. Users authorize read-only access to local photo collections, identify duplicate or visually similar photographs, review the results and export a cleaned folder for independent storage. The core workflow must run offline without an account. Original files remain unchanged.

The primary academic contribution is the design and evaluation of an image similarity pipeline that uses capture-time metadata to narrow candidate comparisons and computer vision to determine visual similarity. A dedicated machine learning model or other computer vision methods may be used, depending on their measured suitability. Generative AI is not required.

| Priority | Workstream |
| --- | --- |
| **Primary** | Computer vision and image similarity detection; classification and grouping accuracy; evaluation on representative photo datasets. |
| **Secondary** | User experience and manual review; comparison of two local collections; creation and export of cleaned folders. |
| **Supporting** | Guest access, optional Google sign-in, same-device recovery, screenshot categorization and storage statistics. |

### Delivery boundaries

- **D-09** replaces browser and mobile delivery with one local desktop application. Windows and macOS are the first M0 test targets. Users can clean one folder or compare two. Exclusion affects only the export. No deletion, quarantine, automatic selection, ranking, editing, compression, direct sharing, remote analysis or hosting. JPEG/JPG and PNG form the baseline. HEIC/HEIF remains open. Videos, Live Photos and professional RAW workflows are excluded.
- **D-10** permits local folders managed by Google Drive for desktop, OneDrive or Dropbox when files are already available offline. The MVP has no direct cloud storage API, automatic download, upload or synchronization. Direct Google Drive access is a phase 2 candidate, followed by OneDrive and Dropbox in phase 3. Each depends on separate approval, file authorization and privacy review.
- **D-11** limits T19 to synthetic responses until a human study receives separate approval. Any future study requires explicit opt-in for local preference choices and reasons. Keep/exclude decisions and group corrections never supply implicit labels. No automatic retraining, production ranking or change to retention defaults is permitted.

## 2 Core workflows and data stages

**Clean collection:** Authorize a local source → inventory the photographs → extract capture metadata → form temporal candidate batches → compare image content → group and review matches/screenshots → export retained originals.

**Compare two collections:** Authorize collections A and B → analyze within and between them → identify overlapping and unique photographs → review alternatives → export either the consolidated selection or selected missing photographs (A-only or B-only).

Both modes use the same detection rules and preserve source files. A user can restrict the scan by capture date or analyze the entire authorized collection.

| Stage | Expected purpose and output |
| --- | --- |
| **1. Original source** | The existing folder explicitly selected or dropped by the user. Read available originals in place without rewriting them or requiring a staging copy. |
| **2. Analysis workspace** | Photo inventory, capture times, candidate batch assignments, derived comparison data and group results. Temporary previews or working representations may be used; they are not the exported photos. A physical processed folder is not required unless feasibility demonstrates a benefit. |
| **3. Cleaned export** | A new folder outside all sources containing only the retained original files. The user chooses its location. The default destination is local and outside synced folders. |

**Metadata preservation.** Copy original bytes without re-encoding. This preserves embedded capture dates, location and other metadata present in the authorized source. Filesystem creation or modification times may differ on the destination. Never invent absent metadata or substitute a thumbnail for an unavailable original.

## 3 Functional requirements for access and batching

Each requirement has an observable acceptance criterion. “Must” denotes a proposed MVP requirement. Dependencies requiring agreement or feasibility evidence are listed in Section 8.

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| FR-01 | **Must — local access.** Accept one folder per collection through a folder picker or drag and drop. Support local and external disks and available-offline content in the three D-10 sync clients. Read only authorized sources without requiring a copied input or account. | Both selection methods inventory the same local fixture. Denial, cancellation and drive disconnection are explicit. Warn and defer cloud-only files or uncertain availability before opening their contents. No automatic downloads or uploads occur. The user can make files available offline independently and retry. |
| FR-02 | **Must — input scope.** Scan only the selected source. Allow a full-collection or capture-date-range scan. Report unsupported, unavailable and unreadable files. | A fixture with valid photos, non-image files, symbolic links, junctions and a date filter yields the expected inventory. No path escapes the selected roots. Skipped files and unknown capture dates remain visible. No file is silently lost or modified. |
| FR-03 | **Must — collection capacity.** Target a 5,000-photo analysis workload; limit behavior is explicit. | A representative 5,000-photo workload completes without an unresponsive interface or silent truncation. Above-limit handling explains how to reduce the selection. The two-collection combined limit remains a decision in Section 8. |
| FR-04 | **Must — metadata inventory.** Read available capture date/time and useful file attributes (name, dimensions, size, source and orientation where available). | Known metadata is extracted correctly; absent, invalid or ambiguous fields are marked rather than invented. Photos with missing capture dates remain eligible for detection. |
| FR-05 | **Must — temporal batching.** Use capture time to group photographs into candidate sets before visual comparison. | A fixture with bursts, separate events and photos near batch boundaries demonstrates that likely related photos reach the same or adjacent candidate sets, while widely separated unrelated photos need not be compared exhaustively. |
| FR-06 | **Must — exceptions to batching.** Avoid losing matches due solely to edited, absent or inconsistent capture dates. | Byte-identical copies with different filenames or filesystem dates are checked across the authorized collection; representative modified copies and undated images are evaluated through a fallback candidate process. Missed cases are recorded during evaluation. |
| FR-07 | **Must — scan control.** Analysis starts on request, displays progress and supports cancellation. | Users see the current stage and progress; cancellation stops further analysis and preserves original files. Errors are explained and a new scan can be started. |

The temporal grouping window, overlap strategy, timestamp normalization and fallback strategy are not fixed. They will be selected through experiments, rather than assuming that photos taken close together are automatically visually similar. A 5,000-photo collection has 12,497,500 possible unordered photo pairs; the experiment should measure how many expensive visual comparisons batching avoids without sacrificing detection coverage.

## 4 Functional requirements for detection and review

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| FR-08 | **Must — exact duplicates.** Identify identical file contents across the authorized input, regardless of filename or timestamp. | A labeled fixture containing identical files with different names and dates returns the expected duplicate group. Unrelated files with identical names are not classified as exact duplicates. |
| FR-09 | **Must — modified duplicates.** Identify potential resized, compressed, cropped or edited copies of the same photograph. | A labeled fixture containing supported transformations returns candidate matches for review; results and misses are measured by transformation type. |
| FR-10 | **Must — near-identical photos.** Detect distinct shots of the same moment with small visual changes. | Burst and repeated-shot examples are compared visually and grouped when sufficiently similar. Similar subjects from unrelated moments are included as negative test cases. |
| FR-11 | **Must — conservative grouping.** Use a fixed, validated similarity rule; distinguish exact, modified, near-identical and uncertain matches. | Groups carry a match category; uncertain cases are flagged for manual review. Unrelated images are not grouped solely on shared capture time, person, object or location. Model and threshold remain TBD. |
| FR-12 | **Must — screenshot review.** Detect screenshots and place them in a dedicated review category. | A mixed camera-photo and screenshot fixture is classified and displayed for review. Users can keep or exclude individual screenshots; none is automatically excluded. |
| FR-13 | **Must — manual decisions.** Display related photos together, allow enlargement and relevant file details, and allow keep/exclude decisions for any number of photos. | A tester keeps one, multiple or all photos, changes a pending decision and confirms the selection. The model never chooses the best photograph or deletes an original. Unreviewed photographs remain retained by default. |
| FR-14 | **Must — correct groups.** Allow a user to remove an incorrectly grouped photograph from the group without losing the image. | After correction the photograph stays in the inventory and remains eligible for export unless independently excluded. Group counts update. |
| FR-15 | **Must — review status.** Mark reviewed and unreviewed groups and provide a final selection summary. | The user can distinguish completed reviews from pending ones and sees the number of retained and excluded files before exporting. |

Detection labels must describe relationships, not aesthetic quality. Screenshots may also be duplicate candidates; decisions must remain consistent across categories and must not count the same file twice in the export or statistics.

## 5 Functional requirements for comparison and export

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| FR-16 | **Must — compare collections.** Authorize two logical sources and identify exact, modified and near-identical matches within and across them. | A test pair with duplicates inside each source, overlap between sources and unique images returns reviewable groups with A/B provenance. |
| FR-17 | **Must — unique photographs.** Identify files with no detected counterpart in the other collection, without presenting uncertain matches or unavailable evidence as confirmed absence. | A known A/B fixture displays A-only and B-only photos, overlapping groups and unresolved candidates. Deferred files or a disconnected disk make comparison coverage visibly incomplete. A reviewer can correct inaccurate relationships. |
| FR-18 | **Must — comparison output.** Allow consolidated export and extraction of selected missing photos from either collection, after manual review. | The user exports a combined cleaned collection, then an A-only or B-only selection from the same fixture. Each output matches the user-confirmed selection. Unique photos are retained by default in consolidated mode. |
| FR-19 | **Must — non-destructive cleaning.** Exclusion affects only the export; the source files remain unchanged. | Before and after analysis/export, input file counts and contents are unchanged. No source file deletion, move or overwrite occurs. |
| FR-20 | **Must — cleaned folder.** Create one new, named folder outside both source roots containing all retained originals and no excluded photos. Default to a local, non-synced destination. | The exported folder opens independently. Reject paths resolving into either source. If a sync client might upload the output, warn and require explicit confirmation before any write. Declining leaves the destination unchanged. The application itself never uploads files. |
| FR-21 | **Must — preservation and integrity.** Preserve original file bytes and embedded metadata, including original quality. Handle conflicting filenames without overwriting. | Exported files match their corresponding source contents; retained embedded metadata is unchanged. Two distinct files with the same name are exported under distinct names. Any incomplete export is reported. |
| FR-22 | **Must — storage statistics.** Show input size, retained/excluded counts, final output size and potential reduction in exported size. | Metrics reconcile with the source inventory and final selection without double counting. Report any unknown sizes or incomplete coverage. Explain that original photos still occupy the same storage. |

An export is considered complete only when all retained files have been successfully produced. If storage is insufficient or source access expires, the application reports the problem instead of presenting a partial export as complete. The user can select a destination or retry.

## 6 Supporting requirements and project constraints

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| FR-23 | **Must — guest and optional sign-in.** Allow guests to select, scan, compare, review and export offline. Offer optional Google sign-in and sign-out for account-specific saved work. Google identity grants no local file or Drive rights. | With the network unavailable or sign-in cancelled, a guest can complete both modes. Two test accounts sign in and out independently. Neither another account nor a guest sees the first user's saved work. No Drive scopes or photo data enter the sign-in flow. |
| FR-24 | **Must — save and resume.** Keep signed-in users' decisions, group corrections and pending work locally per account on the same device. Allow discard. Use temporary guest state by default and disclose its lifetime. | Close and reopen as the same account. Restore the correct decisions only after reconnecting and validating the relevant files. Flag changed or unavailable originals and allow retry. Discard removes saved review state without touching photos. Guest decisions do not silently persist or transfer into an account. |
| FR-25 | **Must — responsive desktop experience.** Provide the core review and export journey on supported desktop systems with accessible keyboard and pointer controls. | On each agreed OS and hardware configuration a tester can select folders, monitor and cancel a scan, enlarge and review photos, correct groups, compare and export. The interface remains usable and reports recoverable failures clearly. |

### Nonfunctional requirements

| ID | Constraint | Verification |
| --- | --- | --- |
| NFR-01 | Process photos, metadata, paths, hashes, previews, embeddings, decisions, manifests and research feedback locally. Only minimal identity data for optional authentication may leave the app. No photo hosting, remote analysis or photo-derived logs. | Inspect network and logs across both modes and sign-in. Verify no photo-related transfers or automatic retrieval of placeholders. Distinguish the app's behavior from a separate sync client acting on a user-confirmed destination. |
| NFR-02 | Processing should be efficient and responsive. Avoid exhaustive high-cost comparisons where metadata can safely narrow candidates and avoid unnecessary copies. | Measure elapsed scan and export time, time to first useful result and responsiveness on representative desktop configurations. Numeric limits are TBD. |
| NFR-03 | Protect original files and make failures recoverable. | Run cancel, reconnect, malformed-file, permission-denied and insufficient-storage cases; no unauthorized file modification, loss or silent incompleteness. |
| NFR-04 | Use native Python and Polars for suitable structured analytical work. Prefer Polars over pandas. Use specialized libraries where necessary for metadata parsing, image processing, model inference, file access or the desktop interface. | Review the dependency manifest and pipeline. Metadata tables, date filtering/batching, joins, grouping and statistical summaries use Polars where suitable. Any deviation has a documented reason. |

Polars handles tabular inventory and analysis. Select visual similarity methods separately through evaluation. M0 must validate desktop integration and packaging before choosing application dependencies.

## 7 Acceptance and academic evaluation

Functional acceptance criteria establish what the system must do. Quantitative success targets for detection accuracy, runtime and usability will be agreed only after a baseline assessment. No numerical accuracy or processing-time guarantee is implied by these requirements.

| Evaluation dimension | Evidence to collect |
| --- | --- |
| **Detection validity** | Labeled exact copies, transformed copies, near-identical shots and unrelated negatives. Report precision and recall by match type, false matches and grouping errors. |
| **Batching effectiveness** | Compare a time-filtered candidate approach with a suitable unrestricted baseline on a manageable labeled subset. Record candidate counts, runtime and matches missed because of metadata constraints. |
| **Screenshot classification** | Labeled screenshots and camera photos, including difficult examples; report classification errors separately. |
| **Performance and capacity** | Record input count, total bytes, resolution mix, desktop OS and hardware, disk type, runtime, scan duration, review responsiveness and export duration at representative sizes up to the target of 5,000. |
| **Usability** | Observe users completing cleaning, comparison, correction and export. Record task completion, manual review time, errors and comparison with manual organization. |
| **Safety and privacy** | Verify source and exported contents, account/session separation, authorized input boundaries and absence of unauthorized photo transfers. |

Use a representative, consented or appropriately licensed dataset spanning smartphone camera photos, bursts, edited/resized copies, screenshots, different dates and missing metadata. Include hard negatives such as similar scenes from different occasions. Keep evaluation images separate from data used to choose the model or tune its similarity threshold. Record device and dataset characteristics so results remain interpretable.

**Release acceptance.** The agreed desktop workflows pass functional tests on the approved workload within measured limits. Exported collections match confirmed selections, source files remain unchanged and the application transmits no photo data. Detection performance and usability must meet thresholds agreed by the team. Research under D-11 is separate from MVP acceptance.

## 8 Decisions and feasibility gates

The [decision register](09_Decision_and_Risk_Register.md) is the authoritative list of resolved boundaries, open questions and evidence. Use the following gates to plan verification.

| Gate | Relevant decisions |
| --- | --- |
| Local inputs and output | D-02 media coverage, D-03 safe access and export, D-08 workspace and recursion |
| Capacity and runtime | D-01 combined workload, D-04 execution and packaging, D-07 hardware and success targets |
| Review and account isolation | D-05 detection, D-06 identity and retention, D-10 staged provider access |
| Product scope | D-09 desktop delivery, D-11 separate synthetic research |

### Reference material

- Apple Support, [Using HEIF or HEVC media on Apple devices](https://support.apple.com/es-es/116944). Use camera originals for local format testing.
- Polars, [Lazy API](https://docs.pola.rs/user-guide/concepts/lazy-api/) and [Usage](https://docs.pola.rs/user-guide/lazy/using/). Compare eager and lazy plans using representative desktop workloads.

Run the [M0 feasibility checks](03_Feasibility_Assessment.md) and record results against the [validation plan](10_Validation_and_Acceptance_Plan.md). Update D-01 through D-08 with evidence as decisions are resolved.
