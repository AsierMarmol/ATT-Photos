"""B02 regression checks for the local team briefing after a fetch or pull."""

import subprocess

import pytest

from scripts import team_context


def test_log_entries_are_bounded() -> None:
    log = "".join(f"### B{i:02} " + ("sample " * 60) + "\n" for i in range(6))
    entries = team_context.recent_entries(log)
    assert len(entries) == 3 and all(len(entry) <= 220 for entry in entries)
    assert entries[0].startswith("B00")


@pytest.mark.parametrize("plan", ["./tests", r".\tests", "tests/", "tests\\", "./apps/../tests//"])
def test_plans_match_whole_path_components_and_include_local_changes(plan: str) -> None:
    incoming = {
        "README.md",
        "tests/unit/c.py",
        "tests2/b.py",
        "apps/desktop/ui/a.py",
        "apps/desktop/ui2/b.py",
        "docs/info.md",
        "docs/info.md.bak",
    }
    planned = [plan, r"apps\desktop\ui", "./docs/info.md"]
    assert team_context.overlaps(incoming, {"README.md"}, planned) == [
        "README.md",
        "apps/desktop/ui/a.py",
        "docs/info.md",
        "tests/unit/c.py",
    ]


def test_root_plan_covers_all_incoming_paths() -> None:
    incoming = {"README.md", "apps/desktop/ui/a.py"}
    assert team_context.overlaps(incoming, set(), ["."]) == sorted(incoming)
    assert team_context.overlaps(incoming, set(), []) == []


def test_case_variants_keep_the_upstream_spelling() -> None:
    incoming = {"tests/Case.py", "README.md", "apps/Test.py"}
    assert team_context.overlaps(incoming, {"Readme.md"}, ["./Tests"]) == [
        "README.md",
        "tests/Case.py",
    ]


@pytest.mark.parametrize("plan", ["", "/tests", r"C:\tests", "../outside"])
def test_invalid_plans_fail_instead_of_reporting_no_overlaps(plan: str) -> None:
    with pytest.raises(ValueError, match="repository-relative"):
        team_context.overlaps({"tests/a.py"}, set(), [plan])


def test_post_pull_uses_reviewed_commit_even_when_head_matches_dev(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def git(*args: str) -> str:
        if args[0] == "merge-base":
            return "tip" if args[1] == "HEAD" else "reviewed"
        if args[0] == "rev-parse":
            return "reviewed" if args[-1] == "old^{commit}" else "tip"
        if args[0] == "diff" and args[-2:] == ("reviewed", "origin/dev"):
            return "".join(f"tests/{i}.py\0" for i in range(8))
        if args[0] in {"branch", "ls-tree"}:
            return "origin/dev"
        return ""

    monkeypatch.setattr(team_context, "git", git)
    team_context.main(["--since", "old", "./tests"])
    output = capsys.readouterr().out
    assert "8 changed upstream paths | 8 overlaps" in output
    assert output.count("Inspect tests/") == 6
    assert "More overlaps exist" in output


@pytest.mark.parametrize("base", ["fork", "tip", None], ids=["diverged", "rewound", "unrelated"])
def test_changed_history_stops_before_a_misleading_summary(
    base: str | None, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def git(*args: str) -> str:
        if args[0] == "branch":
            return "origin/dev"
        if args[0] == "rev-parse":
            return "reviewed" if args[-1] == "old^{commit}" else "tip"
        if args[0] == "merge-base":
            if base is None:
                raise subprocess.CalledProcessError(1, args)
            return base
        raise AssertionError(f"Unexpected Git call: {args}")

    monkeypatch.setattr(team_context, "git", git)
    with pytest.raises(SystemExit) as failure:
        team_context.main(["--since", "old"])
    output = capsys.readouterr()
    assert failure.value.code != 0
    assert "origin/dev" in output.err
    assert "changed upstream paths" not in output.out
