"""grist-sum giriş noktası: stdin'deki tek JSON nesnesini Grist SUM işlevine bağlar."""
import ast
import json
import json.scanner
import numbers
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(KOK / "vendor/fastjsonschema-2.22.3-py3-none-any.whl"),
                str(KOK / "vendor/rfc8785-0.1.4-py3-none-any.whl")]
import fastjsonschema  # noqa: E402
import rfc8785  # noqa: E402

UPSTREAM = "references/upstream/sandbox/grist/functions/"
SINIR = 65536
HATALAR = {
    "INPUT_TOO_LARGE": (2, "Girdi boyut sınırını aştı."),
    "INVALID_JSON": (2, "Girdi geçerli JSON değil."),
    "INVALID_INPUT": (2, "Girdi koşulları karşılanmadı."),
    "INTERNAL_ERROR": (3, "İşlev tamamlanamadı."),
}


def _tanimla(dosya, adlar, ortam):
    """Değişmemiş kaynak dosyasından yalnız adı verilen işlev tanımlarını ortam içinde yürütür."""
    agac = ast.parse((KOK / UPSTREAM / dosya).read_bytes())
    agac.body = [d for d in agac.body if isinstance(d, ast.FunctionDef) and d.name in adlar]
    exec(compile(agac, UPSTREAM + dosya, "exec"), ortam)


def _sum():
    ortam = {"numbers": numbers}
    _tanimla("info.py", ("ISLOGICAL", "ISNUMBER"), ortam)
    _tanimla("math.py", ("_chain", "_chain_numeric_a", "SUM"), ortam)
    return ortam["SUM"]


def run(istek):
    return _sum()(*istek["values"])


def _tekil(ciftler):
    nesne = dict(ciftler)
    if len(nesne) != len(ciftler):
        raise ValueError("yinelenen anahtar")
    return nesne


def _hata(kod):
    cikis, ileti = HATALAR[kod]
    return cikis, {"ok": False, "error": {"code": kod, "message": ileti}}


def main():
    ham = sys.stdin.buffer.read(SINIR + 1)
    if len(ham) > SINIR:
        return _hata("INPUT_TOO_LARGE")
    sys.setrecursionlimit(1000000)
    cozucu = json.JSONDecoder(object_pairs_hook=_tekil)
    cozucu.scan_once = json.scanner.py_make_scanner(cozucu)
    try:
        istek = cozucu.decode(ham.decode("utf-8"))
        rfc8785.dumps(istek)
    except ValueError:
        return _hata("INVALID_JSON")
    try:
        fastjsonschema.validate(json.loads((KOK / "schema/input.schema.json").read_bytes()), istek)
    except fastjsonschema.JsonSchemaValueException:
        return _hata("INVALID_INPUT")
    yanit = {"ok": True, "result": run(istek)}
    try:
        rfc8785.dumps(yanit)
    except ValueError:
        return _hata("INVALID_INPUT")
    return 0, yanit


if __name__ == "__main__":
    try:
        cikis, govde = main()
    except Exception:
        cikis, govde = _hata("INTERNAL_ERROR")
    sys.stdout.buffer.write(rfc8785.dumps(govde) + b"\n")
    sys.exit(cikis)
