"""Category 02 disk-image environment adapter, outside the Skill Runner.

Operations accept regular files within an explicitly granted workspace. They can
read a bounded byte range, inspect an MBR, and create a new sparse MBR disk image.
"""
import argparse
import json
import os
import struct
import sys
from pathlib import Path

from .localfiles import Workspace

SECTOR_BYTES = 512
MAX_SECTORS = 1_000_000_000
MAX_RANGE = 4096  # archive-recover input contract
_ENTRY = struct.Struct("<B3sB3sII")
_SIGNATURE = b"\x55\xaa"
_UNUSED_CHS = b"\xfe\xff\xff"
_UNSUPPORTED_TYPES = {0, 0x05, 0x0f, 0x85, 0xee}  # extended or protective GPT


def _integer(value, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError("invalid disk integer")
    return value


def read_blocks(workspace, image, offset, length):
    """Read an exact bounded byte range from a regular disk image."""
    _integer(offset, 0, (1 << 63) - 1)
    _integer(length, 1, MAX_RANGE)
    with workspace.open_file(image) as source:
        if offset + length > os.fstat(source.fileno()).st_size:
            raise ValueError("disk range extends past end of image")
        source.seek(offset)
        data = source.read(length)
        if len(data) != length:
            raise ValueError("incomplete disk range")
    return {"offset": offset, "length": length, "data_hex": data.hex()}


def _layout(disk_sectors, partitions):
    """Validate the constraints of four non-extended primary MBR partitions."""
    _integer(disk_sectors, 1, MAX_SECTORS)
    if not isinstance(partitions, list) or len(partitions) > 4:
        raise ValueError("MBR supports at most four primary partitions")
    ranges = []
    for entry in partitions:
        if not isinstance(entry, dict) or set(entry) != {"type", "start", "length", "bootable"}:
            raise ValueError("invalid partition entry")
        kind = _integer(entry["type"], 1, 255)
        start = _integer(entry["start"], 1, disk_sectors - 1)
        length = _integer(entry["length"], 1, disk_sectors - start)
        if kind in _UNSUPPORTED_TYPES or type(entry["bootable"]) is not bool:
            raise ValueError("unsupported partition entry")
        ranges.append((start, start + length))
    ordered = sorted(ranges)
    if any(right[0] < left[1] for left, right in zip(ordered, ordered[1:])):
        raise ValueError("overlapping partitions")
    return {"disk_sectors": disk_sectors, "sector_bytes": SECTOR_BYTES,
            "partitions": partitions}


def create_mbr(workspace, image, disk_sectors, partitions):
    """Create a new sparse regular image with a validated primary MBR table."""
    result = _layout(disk_sectors, partitions)
    mbr = bytearray(SECTOR_BYTES)
    for index, entry in enumerate(partitions):
        _ENTRY.pack_into(mbr, 446 + 16 * index, 0x80 if entry["bootable"] else 0,
                         _UNUSED_CHS, entry["type"], _UNUSED_CHS,
                         entry["start"], entry["length"])
    mbr[510:512] = _SIGNATURE
    with workspace.create_file(image) as output:
        output.write(mbr)
        output.truncate(disk_sectors * SECTOR_BYTES)
    return result


def inspect_mbr(workspace, image):
    """Read primary partition metadata from a regular 512-byte-sector image."""
    with workspace.open_file(image) as source:
        size = os.fstat(source.fileno()).st_size
        if size < SECTOR_BYTES or size % SECTOR_BYTES:
            raise ValueError("invalid disk image length")
        mbr = source.read(SECTOR_BYTES)
    if len(mbr) != SECTOR_BYTES or mbr[510:512] != _SIGNATURE:
        raise ValueError("invalid MBR signature")
    partitions = []
    for index in range(4):
        raw = mbr[446 + 16 * index:462 + 16 * index]
        if not any(raw):
            continue
        status, _, kind, _, start, length = _ENTRY.unpack(raw)
        if status not in (0, 0x80):
            raise ValueError("invalid MBR boot flag")
        partitions.append({"type": kind, "start": start, "length": length,
                           "bootable": status == 0x80})
    return _layout(size // SECTOR_BYTES, partitions)


def recover_zip(workspace, runner, image, offset, length, target_directory):
    """Recover CRC-valid stored ZIP entries from an explicit disk-image range."""
    from .localfiles import _parts
    from .sozlesme import jcs

    target = _parts(target_directory, directory=True)
    data = read_blocks(workspace, image, offset, length)
    digest = "1e80ce32b581682cbf3e165e3257952beb33b49af8397a0360c7665c328a3e1b"
    code, raw = runner.call("archive-recover", "0.1.0", digest, jcs({"zip_hex": data["data_hex"]}))
    if code != 0:
        raise ValueError("archive recovery skill rejected the range")
    body = json.loads(raw)
    if not body.get("ok"):
        raise ValueError("archive recovery skill rejected the range")
    files = []
    for entry in body["result"]["files"]:
        destination = "/".join(target + _parts(entry["name"]))
        content = bytes.fromhex(entry["data_hex"])
        with workspace.create_file(destination, parents=True) as output:
            output.write(content)
        files.append({"path": destination, "bytes": len(content)})
    return {"files": files}


def dispatch(workspace, operation, request):
    methods = {
        "disk-block-read": (read_blocks, {"image", "offset", "length"}),
        "disk-partition-create": (create_mbr, {"image", "disk_sectors", "partitions"}),
        "disk-partition-inspect": (inspect_mbr, {"image"}),
    }
    method, fields = methods[operation]
    if not isinstance(request, dict) or set(request) != fields:
        raise ValueError("invalid disk operation fields")
    return method(workspace, **request)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "catalog")
    parser.add_argument("--worker-python", default=sys.executable)
    parser.add_argument("operation", choices=["disk-block-read", "disk-partition-create", "disk-partition-inspect", "disk-recover-zip"])
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        with Workspace(args.root) as workspace:
            if args.operation == "disk-recover-zip":
                from .runner import Catalog, Environment, Runner, RunnerError
                if not isinstance(request, dict) or set(request) != {"image", "offset", "length", "target_directory"}:
                    raise ValueError("invalid disk recovery request")
                try:
                    with Runner(Catalog(args.catalog), Environment(args.worker_python)) as runner:
                        result = recover_zip(workspace, runner, **request)
                except RunnerError as exc:
                    raise ValueError("disk recovery runner unavailable") from exc
            else:
                result = dispatch(workspace, args.operation, request)
    except (ValueError, TypeError, OSError, KeyError) as exc:
        print(json.dumps({"ok": False, "error": type(exc).__name__}, sort_keys=True))
        return 2
    print(json.dumps({"ok": True, "result": result}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
