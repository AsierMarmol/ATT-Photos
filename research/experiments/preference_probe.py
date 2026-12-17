"""D-11 / T19. Count simulated opt-in responses in memory, without training or ranking."""

import json
import sys
from collections.abc import Sequence
from typing import NamedTuple

import polars as pl


class Response(NamedTuple):
    """Synthetic session and pair numbers identify one editable research response."""

    session: int
    pair: int
    revision: int
    consent: str
    signal: str
    choice: str
    reason: str | None = None


SCHEMA = {
    "session": pl.UInt32,
    "pair": pl.UInt32,
    "revision": pl.UInt32,
    "consent": pl.String,
    "signal": pl.String,
    "choice": pl.String,
    "reason": pl.String,
}
CHOICES = ("A", "B", "tie", "neither", "skip")
REASONS = ("sharpness", "expression", "composition", "personal meaning")


def summarize(rows: Sequence[Response]) -> dict[str, int]:
    """Report one latest explicit answer per pair and reasons for decisive choices only."""
    # Withdrawal invalidates the entire research session, including earlier responses.
    consent = pl.col("consent").eq("opt_in").fill_null(False).all().over("session")
    responses = (
        pl.DataFrame(rows, schema=SCHEMA, orient="row")
        .filter(consent)
        .filter(pl.col("signal") == "preference")
        .unique()
    )
    # Exact retries have collapsed. A revision must identify one choice and reason.
    if responses.select("session", "pair", "revision").is_duplicated().any():
        raise ValueError("Conflicting responses for one preference revision")
    latest = responses.sort("revision").unique(["session", "pair"], keep="last")
    decisive = pl.col("choice").is_in(["A", "B"])
    return latest.select(
        *[(pl.col("choice") == label).sum().alias(label) for label in CHOICES],
        decisive.sum().alias("decisive"),
        *[(decisive & (pl.col("reason") == tag)).sum().alias(tag) for tag in REASONS],
    ).row(0, named=True)


SYNTHETIC = (
    Response(1, 1, 1, "opt_in", "preference", "A", "composition"),
    Response(1, 1, 2, "opt_in", "preference", "B", "sharpness"),
    Response(1, 2, 1, "opt_in", "preference", "tie"),
    Response(1, 3, 1, "opt_in", "preference", "neither"),
    Response(1, 4, 1, "opt_in", "preference", "skip"),
    Response(1, 5, 1, "opt_in", "keep", "A"),
    Response(2, 1, 1, "opt_in", "preference", "A", "expression"),
    Response(2, 2, 1, "opt_in", "preference", "B"),
    Response(3, 1, 1, "declined", "preference", "A"),
    Response(4, 1, 1, "opt_in", "preference", "A", "personal meaning"),
    Response(4, 2, 1, "withdrawn", "preference", "skip"),
)


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("This synthetic probe accepts no arguments.")
    print(json.dumps({"synthetic": summarize(SYNTHETIC)}, sort_keys=True))
