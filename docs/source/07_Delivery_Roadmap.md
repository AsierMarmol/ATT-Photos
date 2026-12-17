<!-- Desktop revision of the v0.3 handoff, pp. 23–24. The source PDF is a historical snapshot. -->

# Delivery roadmap and responsibilities

**v0.4.2 · 2026-12-17** · Four-person ATT team. Work packages are unassigned. Dates and the course deadline remain open.

The public repository and Python development environment are in place. [ADR 0001](../adr/0001-local-desktop.md) records the local desktop direction. [M0](03_Feasibility_Assessment.md) still needs measured evidence. A smoke test or an isolated probe cannot establish product readiness.

## Milestones and gates

| Milestone | Demonstration | Exit criteria |
| --- | --- | --- |
| M0 · Feasibility | S0–S6 on synthetic fixtures. Start with Windows and macOS. Cover local and removable storage, offline copies in sync folders, metadata, native Python and Polars, cancellation, export, session isolation and capacity. | Record results for each tested configuration and flag missing coverage. Resolve the relevant D-01–D-08 questions in ADRs before committing to a toolkit, package or workload claim. |
| M1 · Core workflow | Guest chooses or drops one folder, inventories supported files, reviews global exact matches and exports the confirmed selection locally. | T01, T02, T05, T09, T11, T12 and T16 pass for the supported slice. Verify source and output bytes even after failures. |
| M2 · Intelligent analysis | Compare temporal candidates with an unrestricted baseline, evaluate modified and near matches, handle uncertainty, review screenshots and correct groups. | T04 and T06–T09. Report misses by transformation and grouping errors. Freeze the validated model or method and thresholds before held-out testing under D-05 and D-07. |
| M3 · Full desktop workflow | Compare A/B and export consolidated, A-only or B-only selections. Reconcile statistics, support guest use and optional Google sign-in, and resume the correct account's work on the same device. | T10–T16. A sign-in failure leaves guest work available. Revalidate changed and disconnected sources. No Drive permission follows from login. |
| M4 · Compatibility and capacity | Exercise the packaged app on the agreed OS and hardware matrix. Record cold and warm runs, interruption, recovery, offline use, sync risks, network activity and accessibility. | Review T01–T18, including capacity and Polars reproducibility, against agreed limits. Report unsupported environments. Escalate unresolved blockers before release. |
| M5 · Academic submission | Demonstrate a reproducible installation and workflow with approved data. Submit the held-out evaluation, methodology, evidence, limitations and setup guide. | Another teammate reproduces the run. Review consent, licenses, privacy and evidence. Obtain team sign-off. |

The critical path runs through M0. Dataset preparation and synthetic research can proceed independently. Keep the optional D-11 preference study separate from the accuracy evaluation and MVP release gate.

## Work packages

| Package | Responsibility | Review handoff |
| --- | --- | --- |
| WP1 · Product and integration | Requirements, decisions, issue scope, dependencies, acceptance and demo | Confirm contracts, permissions and release evidence across packages. |
| WP2 · Computer vision and ML | Dataset and label protocol, candidate methods, classification, conservative grouping, independent preference experiment | Give WP3 a versioned schema and WP4 examples of uncertain and corrected groups. |
| WP3 · Data and runtime | Inventory, metadata, global digests, time windows and fallback, Polars processing, bounded workloads and benchmarks | Agree progress, cancellation and recovery behavior with WP4. |
| WP4 · Desktop experience and QA | Source selection, review, authentication, sessions, safe export, accessibility and platform testing | Supply reproducible acceptance evidence and report privacy failures to WP1. |

Team members choose owners at planning time. Each work package needs a reviewer from another package. Split independent tasks into separate issues.

## Backlog

P0 items protect correctness and unblock implementation. P1 items complete the MVP. P2 items are separate investigations or later integrations. B02 setup is complete. Other rows describe planned work, with evidence recorded separately.

