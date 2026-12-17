"""Exercise the native development tools without using personal data."""

import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import polars as pl
from polars.testing import assert_frame_equal


def test_native_polars_timestamps_and_join() -> None:
    """Keep unknown timestamps and source IDs through a typed join and aggregation."""
    before = datetime(2026, 1, 1, 12, 0, 59, tzinfo=UTC)
    boundary = datetime(2026, 1, 1, 12, 1, tzinfo=UTC)
    inventory = pl.DataFrame(
        {
            "id": [3, 1, 2, 4],
            "captured": [None, before, boundary, boundary],
        },
        schema={"id": pl.Int64, "captured": pl.Datetime("us", "UTC")},
    )
    sources = pl.DataFrame({"id": [1, 2, 3, 4], "source": ["A", "A", "B", "A"]})

    # One minute is a test input only. This does not select a matching window.
    actual = (
        inventory.lazy()
        .join(sources.lazy(), on="id", how="left")
        .group_by("source", pl.col("captured").dt.truncate("1m").alias("minute"))
        .agg(pl.len().alias("count"))
        .sort("source", "minute")
        .collect()
    )
    expected = pl.DataFrame(
        {
            "source": ["A", "A", "B"],
            "minute": [before.replace(second=0), boundary, None],
            "count": [1, 2, 1],
        },
        schema={"source": pl.String, "minute": pl.Datetime("us", "UTC"), "count": pl.UInt32},
    )
    assert_frame_equal(actual, expected)


def test_repository_check_ignores_personal_git_rules(tmp_path: Path) -> None:
    """A teammate's global ignore file can hide files that the project tracks."""
    personal_rules = tmp_path / "global-ignore"
    personal_rules.write_text(".python-version\n", encoding="utf-8")
    root = Path(__file__).resolve().parents[1]
    subprocess.run(
        [sys.executable, "scripts/check_repository.py"],
        cwd=root,
        env={
            **os.environ,
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "core.excludesFile",
            "GIT_CONFIG_VALUE_0": personal_rules.as_posix(),
        },
        check=True,
    )
