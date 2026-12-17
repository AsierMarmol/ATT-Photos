"""Exercise the native development tools on synthetic, in-memory data."""

from datetime import UTC, datetime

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
