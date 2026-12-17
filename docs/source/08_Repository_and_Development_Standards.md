<!-- Desktop revision of the v0.3 handoff, pp. 25–26. The source PDF is a historical snapshot. -->

# Repository and development standards

**v0.4.2 · 2026-12-17** · The team works in the public [ATT-Photos repository](https://github.com/AsierMarmol/ATT-Photos). PRs #1 and #2 established the Python environment. PRs #3 and #4 integrated the [desktop direction](../adr/0001-local-desktop.md) and shared handoff. GUI, packaging and production dependencies still need M0 evidence.

## Repository layout

This map includes planned responsibilities. Create modules only when a task needs them. A folder, test fixture or feasibility script does not imply a working application.

| Path | Purpose |
| --- | --- |
| `README.md`, `docs/desktop.md` | Shared onboarding and desktop scope. |
| `AGENTS.md`, `CLAUDE.md`, `START_CODEX.md`, `CONTRIBUTING.md` | Shared team instructions, onboarding prompt and collaboration rules. |
| `docs/source/`, `ATT_Project_Handoff_Context.pdf` | Public working Markdown and its current generated handoff. Preserve the private v0.3 archive separately. |
| `CHANGELOG.md` | Dated, shareable changes to scope, decisions, behavior and evidence. |
| `docs/adr/`, `docs/evidence/` | Decision records and reviewed aggregate measurements. Check each file before publishing. |
| `apps/desktop/ui/` | Accessible review, comparison, progress, cancellation and confirmations. |
| `apps/desktop/sources/`, `apps/desktop/export/` | Separate read-only folder access from verified original-byte output. |
| `apps/desktop/auth/`, `apps/desktop/sessions/` | Optional Google identity, guest mode and local session boundaries. |
| `packages/analysis/` | Metadata and temporal candidates, CV, similarity, grouping and A/B comparison. |
| `packages/contracts/`, `config/` | Shared versioned schemas, invariants and non-secret settings. |
| `research/feasibility/`, `research/experiments/`, `research/benchmarks/`, `research/notebooks/` | Reversible probes, evaluation code, workload measurements and exploration. Use synthetic data for shared examples. |
| `tests/` | Unit, contract, integration, acceptance and synthetic fixture generation. |
| `scripts/` | Local development and repository checks. |
| `.github/` | Shared issue and PR templates. PR checks for Windows and macOS. Report local and hosted results separately. |

The desktop UI coordinates the workflow. Keep file permissions, account access, inference, persistence and export separately testable without adding standalone servers or duplicating contracts.

## Collaboration

Follow the [shared agent instructions](../../AGENTS.md) and [contribution workflow](../../CONTRIBUTING.md). Task PRs into `dev` and release PRs from `dev` into `main` have the same [merge requirements](../project/github-setup.md#merge-requirements). Both require one teammate approval and passing Windows and macOS checks from GitHub Actions.

## Code and dependencies

- Follow the [README](../../README.md) for `uv`, locked dependencies, Ruff and pytest. Keep development tools in the development group. Choose additional libraries only after compatibility, privacy, license and resource review. Record exact package versions and the provenance, license and checksum of any future model weights.
- Keep Python functions small, typed and deterministic. Use descriptive `snake_case` names for functions and variables, `PascalCase` classes and `UPPER_CASE` constants. Document public contracts, units, side effects and recovery behavior. Raise actionable, specific errors without exposing sensitive data.
- Prefer Polars schemas, expressions and joins for structured work. Measure the value of lazy execution. Give a reason for exceptions. Use specialist libraries for pixels and model inference. Do not default to pandas.
- Keep expensive work off the UI thread, cap concurrent decoding and respond to cancellation. Handle interrupted copies, stale jobs, unavailable storage and partial results explicitly. Validate the same fixtures in development and packaged builds.
- Version pipeline settings, timestamp assumptions, thresholds, models and repeatable seeds. Report candidate counts and accuracy alongside latency, peak memory and disk usage. Avoid performance promises until measured.

## Privacy and platform checks

- Accept an explicitly selected or dropped folder only. Reject traversal beyond its boundaries, including aliases and links. Exercise removable volumes and offline files in synced folders. Defer cloud-only entries without fetching them.
- Use independent local export destinations. Check collisions, source overlap, bytes and embedded metadata. Default to non-synced storage. Explain external sync risks and require confirmation where applicable.
- Keep account tokens outside code, installer bundles, logs and fixtures. Use [the environment example](../../.env.example) only for non-secret guidance. Guest workflows must work without sign-in. Google identity never grants local or cloud file access. Check sign-out, account isolation and resume on the same device.
- Keep photos, real filenames, hashes, thumbnails, embeddings, manifests, sessions, reason labels and preference data outside public Git, CI and telemetry. The optional [D-11 study](../research/photo-preferences.md) uses explicit choices under separate consent. No automated ranking, decision changes or retraining.
- The [PR workflow](../../.github/workflows/checks.yml) checks new [dated entries](../desktop.md#write-and-verify-a-change-log-entry) against the PR base, locked installation, lint, formatting, tests and PDF freshness. Record actual Windows and macOS results separately. Tests against mocks do not establish device, sync client, packaging or sign-in compatibility.
- Verify ignored paths and review the diff manually. The repository check cannot detect secrets in allowed files. See [GitHub secret protection](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/block-merges-with-secrets) for optional controls.

## Decisions and handoff

The accepted decisions in [09](09_Decision_and_Risk_Register.md) and [functional baseline](02_Functional_Requirements_and_Acceptance_Criteria.md) govern technical proposals. For an ADR, include status, date, owner, context, alternatives, evidence, approval, consequences and affected requirements and tests. Mark proposals clearly until approved.

For each work item, follow the [handoff refresh steps](../desktop.md#keeping-the-handoff-current).

At handoff, name changed files, behavior, tests, limitations and the next step. Map evidence to [10](10_Validation_and_Acceptance_Plan.md). Retain failed and unrun cases. Ask a teammate to reproduce material claims before release.
