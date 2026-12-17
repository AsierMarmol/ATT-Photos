"""B02 checks for meaningful additions to the shared work log."""

import subprocess

import pytest

from scripts import check_changelog

OLD = """## v0.4 | 2026-12-17

### 2026-12-17 | B02 - Check layout

Documented the layout to help reviewers.
**Checks** Read the PDF.
**Next** Check the contents.
"""
NEW = """### 2026-12-18 | B02 / D-11 / T19 - Check handoff inputs

Restricted inputs to avoid publishing drafts.
**Checks** Tested with synthetic drafts.
**Next** Review the new chapter list.

"""


def test_first_log_and_new_items_across_releases() -> None:
    check_changelog.validate("", OLD)
    check_changelog.validate(OLD, "## v0.5 | 2026-12-18\n\n" + NEW + OLD)
    check_changelog.validate(OLD, NEW.replace("B02 / D-11 / T19", "#42") + OLD)
    check_changelog.validate(OLD, NEW.replace("B02 / D-11 / T19", "S-01 / R-10") + OLD)


@pytest.mark.parametrize(
    "change",
    [
        "",
        OLD,
        OLD.replace("layout", "format"),
        OLD.replace("PDF", "handout"),
        OLD + NEW,
        OLD + OLD,
        OLD.replace("Check layout", "Copied") + OLD,
        NEW + OLD.partition("Documented")[0],
        NEW + OLD.replace("Read the PDF.", "Pending."),
        NEW.replace("2026-12-18", "2026-02-30") + OLD,
        NEW.replace("2026-12-18 | ", "") + OLD,
        NEW.replace("B02 / D-11 / T19", "task") + OLD,
        NEW.replace("Check handoff inputs", "") + OLD,
        NEW.replace("Restricted inputs to avoid publishing drafts.", "") + OLD,
        NEW.replace("Tested with synthetic drafts.", "") + OLD,
        NEW.replace("Review the new chapter list.", "") + OLD,
        NEW + "### Incomplete\n\n" + OLD,
    ],
)
def test_incomplete_edits_and_reused_entries_do_not_count(change: str) -> None:
    with pytest.raises(ValueError):
        check_changelog.validate(OLD, change)


def test_missing_base_is_not_treated_as_an_initial_log(monkeypatch: pytest.MonkeyPatch) -> None:
    def failure(*args, **kwargs):
        raise subprocess.CalledProcessError(128, "git")

    monkeypatch.setattr(subprocess, "check_output", failure)
    with pytest.raises(subprocess.CalledProcessError):
        check_changelog.base_log("missing")
