"""Explicit scoped file I/O around pinned Category 02 format SkillPacks."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import sys

from .localfiles import Workspace, _parts
from .runner import Catalog, Environment, Runner, RunnerError
from .sozlesme import jcs

_PINS = {
    "file-type-detect": "b2a8d951af8b440f6404ca4025e535b2f863a93aac6e19d719dec22e12ede1c5",
    "file-duplicates-find": "712e02e52ffbbba5911ebd46d8554c07401491f34487fe700a414be76b0337b9",
    "text-encoding-convert": "c778524574bb27e82719095f98d54345ae6f817d9d1f67405a52225c83de46e1",
    "zip-arsivi-olustur": "e1b31d0765ee463ec035bc0f3d7795ba2be433f4af6789a623cc8ac3be889be7",
    "zip-arsivi-ac": "f6d6d2e45bcefd94b2cd8d10863c8d9413897a5d8a6ab1eb8690a00f5ee38551",
    "tar-arsivi-olustur": "2205abd336dbd9935ae4931b2e875160f75e5938cabcf13f70470ffd5d552e89",
    "tar-arsivi-ac": "d2f494ca3a3cd8ffe72c0198b85c75bd7c7225e1e6297d4f5f440fc01f912f79",
    "gz-sikistir-ac": "2bc5e5463e1f8dd9e07bfb6297cda7e1038f49390ad3410eb4ff62769d7073c0",
    "bz2-sikistir-ac": "16f966dd0910979c267466d5090405ce51b2c1dff909c3b5dfd772592b8a3feb",
    "xz-sikistir-ac": "c576ecca8619ad6743c61d902df213cec660a00eb04d2fec2c2436610edbf10e",
    "image-format-convert": "06c2c91bab1b2d1e37e7a36a626545d339eb53ef2dd084895244779b062e5264",
    "docx-to-html": "eba275e3997ee69e8946ebd5c9c43a1c189220537cd147f2a4e5e681130186e8",
    "arsiv-parcala": "da3749f9f7d45e31fa1cdf2262694a75203cb5cd222f8568aa842a01dc14dafe",
    "arsiv-parca-birlestir": "db069e9803129f1c05e66137f51c2d4637dd2e75285f73d68ed61a4455c795e5",
}


def _call(runner, name, request):
    raw = jcs(request)
    if len(raw) > 65536:
        raise ValueError("format request exceeds skill input limit")
    code, response = runner.call(name, "0.1.0", _PINS[name], raw)
    result = json.loads(response)
    if code != 0 or not result.get("ok"):
        raise ValueError(f"format skill {name} failed with {result.get('error', {}).get('code', 'unknown')}")
    return result["result"]


def _encode(data):
    return base64.b64encode(data).decode("ascii")


def _decode(data):
    return base64.b64decode(data, validate=True)


def _read(workspace, source, limit):
    with workspace.open_file(source) as stream:
        if os.fstat(stream.fileno()).st_size > limit:
            raise ValueError("file exceeds format input limit")
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("file exceeds format input limit")
    return data


def _write(workspace, target, data, *, parents=False):
    with workspace.create_file(target, parents=parents) as output:
        output.write(data)
    return {"bytes": len(data)}


def _join(directory, name):
    return "/".join(_parts(directory, directory=True) + _parts(name))


def classify(workspace, runner, directory):
    """Classify file magic and identical content in one explicitly selected tree."""
    names = workspace.search(directory, "*")["paths"]
    entries = []
    for name in names:
        if len(name) > 128:
            raise ValueError("duplicate-detection path exceeds skill limit")
        with workspace.open_file(_join(directory, name)) as stream:
            header = stream.read(64)
            stream.seek(0)
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        kind = _call(runner, "file-type-detect", {"header_hex": header.hex()})["type"]
        entries.append({"path": name, "sha256": digest, "type": kind})
    duplicate_input = {"files": [{"path": row["path"], "sha256": row["sha256"]} for row in entries]}
    groups = _call(runner, "file-duplicates-find", duplicate_input)["groups"]
    return {"files": entries, "duplicates": groups}


def convert_text(workspace, runner, source, target, source_encoding, target_encoding, newline):
    data = _read(workspace, source, 4096)
    result = _call(runner, "text-encoding-convert", {"data_hex": data.hex(), "source_encoding": source_encoding,
                                                       "target_encoding": target_encoding, "newline": newline})
    return _write(workspace, target, bytes.fromhex(result["data_hex"]))


def convert_rgb(workspace, runner, source, target, width, height, format):
    data = _read(workspace, source, 3072)
    result = _call(runner, "image-format-convert", {"width": width, "height": height,
                                                      "rgb_hex": data.hex(), "format": format})
    return _write(workspace, target, bytes.fromhex(result["image_hex"]))


def convert_docx(workspace, runner, source, target):
    data = _read(workspace, source, 48 * 1024)
    result = _call(runner, "zip-arsivi-ac", {"archive_base64": _encode(data)})
    documents = [entry for entry in result["files"] if entry["name"] == "word/document.xml"]
    if len(documents) != 1:
        raise ValueError("DOCX document.xml missing or repeated")
    xml = _decode(documents[0]["content_base64"]).decode("utf-8")
    converted = _call(runner, "docx-to-html", {"document_xml": xml})
    return _write(workspace, target, converted["html"].encode("utf-8"))


def archive_create(workspace, runner, directory, paths, target, format):
    if format not in {"zip", "tar"} or not isinstance(paths, list) or not 1 <= len(paths) <= 1000:
        raise ValueError("invalid archive request")
    if any(not isinstance(path, str) for path in paths) or len(set(paths)) != len(paths):
        raise ValueError("invalid or duplicate archive path")
    files = []
    total = 0
    for name in paths:
        data = _read(workspace, _join(directory, name), 32 * 1024 - total)
        total += len(data)
        files.append({"name": name, "content_base64": _encode(data)})
    result = _call(runner, f"{format}-arsivi-olustur", {"files": files})
    if len(jcs(result)) > 65536:
        raise ValueError("created archive exceeds extract input limit")
    return _write(workspace, target, _decode(result["archive_base64"]))


def archive_extract(workspace, runner, source, target_directory, format):
    if format not in {"zip", "tar"}:
        raise ValueError("invalid archive format")
    raw = _read(workspace, source, 48 * 1024)
    result = _call(runner, f"{format}-arsivi-ac", {"archive_base64": _encode(raw)})
    files = []
    for entry in result["files"]:
        path = _join(target_directory, entry["name"])
        data = _decode(entry["content_base64"])
        _write(workspace, path, data, parents=True)
        files.append({"path": path, "bytes": len(data)})
    return {"files": files}


def compress(workspace, runner, source, target, format, mode):
    if format not in {"gz", "bz2", "xz"} or mode not in {"compress", "decompress"}:
        raise ValueError("invalid compression format or mode")
    raw = _read(workspace, source, 32 * 1024 if mode == "compress" else 48 * 1024)
    result = _call(runner, f"{format}-sikistir-ac", {"mode": mode, "data_base64": _encode(raw)})
    return _write(workspace, target, _decode(result["data_base64"]))


def split_archive(workspace, runner, source, target_directory, part_size):
    raw = _read(workspace, source, 32 * 1024)
    result = _call(runner, "arsiv-parcala", {"content_base64": _encode(raw), "part_size": part_size})
    paths = []
    for index, part in enumerate(result["parts"], 1):
        path = _join(target_directory, f"part-{index:04d}")
        _write(workspace, path, _decode(part), parents=True)
        paths.append(path)
    return {"paths": paths}


def join_archive(workspace, runner, paths, target):
    if not isinstance(paths, list) or not 1 <= len(paths) <= 1000 or any(not isinstance(path, str) for path in paths):
        raise ValueError("invalid archive part request")
    parts = []
    total = 0
    for path in paths:
        raw = _read(workspace, path, 32 * 1024 - total)
        total += len(raw)
        parts.append(_encode(raw))
    result = _call(runner, "arsiv-parca-birlestir", {"parts": parts})
    return _write(workspace, target, _decode(result["content_base64"]))


_OPERATIONS = {
    "classify": (classify, {"directory"}),
    "convert-text": (convert_text, {"source", "target", "source_encoding", "target_encoding", "newline"}),
    "convert-rgb": (convert_rgb, {"source", "target", "width", "height", "format"}),
    "convert-docx": (convert_docx, {"source", "target"}),
    "archive-create": (archive_create, {"directory", "paths", "target", "format"}),
    "archive-extract": (archive_extract, {"source", "target_directory", "format"}),
    "compress": (compress, {"source", "target", "format", "mode"}),
    "archive-split": (split_archive, {"source", "target_directory", "part_size"}),
    "archive-join": (join_archive, {"paths", "target"}),
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "catalog")
    parser.add_argument("--worker-python", default=sys.executable)
    parser.add_argument("operation", choices=sorted(_OPERATIONS))
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        method, fields = _OPERATIONS[args.operation]
        if not isinstance(request, dict) or set(request) != fields:
            raise ValueError("invalid format request fields")
        with Workspace(args.root) as workspace, Runner(Catalog(args.catalog), Environment(args.worker_python)) as runner:
            result = method(workspace, runner, **request)
    except (ValueError, OSError, TypeError, KeyError, RunnerError):
        print('{"ok":false,"error":"operation_failed"}')
        return 2
    print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
