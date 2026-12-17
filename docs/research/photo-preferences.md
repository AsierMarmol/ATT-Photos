# Why do people prefer one photograph?

B14 / D-11 / T19. Research proposal. Only the synthetic counting probe is authorized. No real choices are collected. Similarity research and manual retention keep their existing acceptance criteria.

## A decision is not a quality label

Imagine two shots of a birthday. One is sharper. In the other a friend is laughing. A person might pick the sharp one for printing, favor the candid one for a memory, and still keep both. An exclusion may simply remove a duplicate. Calling the excluded photo bad would teach the wrong lesson.

Study three independent questions. Are the shots related? Which one, if either, does this person prefer for this purpose? Which originals should be exported? Only the third answer can affect the selection. A correction, a click, time on screen, a skipped item and an export are never training labels.

## Proposed study flow

1. Ask separately for permission to take part. Give the same cleaning features to people who decline. Require team and any necessary study approval before involving participants.
2. Present two related but visually distinct photographs from the same event. Keep comparable size and orientation, randomize left and right, allow zoom and avoid hints from model scores. Distinguish the comparison sides from collection A/B.
3. Ask “Which photo would you choose for this purpose?” Offer left, right, equally preferred, neither and skip. A tie means no preference. Neither means both are unsuitable. A skip supplies no label.
4. Ask optionally “What mattered most?” Start with sharpness, expression, composition and personal meaning. Pilot other reasons such as lighting, motion, distraction or privacy. Allow no explanation. Avoid free text by default. A stated reason is a self-report and does not prove causation.
5. Permit edits and withdrawal. Explain storage and retention before participation. A later choice replaces an earlier one for the same pair. A withdrawal invalidates the session. Define how to discard records and derived model state before any real training.

## Proposed data boundary

Use an opaque local study session and unordered pair key, randomized presentation order, revision, consent status, explicit response, optional reason code and task context. Bind a side to an image only within the local study. Keep identity, production decisions and source paths outside this table. Never send photos, responses or learned weights to an external service. No background collection. Durable storage and retention duration require approval. Protect local study state from sync folders and other accounts.

## How learning could be evaluated

| Question | Proposed method | Failure check |
| --- | --- | --- |
| Can observable differences explain a choice? | Compare chance and a simple sharpness rule with a transparent pairwise model using feature differences. Swap sides as a consistency test. | Detect position bias and report choices that technical features cannot explain. |
| Does personalization help? | Compare a common baseline and a per-person model on later unseen events. Include a cold-start group with no history. | Split by event and original family. Hold people out separately for any new-user claim. Never mix transformed copies between splits. |
| What reasons recur? | Report counts, missing reasons and within-person variation by context. Compare stated reasons with model behavior only after prediction. | Exclude post-choice reasons and final keep decisions from model inputs to prevent leakage. |
| Does it help real decisions? | Consider opt-in suggestions only after approval. Compare time, corrections, disagreement and ability to ignore a suggestion. | Never change groups, preselect an exclusion or suppress a photo. |

Report support, ties, neither and skip rates separately. For decisive choices report held-out pairwise accuracy, uncertainty by participant or event and coverage when abstaining. Report calibration if producing probabilities. Repeated comparisons can test consistency. A universal aesthetic score is outside the study. Participants, licensing, representation, minimum sample, acceptance thresholds, model selection and any future release are open.

## Current experiment

Run `uv run --locked python research/experiments/preference_probe.py`. The [probe](../../research/experiments/preference_probe.py) counts invented responses in memory. After filtering for consent and explicit preferences, it counts identical retries once and rejects conflicting choices or reasons for the same session, pair and revision. Only the highest revision for each session and pair counts. It has no images, feature extraction, prediction, persistent profiles or connection to export. See the [evidence record](../evidence/desktop-probes.md).
