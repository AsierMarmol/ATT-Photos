"""Summarize the last fetched dev history without changing any branch, file or remote."""

import argparse
import posixpath
import re
import subprocess
from pathlib import Path, PureWindowsPath
from textwrap import shorten

ROOT = Path(__file__).resolve().parents[1]


def git(*args: str) -> str:
    """Read Git without refreshing the index. Preserve NUL-separated paths."""
    return subprocess.check_output(
        ["git", "--no-optional-locks", *args], cwd=ROOT, encoding="utf-8", errors="replace"
    ).rstrip("\n")


def recent_entries(markdown: str) -> list[str]:
    """Show at most three work items. Open the full entry for details."""
    items = re.split(r"(?m)^### ", markdown)[1:4]
    return [shorten(item.split("\n## ")[0], width=220, placeholder="...") for item in items]


def overlaps(incoming: set[str], local: set[str], planned: list[str]) -> list[str]:
    """Flag possible collisions on case-insensitive desktops and retain Git's spelling."""
    prefixes = set()
    for path in planned:
        relative = posixpath.normpath(path.replace("\\", "/"))
        if (
            not path
            or PureWindowsPath(path).anchor
            or relative == ".."
            or relative.startswith("../")
        ):
            raise ValueError(f"Expected a repository-relative path, got {path!r}")
        prefixes.add(relative.casefold())
    if "." in prefixes:
        return sorted(incoming)
    local_paths = {path.casefold() for path in local}
    matches = []
    for path in incoming:
        key = path.casefold()
        if key in local_paths or any(key == p or key.startswith(p + "/") for p in prefixes):
            matches.append(path)
    return sorted(matches)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", help="Last reviewed dev commit, useful after pulling")
    parser.add_argument("paths", nargs="*", help="Planned paths relative to the repository root")
    args = parser.parse_args(argv)
    tip = "origin/dev"
    if not git("branch", "-r", "--list", tip):
        tip = "dev" if git("branch", "--list", "dev") else "HEAD"
    reviewed = args.since if args.since is not None else "HEAD"
    try:
        start = git("rev-parse", "--verify", "--end-of-options", reviewed + "^{commit}")
        base = git("merge-base", start, tip)
    except subprocess.CalledProcessError:
        parser.error(f"Cannot compare {reviewed} with {tip}. Verify the commit and local history.")
    if args.since is not None and start != base:
        parser.error(
            f"The reviewed commit is not an ancestor of {tip}. History diverged or rewound. "
            f"Inspect both sides with git log --left-right --oneline {start}...{tip}."
        )
    revision = git("rev-parse", "--short", tip)
    print(
        f"Local references only | {git('branch', '--show-current') or 'detached'} | {tip} {revision}"
    )
    incoming = set(git("diff", "--no-renames", "--name-only", "-z", base, tip).split("\0")) - {""}
    ancestor = git("merge-base", "HEAD", tip)
    local = set(git("diff", "--no-renames", "--name-only", "-z", ancestor).split("\0"))
    local.update(git("ls-files", "-z", "--others", "--exclude-standard").split("\0"))
    try:
        affected = overlaps(incoming, local, args.paths)
    except ValueError as error:
        parser.error(str(error))
    print(f"{len(incoming)} changed upstream paths | {len(affected)} overlaps")
    for path in affected[:6]:
        print("Inspect", shorten(path, width=120))
    if len(affected) > 6:
        print("More overlaps exist. Inspect the complete diff before editing.")
    scope = f"{base}..{tip}" if base != git("rev-parse", tip) else tip
    print("Recent changes" if scope == tip else "Incoming changes")
    for commit in git("log", "--first-parent", "-5", "--format=%h %s", scope).splitlines():
        print("-", shorten(commit, width=140))
    if git("ls-tree", "--name-only", tip, "--", "CHANGELOG.md"):
        print("Latest shared work items")
        for entry in recent_entries(git("show", f"{tip}:CHANGELOG.md")):
            print("-", entry)
    elif (ROOT / "CHANGELOG.md").is_file():
        print("Local work items only. No shared log at this revision.")
        for entry in recent_entries((ROOT / "CHANGELOG.md").read_text(encoding="utf-8")):
            print("-", entry)


if __name__ == "__main__":
    main()
