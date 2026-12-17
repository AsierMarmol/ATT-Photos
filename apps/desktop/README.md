# Desktop application boundaries

The [desktop specification](../../docs/desktop.md) governs these planned components. They belong to one local application. Keep experimental code in `research/` until the team selects a toolkit and packaging approach.

| Area | Owns | Boundary |
| --- | --- | --- |
| `ui/` | Guest entry, sign-in choice, folder picker and drop, review and progress | No filesystem traversal or model training |
| `auth/` | Optional Google identity, verification and sign-out | No file access or Drive scopes |
| `sources/` | Selection, availability, provenance and read-only access | Never follow links outside a selection or trigger hidden downloads |
| `sessions/` | Owner-scoped local checkpoints and reconnect checks | No cross-account, cloud or implicit guest persistence |
| `export/` | User-confirmed selections, independent folder and byte verification | No source writes or overwrites |

Use Python and Polars for suitable structured work in `packages/analysis/`. Keep file identity, visual relationships, retention decisions and voluntary research responses separate. An interrupted or uncertain match cannot establish uniqueness. Show an incomplete result until every retained original has been verified.
