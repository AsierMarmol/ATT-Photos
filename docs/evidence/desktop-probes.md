# Desktop feasibility evidence

17 December 2026 | Local Windows 11 x64 | CPython 3.14.7 | uv 0.12.23 | Polars 2.2.0

Reproduce from the repository root after `uv sync --locked`. The same commands and fixtures are available to each teammate. Use only the bundled synthetic cases. The commands do not accept paths to personal photographs.

## Folder integrity probe

Run `uv run --locked python research/feasibility/desktop_probe.py`. The script creates a fresh ignored directory under `.cache/desktop-probe-*` and leaves the tiny fixture available for inspection.

| Case | Expected and observed result |
| --- | --- |
| Two synthetic folders with three 1-pixel PNG files | Two files contain identical bytes under different names. The global check found one exact pair. |
| One explicit exclusion and two retained originals with the same name | The export produced two separate files with unique names in a new folder. Both matched the original bytes, including embedded text. |
| Source integrity | All three source names and contents matched the original snapshot after export. |
| Negative paths | Tests cover changed input, destination reuse, output corruption and unexpected input arguments. |

This partially exercises S1, S3 and S4 with a tiny in-memory byte comparison. It does not measure large-file throughput, camera EXIF, JPEG/HEIC decoding, removable drives, a desktop picker, drag and drop, actual cloud clients or export interruptions.

## Preference counting probe

Run `uv run --locked python research/experiments/preference_probe.py`. The fictional records include a revision, declined consent, withdrawal and a retention action. After filtering, six explicit responses remain. The three decisive responses comprise one A and two B choices. One tie, one neither and one skip are counted separately. One decisive response cites sharpness, one cites expression and one gives no reason.

The [T19 tests](../../tests/test_preference_probe.py) confirmed that identical retries count once and conflicting choices or reasons at the same revision fail in either input order. Withdrawn sessions and retention actions stay excluded. The numbers describe the fixture alone. Nobody participated and no model was trained.

## Remaining evidence

Run the [M0 plan](../source/03_Feasibility_Assessment.md) on approved Windows and macOS machines. Record cold and warm performance, permissions, availability, cancellation, packaging, guest and account isolation, and representative workloads. No measured scale, accuracy, user preference, real authentication or provider compatibility claim is made here.
