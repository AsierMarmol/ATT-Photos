# Decision and Risk Register

Version 0.4.2 | 17 December 2026 | Project owner direction and open engineering decisions

## Accepted product direction

The owner selected the desktop workflow on 17 December 2026. This supersedes the original browser and phone delivery constraint in handoff v0.3. See [ADR 0001](../adr/0001-local-desktop.md) and the [change log](../../CHANGELOG.md). No performance, security certification or instructor sign-off is implied.

| ID | Direction |
| --- | --- |
| S-01 | A desktop application cleans one collection or compares two. Windows and macOS are the first test targets. |
| S-02 | Each collection has one explicitly authorized source folder. Use a picker or drop, read only and scan on request. No mandatory input copy. |
| S-03 | Check exact duplicates globally. Use time for visual candidates with overlap and missing or changed date fallback. Select a conservative fixed threshold after validation. |
| S-04 | Users decide what to keep, correct groups independently and review screenshots separately. Unreviewed photos remain retained. No production ranking or automatic selection. |
| S-05 | Export retained original bytes once to a new flat folder. Exclusion never frees source storage. Deletion and quarantine are out of scope. |
| S-06 | Guest mode works offline. Optional Google sign-in separates saved local sessions by account. No Drive permission, file grant or session sync follows from sign-in. |
| S-07 | Test 5,000 photos. Start with JPEG and PNG. Use Python and Polars for suitable structured work and specialist libraries for pixels when justified. |
| S-08 | Prioritize measured CV and grouping accuracy on representative datasets. Review, comparison and export come next. Support sessions, screenshots, login and statistics. |

## Decisions recorded this revision

| ID | Status and scope | Evidence and review trigger |
| --- | --- | --- |
| D-09 | Accepted. Desktop delivery with local Python processing replaces the browser and phone MVP. No remote photo processing. | Owner direction, ADR 0001. Revisit device scope if M0 reveals a blocker. UI toolkit, packaging and performance are open. |
| D-10 | Accepted for the MVP. Guest and optional Google identity, folder picker and drop, external drives and locally available folders from Google Drive for desktop, OneDrive and Dropbox. | Validate T01, T11–T16 and T18. Reassess direct Drive access in phase 2 and OneDrive/Dropbox in phase 3 only with separate approval and permissions. |
| D-11 | Research direction accepted. Explore why people favor different photographs. Data collection, consent design, estimator and any product behavior remain open. | [Preference protocol](../research/photo-preferences.md), T19. Synthetic work only until the team approves a study. No implicit training on keep/exclude or sharing records. |

## Decisions still needing evidence

| ID and priority | Resolved boundary and remaining question | Evidence |
| --- | --- | --- |
| D-01 Critical | Benchmark 5,000 total first. Agree combined versus per-source cap, byte and resolution limits and acceptable wait. | M0 S6 on target machines |
| D-02 High | JPEG and PNG baseline. Decide whether HEIC/HEIF decoding and original-byte export qualify for launch. | S1 and S4, orientation and metadata fixtures |
| D-03 Critical | Desktop read-only sources and separate named output agreed. Verify links, permissions, placeholders, cloud status detection, removal and reconnection per OS/provider. | S1, S4, S5 and T01 |
| D-04 Critical | Local Python and Polars agreed. Compare interface toolkit, worker isolation, cancellation, packaging, distribution and dependency licenses. | S2 and S6, packaged builds and profiling |
| D-05 Critical | Choose overlap, fallback, model or classical method, grouping and threshold on validation only. Keep preference labels separate. | S3 and held-out protocol in 04 |
| D-06 High | Google sign-in is optional. Determine token lifecycle, offline re-entry, retention, recovery, sign-out, session discard and whether to offer persistent guest state. Default to temporary guest work during evaluation. | S5, two accounts and guest isolation, T14/T16 |
| D-07 High | Select supported OS versions and hardware, datasets, timing and memory limits, quality and usability targets, sign-off owners and deadline. | S0, S6 and 04/10 |
| D-08 Medium | Default to logical batches. Confirm recursion and cache lifetime. Require evidence before adding physical staging. | S1 and S6 |

## Risk register

Ratings are qualitative estimates of likelihood and impact. Reassess after M0.

| Risk | Rating | Mitigation or trigger |
| --- | --- | --- |
| R-01 Remote-only file or disconnected volume | High / High | Defer unavailable or unknown cloud placeholders before reading any bytes. Explain offline preparation. Recheck identity on reconnect. |
| R-02 Incompatible desktop runtime or installer | Medium / High | Test clean builds, native dependency compatibility and cancellation on each target before selecting a toolkit. |
| R-03 Long scan or memory pressure | High / High | Bound queues and previews, profile progressive sizes, checkpoint local state and report incomplete jobs. |
| R-04 False matches and transitive groups | High / High | Hard negatives, overlap, fallback, manual correction and held-out evaluation. |
| R-05 Unsupported format or metadata loss | Medium / High | Compare source bytes, embedded fields and exported bytes. Report skipped inputs. |
| R-06 File loss or partial export | Medium / Critical | Reject source overlap, traversal and unsafe links. Exclusive writes, collision handling and verification before success. |
| R-07 Data leak or session mix | Medium / Critical | Local-only state outside sync roots, identity isolation, network checks, no analytics or private fixtures in Git. Warn before a potentially synced export and require separate confirmation. |
| R-08 Scope or agent drift | High / Medium | Use shared IDs, owner decisions and a versioned handoff. Verify [approval and both hosted checks](../project/github-setup.md#merge-requirements) for each PR. |
| R-09 Biased validation or overclaiming | Medium / High | Split by event/family, avoid tuning on test, record selection bias and actual workloads. |
| R-10 Preference inferred without consent or mistaken for quality | Medium / High | Separate explicit opt-in, tie/skip options, no hidden labels, independent evaluation and revocation tests. |
| R-11 Provider access broader than necessary | Medium / High | No storage scopes during sign-in. Require a separate design, opt-in and threat review before any provider API. |

## Repository controls

**B02 / R-08 · 17 December 2026.** The owner enabled [ruleset 29830804](https://github.com/AsierMarmol/ATT-Photos/settings/rules/29830804) after PRs #3 and #4 merged without recorded approvals. Both `dev` and `main` now require a teammate's approval and Windows and macOS checks. Recheck the [merge requirements](../project/github-setup.md#merge-requirements) after changes to branch targets, job names or review policy.

## Recordkeeping

For each change record the date, owner role, affected IDs, options, rationale, tests, uncertainties, approval and revisit trigger. Update the source documents and change log, then rebuild the shared handoff. Preserve earlier versions. The public repository uses feature branches into dev and release PRs into main. The rubric, deadlines, product naming, staffing and exact desktop support matrix remain unconfirmed.
