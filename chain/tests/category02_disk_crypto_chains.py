"""Real isolated Runner acceptance for Category 02 encryption and disk images."""
import base64
import io
import json
from pathlib import Path
import sys
import tempfile
import zipfile

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))
from skillchain.localcrypto import KeyProvider, decrypt_file, encrypt_file
from skillchain.localdisk import create_mbr, inspect_mbr, recover_zip
from skillchain.localfiles import Workspace
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs


def encryption(workspace, runner, root):
    data = bytes(range(256)) * 40  # two authenticated chunks
    (root / "source.bin").write_bytes(data)
    provider = KeyProvider(workspace)
    provider.create("fixture.key")
    provider.create("other.key")
    for target in ("encrypted.json", "second.json"):
        assert encrypt_file(workspace, runner, "source.bin", target, "fixture.key") == {"bytes": 10240, "chunks": 2}
    first = json.loads((root / "encrypted.json").read_bytes())
    second = json.loads((root / "second.json").read_bytes())
    assert first["nonce_prefix"] != second["nonce_prefix"]
    assert first["chunks"] != second["chunks"]
    assert decrypt_file(workspace, runner, "encrypted.json", "restored.bin", "fixture.key") == {"bytes": 10240, "chunks": 2}
    assert (root / "restored.bin").read_bytes() == data

    # A change in the encrypted second chunk must leave no partial plaintext.
    changed = bytearray(base64.b64decode(first["chunks"][1]))
    changed[-1] ^= 1
    first["chunks"][1] = base64.b64encode(changed).decode("ascii")
    (root / "tampered.json").write_bytes(jcs(first))
    for source, key in (("tampered.json", "fixture.key"), ("encrypted.json", "other.key")):
        try:
            decrypt_file(workspace, runner, source, "rejected.bin", key)
        except ValueError:
            pass
        else:
            raise AssertionError("authentication failure was not rejected")
        assert not (root / "rejected.bin").exists()
    assert not list(root.glob(".skillpack-*"))

    (root / "empty.bin").write_bytes(b"")
    assert encrypt_file(workspace, runner, "empty.bin", "empty.json", "fixture.key") == {"bytes": 0, "chunks": 1}
    assert decrypt_file(workspace, runner, "empty.json", "empty-restored.bin", "fixture.key") == {"bytes": 0, "chunks": 1}
    assert (root / "empty-restored.bin").read_bytes() == b""


def disk(workspace, runner, root):
    partitions = [{"type": 0x83, "start": 1, "length": 3, "bootable": False},
                  {"type": 0x07, "start": 4, "length": 2, "bootable": False}]
    request = {"disk_sectors": 10, "partitions": [{"start": entry["start"], "length": entry["length"]}
                                                   for entry in partitions]}
    digest = "d63718bea17430bff0fea10f16d5d5f17817aca1d566e1a233abe9ab48015156"
    code, raw = runner.call("partition-layout-validate", "0.1.0", digest, jcs(request))
    assert code == 0 and json.loads(raw)["result"] == {"used_sectors": 5, "free_sectors": 5}
    result = create_mbr(workspace, "disk.img", 10, partitions)
    assert inspect_mbr(workspace, "disk.img") == result
    assert (root / "disk.img").stat().st_size == 5120

    # Write only an artificial regular disk image containing an incomplete ZIP
    # without the central directory. The deterministic carver recovers the
    # complete local entries and validates their CRCs.
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_STORED) as archive:
        archive.writestr(zipfile.ZipInfo("nested/recovered.txt", (2020, 1, 1, 0, 0, 0)), b"recover fixture")
        archive.writestr(zipfile.ZipInfo("other.bin", (2020, 1, 1, 0, 0, 0)), b"\x00\xff")
    full = buffer.getvalue()
    local_entries = full[:full.index(b"PK\x01\x02")]
    with workspace.create_file("recovery.img") as output:
        output.write(bytes(512))
        output.write(local_entries)
    result = recover_zip(workspace, runner, "recovery.img", 512, len(local_entries), "restored")
    assert result == {"files": [{"path": "restored/nested/recovered.txt", "bytes": 15},
                                {"path": "restored/other.bin", "bytes": 2}]}
    assert (root / "restored/nested/recovered.txt").read_bytes() == b"recover fixture"
    assert (root / "restored/other.bin").read_bytes() == b"\x00\xff"


def main():
    with tempfile.TemporaryDirectory(prefix="skillpack-category02-disk-crypto-") as temporary:
        with Workspace(temporary) as workspace, Runner(Catalog(CHAIN / "catalog"), Environment(sys.executable)) as runner:
            root = Path(temporary)
            encryption(workspace, runner, root)
            disk(workspace, runner, root)
    print("Category 02: authenticated file encryption/decryption, wrong key and tamper rejection, MBR and ZIP recovery chains PASS")


if __name__ == "__main__":
    main()
