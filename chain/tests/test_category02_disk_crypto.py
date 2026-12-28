"""Environment fixtures; no host device or real key is used."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain.localcrypto import KeyProvider, _parameters
from skillchain.localdisk import create_mbr, inspect_mbr, read_blocks
from skillchain.localfiles import Workspace


def test_new_file_atomically_published_or_removed(tmp_path):
    with Workspace(tmp_path) as workspace:
        with pytest.raises(RuntimeError):
            with workspace.create_file("failed.bin") as output:
                output.write(b"incomplete")
                raise RuntimeError("fixture failure")
        assert not list(tmp_path.iterdir())
        with workspace.create_file("safe.bin") as output:
            output.write(b"completed")
        with pytest.raises(FileExistsError):
            with workspace.create_file("safe.bin") as output:
                output.write(b"replacement")
        with workspace.open_file("safe.bin") as source:
            assert source.read() == b"completed"
        assert len(list(tmp_path.iterdir())) == 1


def test_key_provider_uses_owner_only_disposable_files(tmp_path):
    with Workspace(tmp_path) as workspace:
        provider = KeyProvider(workspace)
        provider.create("fixture.key")
        provider.create("second.key")
        original = provider.read("fixture.key")
        assert len(original) == 32
        assert original != provider.read("second.key")
        assert (tmp_path / "fixture.key").stat().st_mode & 0o777 == 0o600
        with pytest.raises(FileExistsError):
            provider.create("fixture.key")
        assert provider.read("fixture.key") == original
        (tmp_path / "fixture.key").chmod(0o644)
        with pytest.raises(ValueError, match="owner-only"):
            provider.read("fixture.key")
        (tmp_path / "link.key").symlink_to(tmp_path / "second.key")
        with pytest.raises(ValueError):
            provider.read("link.key")


def test_chunk_params_bind_size_and_order():
    key = b"\x00" * 32
    prefix = b"\x01" * 16
    first = _parameters(key, prefix, 9000, 0, 2)
    second = _parameters(key, prefix, 9000, 1, 2)
    assert first["key_base64"] == second["key_base64"]
    assert first["nonce_base64"] != second["nonce_base64"]
    assert first["aad_base64"] != second["aad_base64"]
    assert first["aad_base64"] != _parameters(key, prefix, 8999, 0, 2)["aad_base64"]


def test_mbr_create_inspect_independent_sector_bytes(tmp_path):
    parts = [{"type": 0x83, "start": 1, "length": 3, "bootable": True},
             {"type": 0x07, "start": 4, "length": 2, "bootable": False}]
    with Workspace(tmp_path) as workspace:
        expected = {"disk_sectors": 10, "sector_bytes": 512, "partitions": parts}
        assert create_mbr(workspace, "fixture.img", 10, parts) == expected
        assert inspect_mbr(workspace, "fixture.img") == expected
        data = read_blocks(workspace, "fixture.img", 446, 66)
        raw = bytes.fromhex(data["data_hex"])
        assert raw[:16] == bytes.fromhex("80feffff83feffff0100000003000000")
        assert raw[16:32] == bytes.fromhex("00feffff07feffff0400000002000000")
        assert raw[32:64] == bytes(32)
        assert raw[64:] == b"\x55\xaa"
        assert (tmp_path / "fixture.img").stat().st_size == 5120
        assert read_blocks(workspace, "fixture.img", 512, 4)["data_hex"] == "00000000"
        with pytest.raises(FileExistsError):
            create_mbr(workspace, "fixture.img", 20, [])
        with pytest.raises(ValueError):
            read_blocks(workspace, "fixture.img", 5120, 1)


@pytest.mark.parametrize("parts", [
    [{"type": 0x83, "start": 0, "length": 2, "bootable": False}],
    [{"type": 0x83, "start": 1, "length": 10, "bootable": False}],
    [{"type": 0xee, "start": 1, "length": 1, "bootable": False}],
    [{"type": 0x83, "start": 1, "length": 2, "bootable": False},
     {"type": 0x83, "start": 2, "length": 1, "bootable": False}],
])
def test_mbr_invalid_layout_never_creates_image(tmp_path, parts):
    with Workspace(tmp_path) as workspace:
        with pytest.raises(ValueError):
            create_mbr(workspace, "invalid.img", 10, parts)
    assert not list(tmp_path.iterdir())


def test_disk_refuses_special_file_symlink_and_invalid_signature(tmp_path):
    (tmp_path / "invalid.img").write_bytes(bytes(512))
    os.mkfifo(tmp_path / "pipe")
    (tmp_path / "alias").symlink_to(tmp_path / "invalid.img")
    with Workspace(tmp_path) as workspace:
        with pytest.raises(ValueError, match="signature"):
            inspect_mbr(workspace, "invalid.img")
        for name in ("pipe", "alias"):
            with pytest.raises(ValueError):
                read_blocks(workspace, name, 0, 4)
        with pytest.raises(ValueError):
            read_blocks(workspace, "../invalid.img", 0, 4)


def test_disk_cli_output(tmp_path):
    (tmp_path / "fixture.img").write_bytes(b"abcdef")
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
    result = subprocess.run([sys.executable, "-m", "skillchain.localdisk", "--root", str(tmp_path), "disk-block-read"],
                            input='{"image":"fixture.img","offset":1,"length":3}', text=True,
                            capture_output=True, env=env, check=True)
    assert json.loads(result.stdout) == {"ok": True, "result": {"offset": 1, "length": 3, "data_hex": "626364"}}
