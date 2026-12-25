# Yalın sarmalayıcı: yalnız Python'un kendisi (standart kütüphane). Kitaplık yok.
# Usta, 25 Aralık 2026: "ana paket haricinde gerisi gerekli değl.onun dısında standarta uy.başka çözüm bulurum sonra".
# Kitaplıkların yaptığı iki iş burada YOKTUR ve yerine başka çözüm yazılmamıştır:
#   - girdinin schema/input.schema.json ile doğrulanması (jsonschema yapıyordu),
#   - yanıtın RFC 8785 kanonik JSON olarak yazılması (rfc8785 yapıyordu).
# Yanıt Python'un json modülüyle yazılır: anahtarlar sıralı, boşluksuz, UTF-8.
import json
import sys

MESSAGES = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
    "INTERNAL_ERROR": "İşlev tamamlanamadı.",
}


def respond(result, code):
    sys.stdout.buffer.write(json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                                       allow_nan=False).encode("utf-8") + b"\n")
    return code


def error(name, code=2):
    return respond({"ok": False, "error": {"code": name, "message": MESSAGES[name]}}, code)


def main():
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        return error("INPUT_TOO_LARGE")
    try:
        request = json.loads(raw.decode("utf-8"))
    except ValueError:
        return error("INVALID_JSON")
    try:
        result = perform(request)
    except ValueError:
        return error("INVALID_INPUT")
    except Exception:
        return error("INTERNAL_ERROR", 3)
    return respond({"ok": True, "result": result}, 0)


if __name__ == "__main__":
    raise SystemExit(main())
