<!-- Revised from the v0.3 handoff, pp. 14–16. The original PDF remains a historical snapshot. -->

# Data and Model Evaluation Plan

Version 0.4 · 17 December 2026

The proposed experiment targets the [desktop workflow](../adr/0001-local-desktop.md). Dataset size, model, thresholds and success criteria remain open. No evaluation on real photo collections or participants has been completed.

## Research question and hypothesis

Does time-aware candidate batching combined with conservative visual similarity identify redundant smartphone photographs with acceptable recall and precision while reducing expensive comparisons and elapsed time relative to an unrestricted visual baseline? Assess whether metadata errors and missing timestamps negate the benefit. The user-facing goal is to reduce manual review while preserving control over exclusions.

## Dataset and labeling specification

| Class | Definition and examples |
| --- | --- |
| **E - exact** | The bytes are identical even when the name, path or filesystem date differs. |
| **M - modified** | Same underlying capture, e.g. resize, JPEG recompression, crop, rotate, color or exposure edit. Byte difference distinguishes it from E. |
| **N - near-identical** | Distinct captures of nearly the same moment/scene (burst or repeated pose), conservatively judged redundant enough to compare. |
| **U - unrelated** | Distinct images can show the same place on different days, the same person in a new context or similar composition, scenery or text. |
| **Ambiguous** | Reviewers disagree or evidence is insufficient. Report separately and never force a label. |
| **Screenshot attribute** | Screenshot vs camera photo, independently of E/M/N/U. Include visually challenging examples and edited screenshots. |

Use synthetic fixtures, suitably licensed datasets or photos volunteered with informed consent. Record the permitted uses. Permission for duplicate detection never implies permission to study personal preferences. Use synthetic transformations for controlled modified copies, but also test real edited and near shots. Track fixture/source ID, consent/licensing, original-capture family, event, class, transform, device/format, capture time presence/offset and annotation notes. Keep source data and per-photo records out of Git. Share only synthetic fixture generators and approved aggregate statistics. Use opaque IDs locally.

Split by original capture family, event, person and session to avoid leakage. Use development data for method exploration, validation for window and threshold tuning, and an untouched test set for final evaluation. Keep related bursts and transformed copies in a single split. Have at least two reviewers annotate a subset independently. Reconcile differences and keep unresolved cases ambiguous. Determine dataset size from available approved fixtures and report class counts, event and source distributions, split sizes and class imbalance.

## Candidate methods to evaluate

| Candidate | Strength | Limitation / decision |
| --- | --- | --- |
| **Global cryptographic digest (e.g. SHA-256)** | Deterministic exact-byte duplicates across all dates and sources | Not visual similarity. Hash files locally in bounded chunks (verify implementation/memory). |
| **Classical perceptual features (pHash/dHash plus optional aspect/color or local keypoint checks)** | Lightweight candidate screening and cheap visual baseline | Measure failure rates by transformation, especially for crops, rotations, edits and repeated patterns. |
| **Compact pretrained image embeddings, cosine or other validated distance** | Candidate for robustness on distinct shots and transformations | Similar subjects in unrelated events can cause false positives. Check the weights, license, desktop inference latency and memory. |
| **Hybrid staged pipeline** | Cheap filters, local visual features/model only for plausible/uncertain candidates | Added complexity and possible missed candidates. Compare benefit vs simple baseline. |

Do not choose model merely because it is called AI, or train a large model from scratch by default. Start with a simple classical image baseline and evaluate at least one lightweight licensed model only if feasible. Model/license/runtime and preprocessing versions must be recorded. Classical CV is acceptable if evidence supports it. No remote inference, external API or generative model is permitted for private photos.

## Experiment design

1. **Inventory** each authorized file with one opaque ID per source record. Defer cloud-only or uncertain entries without opening them. Extract capture time, orientation, dimensions, format and byte size from available local originals. Use Polars for typed dates, normalization, sorting, joins and summaries. Preserve the original timestamp and precision. Represent unknown capture time as null and mark any filesystem time fallback as low confidence.
2. **Check exact matches** globally across readable A/B inputs regardless of timestamp. Group by digest and verify byte equality. Measure this step separately from visual classification.
3. **Establish an unrestricted visual baseline** on a manageable labeled subset. Evaluate all eligible pairs per method with consistent preprocessing and distance calculations. A single pool of 5,000 photos contains 12,497,500 unordered pairs. If exhaustive evaluation is impractical, document sampling and potential bias.
4. **Compare temporal candidates** using sorted timestamps and overlapping windows or range queries. Trial windows could include ±10 s, ±60 s, ±5 min and adaptive burst ranges. Leave production defaults open. Include timezones, clock offsets, boundary cases and long bursts. Deduplicate unordered pairs across adjacent windows.
5. **Test fallback retrieval** for absent, invalid or edited times. Compare global visual signatures with a bounded similarity index. Include modified copies from the other collection. Record caps, missed pairs and reasons. Avoid materializing an unbounded pair matrix.
6. **Evaluate visual similarity** on orientation-corrected and downsampled analytical copies. Leave originals unchanged. Compare features and precision/recall at varied thresholds on validation data. Calibrate conservative rules per relationship type and identify ambiguous score bands.
7. **Check group assembly** deterministically. A–B and B–C similarity does not establish A–C similarity. Test representative or all-member checks and uncertain-group review. Group exact equivalence classes directly. Verify that group corrections leave keep decisions unchanged.
8. **Evaluate screenshots** by comparing metadata and image heuristics against a lightweight classifier. Report failures of filename and dimension heuristics separately. Preserve the same file ID in screenshot and duplicate views.
9. **Freeze the configuration** before a single held-out evaluation. Disclose all outcomes and limitations. Revisions require a new validation and independent test procedure.

