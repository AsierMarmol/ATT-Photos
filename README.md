# ATT Photo Cleaner

A local desktop photo organizer for the Advanced Tech Track at IE University.

The goal is to help people review duplicates, compare two collections and export their chosen originals. Photo analysis stays on the device. People decide what to keep, and the original files remain unchanged.

## Project status

We have a Python development environment and isolated experiments. The desktop app, sign-in and photo analysis are still to be built. Windows and macOS are the first feasibility targets.

The [desktop workflow](docs/desktop.md) covers guest access, optional Google sign-in, folder selection and drag and drop. The first release targets local folders, external drives and offline copies managed by Google Drive for desktop, OneDrive or Dropbox. Signing in grants no access to files. Direct cloud APIs are deferred.

The [desktop decision](docs/adr/0001-local-desktop.md) records the scope and open decisions. [Photo preference research](docs/research/photo-preferences.md) explores why two people might choose different shots from a burst. Only the user decides what to keep.

## Team handoff

Start with the [current handoff PDF](ATT_Project_Handoff_Context.pdf) and [change log](CHANGELOG.md). Use the editable [requirements](docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md), [decision register](docs/source/09_Decision_and_Risk_Register.md), [backlog](docs/source/07_Delivery_Roadmap.md) and [acceptance plan](docs/source/10_Validation_and_Acceptance_Plan.md) to plan work.

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [branch guide](docs/project/github-setup.md) before starting. [AGENTS.md](AGENTS.md) is the common contract for every coding agent. [CLAUDE.md](CLAUDE.md) imports it and the [kickoff prompt](START_CODEX.md) helps new sessions find the same context. Follow the [handoff refresh steps](docs/desktop.md#keeping-the-handoff-current) when scope, behavior or evidence changes.

## Local development

Use Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). The reference setup uses uv 0.12.23 and CPython 3.14.7. The project requires Python 3.12 or later. Run the following in the repository root in Windows PowerShell or a macOS terminal.

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest -q
uv run --locked python scripts/check_repository.py
```

For ongoing work, use the [team briefing procedure](docs/project/github-setup.md#start-a-task) after fetching. The [PR checks](.github/workflows/checks.yml) cover the change log, locked setup, formatting, tests and repository rules. A passing local run does not establish a hosted result.

The first sync uses [the selected Python version](.python-version), creates `.venv` and installs the development dependencies from [uv.lock](uv.lock). Allow network access for missing Python or package downloads. Once the dependencies are cached, `uv sync --locked --offline` works without a network connection. The project keeps its cache in `.cache/uv`. Both directories are ignored by Git.

Use `uv run` without activating the environment. For an editor, choose `.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on macOS. No account, secrets or `.env` file are required. See [.env.example](.env.example) for an optional offline setting.

### What the checks cover

- Ruff checks lint rules and formatting. Run `uv run --locked ruff format scripts tests` to apply formatting to these folders.
- pytest checks native Polars operations, both experiments and the repository check's independence from personal global Git rules. Production time windows remain open.
- The [repository check](scripts/check_repository.py) tests sensitive and shareable paths and flags tracked files excluded by `.gitignore` or `.git/info/exclude`. It ignores personal global Git rules. Review the diff for sensitive content separately.

### Run the isolated experiments

These commands take no photo paths or account credentials. The first uses a fresh synthetic fixture directory and the second uses fictional comparisons in memory.

```sh
uv run --locked python research/feasibility/desktop_probe.py
uv run --locked python research/experiments/preference_probe.py
```

See the [experiment record](docs/evidence/desktop-probes.md) for what was measured and what remains untested. Neither command starts the desktop application or signs in to a provider.

### Dependency changes

Keep development tools in the `dev` group in [pyproject.toml](pyproject.toml). Use `uv add --dev <package>` for justified additions. Review the version, license and lockfile changes together. Run `uv lock --check` and the checks above before submitting changes.

The initial development lock includes Ruff 0.17.7, pytest 9.2.0 and native Polars 2.2.0, all MIT licensed. The lock also includes the Polars runtime, iniconfig and pluggy (MIT), Pygments (BSD-2-Clause), colorama (BSD-3-Clause) and packaging (Apache-2.0 or BSD-2-Clause). Desktop UI, packaging, authentication and vision dependencies need feasibility evidence before adoption.

## Branches

- `main` holds reviewed releases.
- `dev` integrates changes before release.
- Start feature branches from [verified `origin/dev`](docs/project/github-setup.md#start-a-task) and open pull requests back into `dev`. Release pull requests go from `dev` to `main`.
- Both branches [require a PR](docs/project/github-setup.md#merge-requirements), at least one teammate approval and passing Windows and macOS checks from GitHub Actions.

Keep personal photos, image-derived data, private documents and credentials out of commits, issues and pull requests. Use synthetic fixtures for examples and tests.
