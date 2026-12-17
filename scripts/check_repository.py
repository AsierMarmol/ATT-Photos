"""Check Git's file selection without reading photo contents or creating test files."""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Hypothetical paths exercise the rules even on case-insensitive workstations.
PRIVATE = {
    ".env",
    ".ENV.Private",
    ".git-credentials",
    "private-handoff/ATT_Project_Handoff_Context-v0.3.pdf",
    "ATT_Project_Handoff_Context-old.pdf",
    "private-handoff/notes.md",
    "docs/adr/0002-draft.local.md",
    "docs/source/12_notes.local.md",
    "config/.env.production",
    "apps/desktop/.env.local",
    "apps/desktop/auth/client_secret_sample.json",
    "apps/desktop/auth/Client_Secret_sample.JSON",
    "apps/desktop/auth/token.json",
    "Token.JSON",
    "config/ToKeNs.JsOn",
    "apps/desktop/auth/oauth-tokens.json",
    "apps/desktop/auth/cache-OAuthAccessToken-backup.jSoN",
    "research/feedback/choices.txt",
    "research/PreferencePairs.JSON",
    "user-feedback.json",
    "config/credentials.json",
    "config/Credentials.json",
    "serviceAccountKey.json",
    "private-key.PEM",
    "config/signing.key",
    ".venv/bin/python",
    ".cache/uv/example.whl",
    ".ruff_cache/entry",
    ".pytest_cache/entry",
    "apps/desktop/build/bundle",
    "apps/desktop/Cleaner.app/Contents/MacOS/launcher",
    "installer.msi",
    "tests/fixtures/synthetic/photo.JpEg",
    "camera.JPG",
    "screen.PNG",
    "sample.HEIC",
    "image.heif",
    "sidecar.XMP",
    "research/datasets/source.txt",
    "research/experiments/embeddings.npy",
    "research/benchmarks/inventory.parquet",
    "research/Inventory.JSON",
    "cases/auth.CSV",
    "docs/evidence/scan.har",
    "exports/index.txt",
    "cleaned.ZIP",
    "export-manifest.json",
    "Metadata.json",
    "Embeddings.JSON",
    "fileHashes.json",
    "Groups.json",
    "local-session.json",
    "decisions.json",
    "private.sqlite",
    ".local/review.txt",
}
SHARED = {
    "ATT_Project_Handoff_Context.pdf",
    "AGENTS.md",
    "CLAUDE.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "START_CODEX.md",
    "docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md",
    "docs/source/09_Decision_and_Risk_Register.md",
    "docs/adr/0001-local-desktop.md",
    "scripts/build_handoff.py",
    "scripts/check_changelog.py",
    "scripts/team_context.py",
    ".github/workflows/checks.yml",
    ".env.example",
    ".python-version",
    ".github/pull_request_template.md",
    "apps/desktop/auth/tokenizer.json",
    "apps/desktop/auth/oauth-settings.json",
    "apps/desktop/export/.gitkeep",
    "apps/desktop/sessions/.gitkeep",
    "research/feasibility/desktop_probe.py",
    "research/experiments/preference_probe.py",
    "docs/research/photo-preferences.md",
    "packages/analysis/metadata/.gitkeep",
    "tests/fixtures/synthetic/generate.py",
    "docs/evidence/summary.md",
    "pyproject.toml",
    "tests/test_environment.py",
    "uv.lock",
}


def main() -> int:
    """Validate ignore rules and detect ignored files already in the Git index."""
    # Keep .gitignore and .git/info/exclude, independent of personal global rules.
    git = ["git", "-c", f"core.excludesFile={os.devnull}"]
    probes = sorted(PRIVATE | SHARED)
    result = subprocess.run(
        [
            *git,
            "-c",
            "core.ignoreCase=false",
            "check-ignore",
            "--no-index",
            "--stdin",
            "-z",
        ],
        cwd=ROOT,
        input=("\0".join(probes) + "\0").encode("ascii"),
        stdout=subprocess.PIPE,
    )
    if result.returncode not in (0, 1):
        return result.returncode
    ignored = set(result.stdout.decode("ascii").split("\0")) - {""}
    unexpected = PRIVATE ^ ignored
    if unexpected:
        print("Unexpected ignore behavior for synthetic paths", sorted(unexpected))
        return 1

    tracked = subprocess.check_output(
        [*git, "ls-files", "-z", "--cached", "--ignored", "--exclude-standard"], cwd=ROOT
    )
    if tracked:
        print("Tracked files match ignore rules. Review the index and local excludes.")
        return 1
    print(f"Passed {len(probes)} path checks. No tracked files match ignore rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
