"""Verify new CHANGELOG.md work items against the local PR base without modifying Git."""

import argparse
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK = r"(?:B|D-|N?FR-|R-|TR-|T|S-?|#)\d+"
HEADING = re.compile(rf"(\d{{4}}-\d\d-\d\d) \| {TASK}(?: / {TASK})* - \S.*")


def base_log(base: str) -> str:
    """Only a confirmed absence of the file counts as an empty initial log."""

    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "--no-optional-locks", *args], cwd=ROOT, encoding="utf-8"
        ).strip()

    commit = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}")
    if not git("ls-tree", "--name-only", commit, "--", "CHANGELOG.md"):
        return ""
    return git("show", f"{commit}:CHANGELOG.md")


def entries(text: str) -> list[tuple[str, str]]:
    """Extract work items without including the following release heading or preamble."""
    items = []
    for block in re.split(r"(?m)^### ", text)[1:]:
        title, _, body = block.partition("\n")
        items.append((title.strip(), " ".join(body.split("\n## ", 1)[0].split())))
    return items


def validate(previous: str, current: str) -> None:
    """Check structure and novelty. Reviewers assess the evidence and relevance."""
    before, after = entries(previous), entries(current)
    added = len(after) - len(before)
    headings = [title for title, _ in after]
    if added < 1 or after[added:] != before:
        raise ValueError("Prepend a new work item and preserve earlier entries in order.")
    if len(set(headings)) != len(headings):
        raise ValueError("Give each work item a distinct heading.")
    seen = {body for _, body in before}
    for heading, body in after[:added]:
        match = HEADING.fullmatch(heading)
        if not match:
            raise ValueError("Use a heading like '### YYYY-MM-DD | B02 - Short title'.")
        date.fromisoformat(match[1])
        summary, _, evidence = body.partition("**Checks**")
        checks, _, action = evidence.partition("**Next**")
        if not all(part.strip() for part in (summary, checks, action)):
            raise ValueError("Include the outcome and reason, **Checks** and **Next**.")
        if body in seen:
            raise ValueError("Describe this work item instead of copying another entry.")
        seen.add(body)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="Local base ref or pull request base SHA")
    args = parser.parse_args()
    try:
        validate(base_log(args.base), (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(f"{error} See docs/desktop.md for the change log format.")
    print("New change log entries verified.")


if __name__ == "__main__":
    main()
