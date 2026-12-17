# ADR 0001 - Local desktop delivery

Accepted by the project owner on 17 December 2026 for D-09 and D-10. D-11 approves investigation only. This supersedes the v0.3 browser and phone delivery constraint. It does not select a toolkit or model.

## Why this changed

People want to compare existing folders, including external drives and offline copies managed by their own cloud clients. The academic work centers on similarity and grouping. Native Python and Polars avoid a browser runtime integration step. Performance at 5,000 photos is still a hypothesis to test.

| Option | Benefit | Cost |
| --- | --- | --- |
| Browser with on-device analysis | Mobile reach and distribution by URL | Directory access, folder export and the Python runtime require separate feasibility work |
| Local desktop application | Direct use of native Python and selected folders | Per-OS packaging, updates, permission boundaries and no phone client |
| Hosted photo analysis | Centralized computation | Sends private photos off-device and violates NFR-01 |

## Decision

Use one local desktop application. Evaluate Windows and macOS first. Guest mode supports the full local cleaning and comparison journey offline. Optional Google sign-in identifies the owner of saved local sessions. Selecting a folder remains a separate explicit action.

Start with folder selection and drag and drop. Support existing local and external folders and offline files managed by installed Google Drive, OneDrive or Dropbox clients. Defer direct storage APIs, cloud links and application-managed synchronization. Never silently download an entire library or write into a source. The program must explain any potential provider upload before writing to a synced location.

Keep similarity, retention and voluntary preference research independent. D-11 explores explicit comparisons and user-stated reasons on synthetic examples. Human studies, automatic learning, ranking and changes to exports are outside this approval.

## Consequences and review

- Revisit supported versions, packaging, workload caps, links and placeholders after M0 S0-S6. Failure requires an explicit scope decision before any fallback.
- Exercise guest and account boundaries with T14 and T16. Validate user control, source integrity and export with T01 and T09-T12.
- Investigate preference feedback separately under B14/T19. A successful counting experiment cannot establish model accuracy or consent to train.
- Record new decisions in the [register](../source/09_Decision_and_Risk_Register.md). The [validation plan](../source/10_Validation_and_Acceptance_Plan.md) defines acceptance.
