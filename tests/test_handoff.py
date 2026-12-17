"""Keep the shared project baseline usable in a checkout or an extracted archive."""

import re
from pathlib import Path

import pytest

from scripts import build_handoff
from scripts.build_handoff import PDF, chapters, current, fingerprint

ROOT = Path(__file__).resolve().parents[1]


def _source(number: int) -> Path:
    matches = [
        ROOT / name
        for name in build_handoff.HANDOFF_SOURCES
        if name.startswith(f"docs/source/{number:02d}_")
    ]
    assert len(matches) == 1, f"Expected one source document for {number:02d}, found {matches}"
    return matches[0]


def test_shared_handoff_is_complete() -> None:
    files = [
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "CONTRIBUTING.md",
        "START_CODEX.md",
        "CHANGELOG.md",
        "docs/desktop.md",
        "docs/adr/0001-local-desktop.md",
        "docs/research/photo-preferences.md",
        "docs/evidence/desktop-probes.md",
        "scripts/build_handoff.py",
        "ATT_Project_Handoff_Context.pdf",
    ]
    paths = [ROOT / name for name in files] + [_source(n) for n in range(1, 12)]
    missing = [p.relative_to(ROOT) for p in paths if not p.is_file() or not p.stat().st_size]
    assert not missing, f"Missing or empty handoff files: {missing}"


def test_baseline_ids_are_unique_and_preserved() -> None:
    # Read definition rows only. Allow additional IDs as the project grows.
    for number, prefix, count in [(2, "FR-", 25), (2, "NFR-", 4), (9, "D-", 11), (10, "T", 19)]:
        text = _source(number).read_text(encoding="utf-8")
        identifiers = re.findall(rf"(?m)^[ \t]*\|[ \t]*[*_`]*({prefix}\d+)\b", text)
        assert len(identifiers) == len(set(identifiers)), f"Duplicate IDs in {_source(number).name}"
        required = {f"{prefix}{i:02d}" for i in range(1, count + 1)}
        assert required <= set(identifiers)


def test_agents_share_the_same_baseline() -> None:
    baseline = {
        "README.md",
        "CONTRIBUTING.md",
        "docs/desktop.md",
        "CHANGELOG.md",
        "scripts/team_context.py",
    }
    baseline.update(_source(n).relative_to(ROOT).as_posix() for n in (2, 9))
    instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for path in baseline:
        assert path in instructions, f"Missing shared reference to {path}"
    assert "@AGENTS.md" in (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert "AGENTS.md" in (ROOT / "START_CODEX.md").read_text(encoding="utf-8")


def test_handoff_matches_sources_and_detects_a_changed_log() -> None:
    docs = chapters()
    assert current(PDF, fingerprint(docs)), "Rebuild the handoff per docs/desktop.md"
    docs[ROOT / "CHANGELOG.md"] += "\nExample change"
    assert not current(PDF, fingerprint(docs))


def test_unlisted_markdown_never_enters_handoff(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Local notes and unreviewed ADRs must not become public via the generated PDF."""
    for path in chapters():
        target = tmp_path / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# Shared", encoding="utf-8")
    monkeypatch.setattr(build_handoff, "ROOT", tmp_path)
    original = chapters()
    for name in (
        "docs/source/12_notes.local.md",
        "docs/adr/0002-draft.local.md",
        "docs/adr/0003-proposal.md",
    ):
        (tmp_path / name).write_text("# Synthetic private marker", encoding="utf-8")
    assert chapters() == original


def test_missing_handoff_source_stops_build(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(build_handoff, "ROOT", tmp_path)
    with pytest.raises(ValueError, match=r"CHANGELOG\.md"):
        chapters()


def test_source_protection_covers_export_success_and_failure() -> None:
    matrix = _source(10).read_text(encoding="utf-8")
    for scenario in ("T11", "T12"):
        assert re.search(rf"(?m)^[ \t]*\|[ \t]*[*_`]*{scenario}\b.*\bFR-19\b", matrix)
