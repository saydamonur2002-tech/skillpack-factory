"""F6 testleri için yapay deneme paketi: f6-test-davranis 0.1.0.

Yalnız test kataloğunda (geçici dizin) kullanılır; gerçek katalog ve standart dışıdır.
`mode` alanı işçinin davranışını seçer: ok, leak, sleep, crash, garbage, silent, invalid.
Arşiv sabit zaman ve sırayla yazılır; aynı kod aynı SHA-256'yı verir.
"""

import hashlib
import io
import json
import zipfile
from pathlib import Path

NAME = "f6-test-davranis"
VERSION = "0.1.0"
DRAFT = "https://json-schema.org/draft/2020-12/schema"
MODES = ["crash", "garbage", "invalid", "leak", "ok", "silent", "sleep"]

INPUT_SCHEMA = {
    "$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["mode"],
    "properties": {"mode": {"enum": MODES}, "token": {"type": "string"}, "value": {"type": "string"}},
}
OUTPUT_SCHEMA = {
    "$schema": DRAFT, "type": "object",
    "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["ok", "result"],
         "properties": {"ok": {"const": True},
                        "result": {"type": "object", "additionalProperties": False, "required": ["value"],
                                   "properties": {"value": {"type": "string"}}}}},
        {"type": "object", "additionalProperties": False, "required": ["ok", "error"],
         "properties": {"ok": {"const": False},
                        "error": {"type": "object", "additionalProperties": False, "required": ["code", "message"],
                                  "properties": {"code": {"enum": ["INPUT_TOO_LARGE", "INVALID_JSON", "INVALID_INPUT",
                                                                    "TIMEOUT", "RESOURCE_LIMIT", "INTERNAL_ERROR"]},
                                                 "message": {"type": "string", "minLength": 1, "maxLength": 256}}}}},
    ],
}
MAIN = '''import json
import os
import sys
import time


def emit(body, code=0):
    sys.stdout.buffer.write(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\\n")
    sys.stdout.flush()
    raise SystemExit(code)


req = json.loads(sys.stdin.buffer.read().decode("utf-8"))
mode = req["mode"]
if mode == "sleep":
    time.sleep(60)
if mode == "crash":
    os.abort()
if mode == "garbage":
    sys.stdout.write("{bozuk\\n")
    raise SystemExit(0)
if mode == "silent":
    raise SystemExit(1)
if mode == "invalid":
    emit({"ok": False, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}, 2)
if mode == "leak":
    emit({"ok": True, "result": {"value": req.get("token", "") + "|" + req.get("value", "")}})
emit({"ok": True, "result": {"value": req.get("value", "tamam")}})
'''


def _dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def build(directory, wall_ms=1500):
    """Paketi `directory` içine yazar; (arşiv yolu, arşiv sha256) döner."""
    files = {
        "schema/input.schema.json": _dump(INPUT_SCHEMA),
        "schema/output.schema.json": _dump(OUTPUT_SCHEMA),
        "tool/main.py": MAIN.encode("utf-8"),
    }
    manifest = {
        "name": NAME, "version": VERSION, "standard_version": "3.0.0", "profile": "function",
        "files_sha256": {k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())},
        "runtime": {"python": "3.12.14", "platform": "linux-x86_64", "dependencies": []},
        "limits": {"cpu_ms": 2000, "input_bytes": 65536, "memory_bytes": 268435456,
                   "output_bytes": 4096, "processes": 1, "wall_ms": wall_ms},
    }
    files["manifest.json"] = _dump(manifest)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        for rel in sorted(files):
            info = zipfile.ZipInfo(f"{NAME}/{rel}", date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            zf.writestr(info, files[rel])
    data = buf.getvalue()
    path = Path(directory) / f"{NAME}-{VERSION}.zip"
    path.write_bytes(data)
    return path, hashlib.sha256(data).hexdigest()


def plan(archive_sha256, first_mode, *, retry=None, secret=False):
    """İki adımlı deneme planı: birinci (first_mode) -> ikinci (ok) -> çıktı."""
    ref = {"name": NAME, "version": VERSION, "archive_sha256": archive_sha256}
    first = {"id": "birinci", "skill": ref, "params": {"mode": first_mode}}
    inputs = {}
    if secret:
        inputs = {"api_token": {"description": "Deneme API anahtarı.", "schema": {"type": "string"}, "sensitive": True},
                  "musteri_eposta": {"description": "Kişisel veri.", "schema": {"type": "string"}, "sensitive": True},
                  "not_metni": {"description": "Gizli olmayan girdi.", "schema": {"type": "string"}}}
        first["bind"] = {"token": "inputs.api_token", "value": "inputs.musteri_eposta"}
    if retry:
        first["retry"] = retry
    second = {"id": "ikinci", "skill": ref, "params": {"mode": "ok"}, "bind": {"value": "steps.birinci.result.value"}}
    return {
        "plan_format": "skillchain-plan/0.1", "name": "f6-deneme", "version": "0.1.0",
        "inputs": inputs, "steps": [first, second],
        "outputs": {"sonuc": {"from": "steps.ikinci.result.value", "encoding": "json"}},
    }
