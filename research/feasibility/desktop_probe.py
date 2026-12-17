"""M0 synthetic desktop checks for folder access, exact matches and verified export."""

import struct
import sys
import zlib
from collections import defaultdict
from pathlib import Path
from tempfile import mkdtemp


def _chunk(kind: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def _png(rgb: bytes, label: bytes) -> bytes:
    """Encode a one-pixel RGB image with a synthetic embedded description."""
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + _chunk(b"tEXt", b"Description\0" + label)
        + _chunk(b"IDAT", zlib.compress(b"\0" + rgb))
        + _chunk(b"IEND", b"")
    )


def create_fixture(root: Path) -> None:
    """Create two new synthetic folders. Never reuse an existing source."""
    a, b = root / "A", root / "B"
    a.mkdir()
    b.mkdir()
    red = _png(b"\xff\0\0", b"red")
    blue = _png(b"\0\0\xff", b"blue")
    for path, data in (
        (a / "frame.png", red),
        (b / "frame.png", blue),
        (b / "copy.png", red),
    ):
        with path.open("xb") as stream:
            stream.write(data)


def inventory(root: Path) -> dict[Path, bytes]:
    """Snapshot only the tiny generated fixture. This deliberately keeps all bytes in memory."""
    items = {}
    for folder in (root / "A", root / "B"):
        if folder.is_symlink() or folder.is_junction():
            raise ValueError("Unexpected source link")
        for path in sorted(folder.iterdir()):
            if path.is_symlink() or path.is_junction() or not path.is_file():
                raise ValueError("Unexpected source entry")
            items[path] = path.read_bytes()
    return items


def exact_groups(items: dict[Path, bytes]) -> list[set[Path]]:
    """Group identical bytes across both sources without using names or dates."""
    groups = defaultdict(set)
    for path, contents in items.items():
        groups[contents].add(path)
    return [paths for paths in groups.values() if len(paths) > 1]


def export(root: Path, before: dict[Path, bytes], excluded: set[Path]) -> dict[Path, Path]:
    """Copy the selected originals into a new sibling folder and verify both sides."""
    if not excluded.issubset(before) or inventory(root) != before:
        raise ValueError("Invalid selection or stale input")
    destination = root / "output"
    destination.mkdir()
    copies = {}
    for source in sorted(before.keys() - excluded):
        target = destination / source.name
        suffix = 2
        while target in copies.values():
            target = destination / f"{source.stem}-{suffix}{source.suffix}"
            suffix += 1
        with target.open("xb") as stream:
            stream.write(before[source])
        copies[source] = target
    if inventory(root) != before:
        raise ValueError("Source changed during export")
    if set(destination.iterdir()) != set(copies.values()) or any(
        target.read_bytes() != before[source] for source, target in copies.items()
    ):
        raise ValueError("Export verification failed")
    return copies


def main() -> int:
    """Run only synthetic data. Leave each fixture in its own ignored directory."""
    if len(sys.argv) != 1:
        print("Synthetic probe accepts no arguments.", file=sys.stderr)
        return 2
    try:
        cache = Path(__file__).resolve().parents[2] / ".cache"
        cache.mkdir(exist_ok=True)
        if cache.is_symlink() or cache.is_junction():
            raise ValueError("Unexpected cache link")
        root = Path(mkdtemp(prefix="desktop-probe-", dir=cache))
        create_fixture(root)
        before = inventory(root)
        duplicate = root / "B" / "copy.png"
        if len(before) != 3 or exact_groups(before) != [{root / "A" / "frame.png", duplicate}]:
            raise ValueError("Unexpected exact matches")
        # A scripted reviewer decision, independent of the grouping algorithm.
        copies = export(root, before, excluded={duplicate})
        if len(copies) != 2:
            raise ValueError("Unexpected export count")
    except (OSError, ValueError):
        print("Synthetic desktop probe failed. Export is unverified.", file=sys.stderr)
        return 1
    print("3 synthetic PNGs, 1 exact group, 1 explicit exclusion, 2 verified copies.")
    print("Source names and bytes unchanged. Embedded text preserved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
