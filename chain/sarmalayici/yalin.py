# Bağlama satırları (usta, 25 Aralık 2026: "tekrar githuba bak. dogru kodu al"; kod eklemesi yok).
# Kanonik yazım: paketin içindeki rfc8785 (vendor/rfc8785). Girdi denetimi: paketin içindeki fastjsonschema
# (vendor/fastjsonschema). Katı okuma: yukarıdaki json_coz. Hiçbiri değiştirilmedi; burada yalnız çağrılır.
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))

import fastjsonschema  # noqa: E402
import rfc8785  # noqa: E402

MESSAGES = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
    "INTERNAL_ERROR": "İşlev tamamlanamadı.",
}


def respond(result, code):
    sys.stdout.buffer.write(rfc8785.dumps(result) + b"\n")
    return code


def error(name, code=2):
    return respond({"ok": False, "error": {"code": name, "message": MESSAGES[name]}}, code)


def main():
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        return error("INPUT_TOO_LARGE")
    try:
        request = json_coz(raw.decode("utf-8"))
        rfc8785.dumps(request)
    except (ValueError, OverflowError):
        return error("INVALID_JSON")
    schema = json.loads((ROOT / "schema/input.schema.json").read_text(encoding="utf-8"))
    try:
        fastjsonschema.validate(schema, request)
        result = perform(request)
        rfc8785.dumps(result)
    except ValueError:
        return error("INVALID_INPUT")
    except Exception:
        return error("INTERNAL_ERROR", 3)
    return respond({"ok": True, "result": result}, 0)


if __name__ == "__main__":
    raise SystemExit(main())
