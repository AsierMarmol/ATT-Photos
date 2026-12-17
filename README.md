# ATT Photo Cleaner

A browser-based photo organization project for the Advanced Tech Track at IE University.

The goal is to help people review duplicates, compare two collections and export their chosen originals. Photo analysis stays on the device. People decide what to keep, and the original files remain unchanged.

## Project status

The local Python development environment is ready for feasibility work. There is no application to launch yet. M0 will test local file access, Python and Polars in a browser worker, byte-preserving export and session recovery on desktop and mobile browsers.

## Local development

Use Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). The reference setup uses uv 0.12.23 and CPython 3.14.7. The project requires Python 3.12 or later. Run the following in the repository root in Windows PowerShell or a macOS terminal.

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest -q
uv run --locked python scripts/check_repository.py
```

The first sync uses [the selected Python version](.python-version), creates `.venv` and installs the development dependencies from [uv.lock](uv.lock). Allow network access for missing Python or package downloads. Once the dependencies are cached, `uv sync --locked --offline` works without a network connection. The project keeps its cache in `.cache/uv`. Both directories are ignored by Git.

Use `uv run` without activating the environment. For an editor, choose `.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on macOS. No account, secrets or `.env` file are required. See [.env.example](.env.example) for an optional offline setting.

### What the checks cover

- Ruff checks lint rules and formatting. Run `uv run --locked ruff format scripts tests` to apply formatting to these folders.
- pytest checks a native Polars join and timestamp grouping using synthetic rows, including a missing time and an exact minute boundary. It also checks that a personal Git ignore rule for `.python-version` does not break the repository check. Browser compatibility and production time windows remain open.
- The [repository check](scripts/check_repository.py) tests sensitive and shareable paths and flags tracked files excluded by `.gitignore` or `.git/info/exclude`. It ignores personal global Git rules. Review the diff for sensitive content separately.

### Dependency changes

Keep development tools in the `dev` group in [pyproject.toml](pyproject.toml). Use `uv add --dev <package>` for justified additions. Review the version, license and lockfile changes together. Run `uv lock --check` and the checks above before submitting changes.

The initial development lock includes Ruff 0.17.7, pytest 9.2.0 and native Polars 2.2.0, all MIT licensed. The lock also includes the Polars runtime, iniconfig and pluggy (MIT), Pygments (BSD-2-Clause), colorama (BSD-3-Clause) and packaging (Apache-2.0 or BSD-2-Clause). Browser dependencies will be evaluated separately.

## Branches

- `main` holds reviewed releases.
- `dev` integrates changes before release.
- Start feature branches from `dev` and open pull requests back into `dev`. Release pull requests go from `dev` to `main`.

Keep personal photos, image-derived data, private documents and credentials out of commits, issues and pull requests. Use synthetic fixtures for examples and tests.
