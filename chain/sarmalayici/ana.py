import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MESSAGES = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
    "INTERNAL_ERROR": "İşlev tamamlanamadı.",
}


def respond(result, code):
    sys.stdout.buffer.write(jcs(result) + b"\n")
    return code


def error(name, code=2):
    return respond({"ok": False, "error": {"code": name, "message": MESSAGES[name]}}, code)


def main():
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        return error("INPUT_TOO_LARGE")
    try:
        request = json_coz(raw.decode("utf-8"))
        jcs(request)
    except (ValueError, OverflowError):
        return error("INVALID_JSON")
    schema = json.loads((ROOT / "schema/input.schema.json").read_text(encoding="utf-8"))
    try:
        if not gecerli_mi(schema, request):
            return error("INVALID_INPUT")
        result = perform(request)
    except ValueError:
        return error("INVALID_INPUT")
    except Exception:
        return error("INTERNAL_ERROR", 3)
    return respond({"ok": True, "result": result}, 0)


if __name__ == "__main__":
    raise SystemExit(main())
