<!-- Adapted from ATT_Project_Handoff_Context.pdf, p. 2 (handoff v0.3). -->

# Project Scope One-Pager

**Project:** Intelligent Photo Cleaning & Management

**Course:** Advanced Tech Track (ATT), Master in Business Analytics & Data Science

**Team** · IE University ATT Photo Cleaner project group

**v0.4 · 2026-12-17** · The owner approved [local desktop delivery](../adr/0001-local-desktop.md) under D-09. See [the decision register](09_Decision_and_Risk_Register.md) for staging and open questions.

## Executive summary

ATT Photo Cleaner will run on the user's computer. People will be able to find duplicates, review related photos and export their chosen originals without signing in or sending their collection to a server.

The academic focus is detection and grouping accuracy. Compare a pipeline that uses capture time to narrow visual comparisons with a visual baseline on representative photos. Measure the effect on missed matches, review time and processing cost.

## Scope boundaries

### Desktop MVP

- Choose or drop one folder per collection. Read only the authorized files on local or external disks. Allow locally available folders managed by Google Drive for desktop, OneDrive or Dropbox. Warn and defer cloud-only files instead of triggering downloads.
- Use local Python and Polars for structured analysis. Check byte-identical copies globally. Evaluate time-based candidates and fallbacks for missing or changed dates. Target 5,000 photos with JPEG/JPG and PNG as the baseline.
- Support manual keep/exclude decisions, group corrections and screenshot review. Retain unreviewed photos. Offer guest access and optional Google sign-in for private, same-device recovery of account decisions. Sign-in grants no file or Drive rights.
- Compare two collections, preserve provenance and distinguish overlap, unresolved matches and unique files. Export a cleaned or consolidated collection, or selected A-only or B-only files.
- Copy retained originals byte-for-byte to a separate, verified folder. Default to a local destination outside synced folders. Warn and require confirmation before writing to a potentially synced location. Report the reduction in exported size while leaving source storage unchanged.

### Beyond the MVP

- D-10 defers direct provider APIs. Google Drive is a phase 2 candidate, followed by OneDrive and Dropbox in phase 3. Each requires separate authorization, privacy and feasibility review.
- D-11 permits synthetic preference research only. A future study needs separate approval and opt-in for on-device choices and reasons. Keep/exclude decisions never imply preference labels or trigger retraining. Production ranking is excluded.
- No browser or mobile product, remote photo analysis, hosting, automatic syncing, direct sharing, deletion, quarantine, automatic selection, editing or compression.
- Videos, professional RAW and Live Photos are excluded. HEIC/HEIF support awaits validation.

## Feasibility and acceptance

Windows and macOS are the first M0 test targets. Verify access, cancellation, offline processing, original-byte export, recovery and scale before choosing a UI toolkit or packaging strategy. Check disconnected drives and changes to file availability. A failure must be visible and recoverable without altering a source.

Use the [acceptance criteria](02_Functional_Requirements_and_Acceptance_Criteria.md) and [validation plan](10_Validation_and_Acceptance_Plan.md) to assess grouping errors, data integrity, usability and time savings. Exact OS support, the combined workload limit, model, thresholds, schedule and team assignments remain open.
