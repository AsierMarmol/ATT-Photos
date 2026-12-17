"""Verify the synthetic research probe's consent and aggregation rules."""

import subprocess
import sys
from pathlib import Path

import pytest

from research.experiments.preference_probe import SYNTHETIC, Response, summarize


def test_aggregate_counts_once_per_session_and_pair() -> None:
    assert summarize(SYNTHETIC) == {
        "A": 1,
        "B": 2,
        "decisive": 3,
        "tie": 1,
        "neither": 1,
        "skip": 1,
        "sharpness": 1,
        "expression": 1,
        "composition": 0,
        "personal meaning": 0,
    }


def test_withdrawal_removes_all_pairs_and_implicit_actions_supply_no_labels() -> None:
    rows = [
        Response(1, 1, 1, "opt_in", "preference", "A", "expression"),
        Response(1, 1, 1, "opt_in", "preference", "B"),
        Response(1, 2, 1, "withdrawn", "preference", "B"),
        Response(2, 1, 1, "declined", "preference", "B"),
        Response(3, 1, 1, "unknown", "preference", "A"),
        Response(4, 1, 1, "opt_in", "keep", "A"),
        Response(4, 2, 1, "opt_in", "exclude", "B"),
        Response(4, 3, 1, "opt_in", "drop", "B"),
    ]
    assert summarize(rows) == summarize([])
    assert not any(summarize(rows).values())


@pytest.mark.parametrize(("choice", "reason"), [("B", "sharpness"), ("A", None)])
def test_conflicting_revisions_fail_in_either_order(choice: str, reason: str | None) -> None:
    first = Response(1, 1, 1, "opt_in", "preference", "A", "sharpness")
    conflict = first._replace(choice=choice, reason=reason)
    for rows in ([first, conflict], [conflict, first]):
        with pytest.raises(
            ValueError, match=r"^Conflicting responses for one preference revision$"
        ):
            summarize(rows)


def test_identical_retries_and_retention_actions_do_not_change_a_vote() -> None:
    vote = Response(1, 1, 1, "opt_in", "preference", "A", "expression")
    keep = vote._replace(signal="keep", choice="B")
    assert summarize([vote, vote, keep]) == summarize([vote])


def test_later_skip_replaces_earlier_vote_and_reasons_are_allowlisted() -> None:
    latest = Response(1, 1, 2, "opt_in", "preference", "skip", "personal meaning")
    rows = [
        latest,
        Response(1, 1, 1, "opt_in", "preference", "A", "composition"),
        latest,
        Response(2, 1, 1, "opt_in", "preference", "B", "unknown free text"),
    ]
    counts = summarize(rows)
    nonzero = {key: value for key, value in counts.items() if value}
    assert nonzero == {"skip": 1, "B": 1, "decisive": 1}
    assert "unknown free text" not in counts


def test_probe_refuses_external_inputs(tmp_path: Path) -> None:
    script = Path(__file__).resolve().parents[1] / "research/experiments/preference_probe.py"
    result = subprocess.run(
        [sys.executable, str(script), "synthetic.csv"], cwd=tmp_path, capture_output=True
    )
    assert result.returncode != 0
    assert result.stdout == b""
    assert b"accepts no arguments" in result.stderr
    assert b"synthetic.csv" not in result.stderr
    assert not list(tmp_path.iterdir())