## Measures and reporting

| Metric | Definition / interpretation |
| --- | --- |
| **Pair precision** | TP/(TP+FP) within each class or for a binary redundancy decision. Prioritize avoiding unrelated photographs in suggested groups. |
| **Pair recall** | TP/(TP+FN) per exact, modified and near category. Count missed candidates from batching and fallback in the denominator. |
| **Candidate coverage** | Eligible known visual matches present among candidates divided by all eligible known visual matches. |
| **Candidate reduction** | 1 − candidate pairs / eligible unrestricted pairs. Report both counts on the same subset with identical exact-pass handling. |
| **Group quality** | Record over-merged, split, ambiguous and corrected groups. Include pairwise membership scores where valid. |
| **Screenshot precision/recall** | Measure the screenshot label independently and show false positives and negatives. |
| **Runtime and resources** | Record cold and warm starts, inventory, digest, candidate, inference, grouping, first review and export timings. Include input count and bytes, OS, hardware, packaging, source type, peak memory, cancellation and responsiveness. |
| **User effort** | Compare manual and assisted review time, completion rate, correction count and selected photo count under matched tasks and instructions. |
| **Export correctness** | Reconcile retained IDs and byte digests. Check that the source remains unchanged and that no unauthorized transfers occur. |

State denominators, class support, confidence intervals or repeat variability where feasible. Mark undefined metrics as N/A. Pair speed comparisons by input, method, cold or warm status and repeat number. Report OS and source types separately. Count unavailable cloud placeholders independently from decoder failures. Exclude unreadable entries from visual scoring with declared counts and reasons. Mark comparisons incomplete if a missing counterpart could change the result. Set quantitative targets after a baseline and team agreement. Prioritize precision while reporting missed duplicates.

## Optional research on personal preferences (D-11, T19)

A relationship label answers “Are these photos related?” A preference answers “Which do I like more for this purpose, and why?” The same reviewer can prefer a brighter shot while keeping both, or value a less sharp photo because it captures an important moment. A user's choice does not establish a universal quality label.

The [preference study proposal](../research/photo-preferences.md) is a separate, opt-in experiment. Use synthetic choices until the consent, retention, withdrawal and study protocol have been approved. A proposed study could randomize presentation order within similar pairs, explicitly record preference or a tie, allow skipping, and separately invite an optional reason. Do not infer labels from keep/exclude actions, export selections, group corrections, login or time spent reviewing. Keep reasons self-reported. A feature correlation does not explain an individual decision.

If the team later authorizes modeling, compare simple baselines with a candidate on-device method using unseen events and capture families. Keep comparisons of the same pair together across order reversals. Report preference agreement on decisive responses alongside response counts, ties, skips, coverage, order effects and variability across people. Evaluate generalization to unseen participants separately from personalization. Keep choices, reasons and any learned state local and isolated. Explicitly test withdrawal and reset. No automatic retraining, production ranking, changed retention defaults or changes to D-05 thresholds follow from this research.

## Experiment records

- Keep dataset manifests outside the repository. Record fixture version, consent or license scope, split rules and seed. Never publish per-photo rows, preference events or private logs.
- Store reproducible scripts under `research/experiments/`. Record the commit, configuration, library versions, preprocessing, model provenance and weights license. Record any random seeds.
- Review aggregate evidence for disclosure risk before sharing. Include hardware, OS, source type, timing, sample counts, metrics, errors and rationale. Keep synthetic demonstrations separate from measured results on representative data.

## Selection gate (D-05, D-07)

Compare methods on validation, choose simplest feasible approach meeting approved accuracy/performance targets, then freeze threshold and evaluate held-out test. Explain how the chosen method performed on near duplicates and hard negatives. Academic report should distinguish hypothesis from measured results and demonstrate incremental benefit of temporal filtering versus baseline. Use validation outcomes to decide if fixed-window+fallback, cheap global stage or compact model is justified.