| ID | Priority · milestone | Task | Dependencies | Acceptance evidence |
| --- | --- | --- | --- | --- |
| B01 | P0 · M0 | Confirm the target matrix and remaining decision questions. | [01](01_Project_Scope.md), [02](02_Functional_Requirements_and_Acceptance_Criteria.md), [09](09_Decision_and_Risk_Register.md) | S0 lists available hardware and OS versions, test owners when agreed, and evidence needed for open decisions. |
| B02 | P0 · Setup | Establish the public repository, branch flow and locked development tools. | Owner authorization | PRs #1–#4 integrated the environment and desktop foundations. Verify the handoff in a clean checkout and check the [merge requirements](../project/github-setup.md#merge-requirements) on both branches. |
| B03 | P0 · M0 | Probe picker and drop access, read-only roots, removable media, cloud placeholders, metadata and byte-preserving export. | B01, B02 | S1 and S4 cover denied access, links escaping the root, no silent downloads, collisions, low disk space, source integrity and sync warnings. |
| B04 | P0 · M0 | Exercise native Python and Polars, work off the UI thread, test progress and cancellation, and profile candidate desktop packaging. | B01, B02 | S2 and S6 record correct outputs and startup, scan, memory and cancellation results per platform. |
| B05 | P0 · M0–M2 | Prepare synthetic transformations and a consented or licensed evaluation set. | [04](04_Data_and_Model_Evaluation_Plan.md) | Record provenance, labels, hard negatives and separate development, validation and held-out event families. Keep private data outside Git. |
| B06 | P0 · M0–M2 | Compare global exact detection, classical similarity and time-based candidates. Evaluate a compact model only if justified. | B03–B05 | S3 and T04–T07 report candidate recall, time saved, grouping errors and missing-date failures. |
| B07 | P0 · M0 | Decide runtime, packaging, workload limits, formats, workspace, session rules and validation protocol. | B01, B03, B04, initial B06, B11 | Record alternatives, measured trade-offs and approval. Final detection thresholds wait for M2. No extrapolation from 5,000 total to 5,000 per source. |
| B08 | P0 · M1 | Implement the guest exact-match workflow. Add automated checks for the agreed stack. | B07 | Reproduce M1 from a clean checkout. Use synthetic fixtures in CI. |
| B09 | P1 · M2–M3 | Integrate visual grouping, manual correction and screenshot review. Reconcile decisions and counts. | B06, B08 | T06–T09 and T13 validate one decision per file and retention of unreviewed photos. |
| B10 | P1 · M4–M5 | Run the [validation plan](10_Validation_and_Acceptance_Plan.md), report held-out results, prepare the final demo and document limitations. | B09, B12, B13 | Reproducible T01–T18 evidence, source and export verification, resource use and supported desktop matrix. |
| B11 | P0 · M0 | Prototype temporary guest state and signed-in review state with synthetic identities. | B02 | S5 exercises restart, sign-out, account switching, missing drives and changed files. Use the results to resolve D-06 before implementing durable guest storage. |
| B12 | P1 · M3 | Integrate optional Google sign-in and same-device resume. | B07, B08, B11 | T14–T16 verify offline guest access, account isolation and no photo permissions or photo-derived account traffic. |
| B13 | P1 · M3 | Compare two folders and implement the three comparison export modes. | B08, B09 | T10–T13 preserve provenance, keep uncertainty visible and verify every confirmed original exactly once. |
| B14 | P2 · Research | Investigate why people prefer one photo over another, starting with synthetic choices. | D-11, [study plan](../research/photo-preferences.md) | T19 separates voluntary choices and reasons from keep/exclude decisions. No automatic training, live ranking or change to export. Review consent and method before any human study. |

## Storage integration phases

These phases describe provider scope independently of delivery milestones M0–M5.

1. **MVP** uses explicitly selected files available offline through the filesystem, including folders managed by Google Drive for desktop, OneDrive or Dropbox. Defer cloud-only or uncertain entries. Default to a separate local destination outside synced folders. Warn and require confirmation when a provider might upload an export.
2. **Phase 2** evaluates a direct Google Drive integration under D-10. It needs a separate permission flow, data-flow review, tests and approval before any implementation.
3. **Phase 3** considers OneDrive and Dropbox APIs under the same conditions. No provider API work blocks the MVP.

## Delivery practice

At each meeting, review completed work with evidence, blockers, decisions, ownership and the next small task. Start from `dev`, review the feature PR into `dev`, then use a release PR from `dev` to `main`. Follow [CONTRIBUTING.md](../../CONTRIBUTING.md). Record the reason, affected requirements, tests and privacy implications of each approved scope change in the decision register.

Keep the [change log](../../CHANGELOG.md) and [shared PDF](../../ATT_Project_Handoff_Context.pdf) aligned with the working Markdown. Include these updates alongside the corresponding changes in the same PR. Keep the v0.3 archive private.
