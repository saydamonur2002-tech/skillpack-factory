"""grist-stdevpa giriş noktası: stdin'deki tek JSON nesnesini Grist STDEVPA işlevine bağlar."""
import ast
import json
import json.scanner
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(KOK / "vendor/fastjsonschema-2.22.3-py3-none-any.whl"),
                str(KOK / "vendor/rfc8785-0.1.4-py3-none-any.whl")]
import fastjsonschema  # noqa: E402
import rfc8785  # noqa: E402

UPSTREAM = "references/upstream/sandbox/grist/functions/"
SEMBOL = "STDEVPA"
TANIMLAR = (('stats.py', ('STDEVPA', '_mean', '_ss', '_stddev')), ('math.py', ('_chain', '_chain_numeric_a')), ('info.py', ('ISLOGICAL', 'ISNUMBER', 'numbers')))
ONCEKI = ('value',)
DEGISKEN = 'more_values'
SINIR = 65536
HATALAR = {
    "INPUT_TOO_LARGE": (2, "Girdi boyut sınırını aştı."),
    "INVALID_JSON": (2, "Girdi geçerli JSON değil."),
    "INVALID_INPUT": (2, "Girdi koşulları karşılanmadı."),
    "INTERNAL_ERROR": (3, "İşlev tamamlanamadı."),
}


def _tanimla(dosya, adlar, ortam):
    """Değişmemiş kaynak dosyasından yalnız adı verilen üst düzey tanımları ortam içinde yürütür."""
    agac = ast.parse((KOK / UPSTREAM / dosya).read_bytes())
    secilen = []
    for d in agac.body:
        if isinstance(d, (ast.Import, ast.ImportFrom)):
            d.names = [n for n in d.names if (n.asname or n.name.split(".")[0]) in adlar]
            if not d.names or getattr(d, "module", None) == "__future__":
                continue
        elif isinstance(d, (ast.FunctionDef, ast.ClassDef)):
            if d.name not in adlar:
                continue
        elif not (isinstance(d, ast.Assign) and any(getattr(h, "id", None) in adlar for h in d.targets)):
            continue
        secilen.append(d)
    agac.body = secilen
    exec(compile(agac, UPSTREAM + dosya, "exec"), ortam)


def _sembol():
    ortam = {}
    for dosya, adlar in TANIMLAR:
        _tanimla(dosya, adlar, ortam)
    return ortam[SEMBOL]


def run(islev, istek):
    if DEGISKEN is None:
        return islev(**istek)
    return islev(*(istek[a] for a in ONCEKI), *istek.get(DEGISKEN, ()))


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
    islev = _sembol()
    try:
        yanit = {"ok": True, "result": run(islev, istek)}
        rfc8785.dumps(yanit)
        fastjsonschema.validate(json.loads((KOK / "schema/output.schema.json").read_bytes()), yanit)
    except NameError:
        raise
    except Exception:
        return _hata("INVALID_INPUT")
    return 0, yanit


if __name__ == "__main__":
    try:
        cikis, govde = main()
    except Exception:
        cikis, govde = _hata("INTERNAL_ERROR")
    sys.stdout.buffer.write(rfc8785.dumps(govde) + b"\n")
    sys.exit(cikis)
