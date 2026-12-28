"""Scoped file encryption coordinator using the pinned XChaCha20-Poly1305 SkillPacks.

Key storage and nonce generation take place outside the isolated worker. Only
explicit inputs enter the worker; CLI responses contain no key or plaintext.
"""
import argparse
import base64
import json
import os
from pathlib import Path
import secrets
import sys

from .localfiles import Workspace
from .runner import Catalog, Environment, Runner, RunnerError
from .sozlesme import jcs

_FORMAT = "skillpack-file-xchacha20poly1305/1"
_CHUNK = 8192  # file-encrypt and file-decrypt contracts
_MAX_FILE = 1024 * 1024
_MAX_ENVELOPE = 2 * 1024 * 1024
_PINS = {
    "file-encrypt": "3034ff48640be5b8649197f9b33580e52e6303fa623be8610adba10d61749f0d",
    "file-decrypt": "9fcd723161575eff3dd5ab9941fad48c1cbc4d9f6e9d91eafd7c863291559b3f",
}


def _encode(data):
    return base64.b64encode(data).decode("ascii")


def _decode(value):
    if not isinstance(value, str):
        raise ValueError("invalid base64")
    try:
        decoded = base64.b64decode(value, validate=True)
    except (ValueError, TypeError) as exc:
        raise ValueError("invalid base64") from exc
    if _encode(decoded) != value:
        raise ValueError("noncanonical base64")
    return decoded


def _unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("duplicate envelope field")
        result[name] = value
    return result


class KeyProvider:
    """Explicit workspace-based 32-byte secret key provider."""

    def __init__(self, workspace):
        self.workspace = workspace

    def create(self, path):
        with self.workspace.create_file(path) as output:
            output.write(secrets.token_bytes(32))

    def read(self, path):
        with self.workspace.open_file(path) as source:
            info = os.fstat(source.fileno())
            if info.st_uid != os.geteuid() or info.st_mode & 0o077 or info.st_size != 32:
                raise ValueError("key file must be an owner-only 32-byte regular file")
            key = source.read(33)
        if len(key) != 32:
            raise ValueError("invalid key size")
        return key


def _call(runner, name, request):
    code, raw = runner.call(name, "0.1.0", _PINS[name], jcs(request))
    if code != 0:
        raise ValueError("cryptographic skill rejected the request")
    body = json.loads(raw)
    if not body.get("ok"):
        raise ValueError("cryptographic skill rejected the request")
    return body["result"]


def _read_limited(workspace, path, maximum):
    with workspace.open_file(path) as source:
        if os.fstat(source.fileno()).st_size > maximum:
            raise ValueError("file exceeds encryption size limit")
        data = source.read(maximum + 1)
    if len(data) > maximum:
        raise ValueError("file exceeds encryption size limit")
    return data


def _parameters(key, prefix, size, index, count):
    nonce = prefix + index.to_bytes(8, "big")
    # Bind the format, complete file length and order to every chunk. Even an
    # empty file carries one authenticated chunk.
    aad = jcs({"format": _FORMAT, "size": size, "index": index, "count": count})
    return {"key_base64": _encode(key), "nonce_base64": _encode(nonce), "aad_base64": _encode(aad)}


def encrypt_file(workspace, runner, source, target, key_path):
    plaintext = _read_limited(workspace, source, _MAX_FILE)
    key = KeyProvider(workspace).read(key_path)
    prefix = secrets.token_bytes(16)
    count = max(1, (len(plaintext) + _CHUNK - 1) // _CHUNK)
    encrypted = []
    for index in range(count):
        request = _parameters(key, prefix, len(plaintext), index, count)
        request["data_base64"] = _encode(plaintext[index * _CHUNK:(index + 1) * _CHUNK])
        encrypted.append(_call(runner, "file-encrypt", request)["ciphertext_base64"])
    envelope = {"format": _FORMAT, "nonce_prefix": _encode(prefix), "size": len(plaintext),
                "chunks": encrypted}
    with workspace.create_file(target) as output:
        output.write(jcs(envelope) + b"\n")
    return {"bytes": len(plaintext), "chunks": count}


def decrypt_file(workspace, runner, source, target, key_path):
    raw = _read_limited(workspace, source, _MAX_ENVELOPE)
    envelope = json.loads(raw, object_pairs_hook=_unique_object)
    if (not isinstance(envelope, dict) or set(envelope) != {"format", "nonce_prefix", "size", "chunks"}
            or envelope["format"] != _FORMAT or type(envelope["size"]) is not int
            or not 0 <= envelope["size"] <= _MAX_FILE):
        raise ValueError("invalid encrypted file format")
    prefix = _decode(envelope["nonce_prefix"])
    size = envelope["size"]
    count = max(1, (size + _CHUNK - 1) // _CHUNK)
    chunks = envelope["chunks"]
    if len(prefix) != 16 or not isinstance(chunks, list) or len(chunks) != count:
        raise ValueError("invalid encrypted file metadata")
    key = KeyProvider(workspace).read(key_path)
    with workspace.create_file(target) as output:
        for index, ciphertext in enumerate(chunks):
            expected = min(_CHUNK, size - index * _CHUNK)
            if len(_decode(ciphertext)) != expected + 16:
                raise ValueError("invalid ciphertext size")
            request = _parameters(key, prefix, size, index, count)
            request["ciphertext_base64"] = ciphertext
            decrypted = _decode(_call(runner, "file-decrypt", request)["data_base64"])
            if len(decrypted) != expected:
                raise ValueError("invalid plaintext size")
            output.write(decrypted)
    return {"bytes": size, "chunks": count}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "catalog")
    parser.add_argument("--worker-python", default=sys.executable)
    parser.add_argument("operation", choices=["secret-key-provider", "encrypt-file", "decrypt-file"])
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        with Workspace(args.root) as workspace:
            if args.operation == "secret-key-provider":
                if not isinstance(request, dict) or set(request) != {"path"}:
                    raise ValueError("invalid key request")
                KeyProvider(workspace).create(request["path"])
                result = {"created": True}
            else:
                if not isinstance(request, dict) or set(request) != {"source", "target", "key_path"}:
                    raise ValueError("invalid encryption request")
                method = encrypt_file if args.operation == "encrypt-file" else decrypt_file
                with Runner(Catalog(args.catalog), Environment(args.worker_python)) as runner:
                    result = method(workspace, runner, **request)
    except (ValueError, OSError, TypeError, KeyError, RunnerError):
        print('{"ok":false,"error":"operation_failed"}')
        return 2
    print(json.dumps({"ok": True, "result": result}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
