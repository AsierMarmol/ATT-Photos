"""Verify the synthetic desktop experiment using only isolated pytest directories."""

import struct
import sys
import zlib
from pathlib import Path

import pytest

from research.feasibility import desktop_probe as probe


@pytest.fixture
def snapshot(tmp_path: Path) -> dict[Path, bytes]:
    probe.create_fixture(tmp_path)
    return probe.inventory(tmp_path)


def test_exact_groups_and_verified_selection(tmp_path: Path, snapshot: dict[Path, bytes]) -> None:
    red = tmp_path / "A" / "frame.png"
    blue = tmp_path / "B" / "frame.png"
    renamed = tmp_path / "B" / "copy.png"
    assert set(snapshot) == {red, blue, renamed}
    assert probe.exact_groups(snapshot) == [{red, renamed}]
    copies = probe.export(tmp_path, snapshot, excluded={renamed})
    assert set(copies) == {red, blue}
    assert {p.name for p in copies.values()} == {"frame.png", "frame-2.png"}
    for source, target in copies.items():
        assert target.parent == tmp_path / "output"
        data = target.read_bytes()
        assert data == snapshot[source]
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        offset = 8
        chunks = {}
        while offset < len(data):
            size, kind = struct.unpack_from(">I4s", data, offset)
            end = offset + 8 + size
            chunks[kind] = data[offset + 8 : end]
            assert zlib.crc32(kind + chunks[kind]) == struct.unpack_from(">I", data, end)[0]
            offset = end + 4
        assert list(chunks) == [b"IHDR", b"tEXt", b"IDAT", b"IEND"]
        assert chunks[b"tEXt"] == b"Description\0" + (b"red" if source == red else b"blue")
        assert zlib.decompress(chunks[b"IDAT"]) == (
            b"\0\xff\0\0" if source == red else b"\0\0\0\xff"
        )
    assert probe.inventory(tmp_path) == snapshot


def test_no_implicit_exclusions(tmp_path: Path, snapshot: dict[Path, bytes]) -> None:
    copies = probe.export(tmp_path, snapshot, excluded=set())
    assert set(copies) == set(snapshot)
    assert len(set(copies.values())) == 3


def test_reject_stale_snapshot_before_writing(tmp_path: Path, snapshot: dict[Path, bytes]) -> None:
    stale = {**snapshot, tmp_path / "B" / "frame.png": b"previous bytes"}
    with pytest.raises(ValueError, match="stale input"):
        probe.export(tmp_path, stale, excluded=set())
    assert not (tmp_path / "output").exists()
    assert probe.inventory(tmp_path) == snapshot


def test_refuse_destination_reuse(tmp_path: Path, snapshot: dict[Path, bytes]) -> None:
    destination = tmp_path / "output"
    destination.mkdir()
    sentinel = destination / "frame.png"
    sentinel.write_bytes(b"existing")
    with pytest.raises(FileExistsError):
        probe.export(tmp_path, snapshot, excluded=set())
    assert list(destination.iterdir()) == [sentinel]
    assert sentinel.read_bytes() == b"existing"
    assert probe.inventory(tmp_path) == snapshot


def test_detect_incorrect_copy(
    tmp_path: Path, snapshot: dict[Path, bytes], monkeypatch: pytest.MonkeyPatch
) -> None:
    read = Path.read_bytes

    def simulate_damage(path: Path) -> bytes:
        return b"corrupted" if path.parent == tmp_path / "output" else read(path)

    monkeypatch.setattr(Path, "read_bytes", simulate_damage)
    with pytest.raises(ValueError, match="verification failed"):
        probe.export(tmp_path, snapshot, excluded=set())
    assert probe.inventory(tmp_path) == snapshot


def test_reject_cli_paths(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", ["desktop_probe.py", "forbidden-input"])
    assert probe.main() == 2
    assert "forbidden-input" not in capsys.readouterr().err
