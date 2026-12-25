import ast
import doctest
from pathlib import Path

AD = "grist-sum"
SURUM = "0.3.0"
GOMULU = []
YALIN = True   # usta, 25 Ara 2026: yalnız ana paket; çalışma zamanı kitaplığı yok
DOGRULUK = "sozlesme"
_COMMIT = "feea36f89ac0a73d72fe7e2e952f8122e7408fc6"
_YEREL = "kaynaklar/grist-core-" + _COMMIT
UPSTREAM = {
    "repository": "https://github.com/gristlabs/grist-core", "commit": _COMMIT,
    "entry_path": "sandbox/grist/functions/math.py", "symbol": "SUM", "yerel_kok": _YEREL,
    "esleme": ("perform, isteğin `value1` alanını ve `more_values` dizisinin öğelerini sırayla `SUM(value1, *more_values)` "
               "çağrısına verir ve sonucu `value` alanında döndürür. SUM, _chain, _chain_numeric_a (math.py) ile ISNUMBER ve "
               "ISLOGICAL (info.py) kaynaktan satır satır, değiştirilmeden alındı; kitaplığın geri kalanı alınmadı."),
    "files": [{"upstream_path": "LICENSE.txt", "role": "license", "package_path": "licenses/grist-core-LICENSE.txt"},
              {"upstream_path": "NOTICE.txt", "role": "notice", "package_path": "licenses/grist-core-NOTICE.txt"},
              {"upstream_path": "sandbox/grist/functions/math.py", "role": "code"},
              {"upstream_path": "sandbox/grist/functions/info.py", "role": "code"}],
    "lisans": {"ad": "grist-core", "spdx": "Apache-2.0", "hak_sahibi": "Copyright 2014-2022 Grist Labs Inc.",
               "kullanim": ("SUM, _chain, _chain_numeric_a, ISNUMBER ve ISLOGICAL işlevleri tool/main.py içine satır satır, "
                            "değiştirilmeden kopyalandı; iki kaynak dosyanın tamamı kanıt olarak references/upstream/ altında."),
               "bildirim": ("Grist Software. Copyright 2014-2022 Grist Labs Inc. This product includes software developed at "
                            "Grist Labs Inc. (https://www.getgrist.com/).\n")},
    "kaynak_md": (
        "# Kaynak\n\nUyarlanmış Skillpack uygulaması (`upstream_adapted`). Çalışan sembol: perform, tool/main.py.\n\n"
        f"Upstream: https://github.com/gristlabs/grist-core commit `{_COMMIT}`, giriş "
        "`sandbox/grist/functions/math.py`, sembol `SUM` (satır 784-802). Lisans Apache-2.0; tam metin "
        "licenses/grist-core-LICENSE.txt, bildirim licenses/grist-core-NOTICE.txt.\n\n"
        "Pakete alınan kod (tool/main.py içinde, değiştirilmeden): math.py satır 15-24 (`_chain`), 34-37 "
        "(`_chain_numeric_a`), 784-802 (`SUM`); info.py satır 108-123 (`ISLOGICAL`), 162-189 (`ISNUMBER`). İki dosyanın "
        "tamamı kanıt olarak references/upstream/ altındadır; çalıştırılmaz. Dış bağımlılık ve derlenmiş parça yok.\n\n"
        "Doğruluk referansı: kaynak kıyası. Başarı vektörleri kaynaktaki SUM açıklamasının (docstring) örnekleridir; "
        "girdileri ve beklenen sonuçları references/upstream-oracle.py ile kaynak dosyadan okunur, elle yazılmaz. "
        "Yeniden çalıştırma: `python references/upstream-oracle.py`."),
}
ACIKLAMA = ("Grist spreadsheet function SUM(value1, *more_values): returns the sum of a series of numbers. Each "
            "argument may be a number or an array. Non-numeric values are ignored.")
GOVDE = (
    "Grist hesap işlevi `SUM(value1, *more_values)`. Kaynaktaki açıklama: \"Returns the sum of a series of numbers. "
    "Each argument may be a number or an array. Non-numeric values are ignored.\"\n\n"
    "İstek: `value1` ilk argümandır; `more_values` (isteğe bağlı) sonraki argümanların dizisidir. Her argüman bir "
    "değer ya da değerler dizisidir. Yanıt: `value`, toplam.\n\n"
    "Davranış kaynağın kendisidir, pakette ek kural yoktur: sayı olmayan değerler (metin, null) 0 sayılır; mantıksal "
    "değerler sayıya çevrilir (true 1, false 0).\n\n"
    "Paket yalnız Python'un kendisiyle çalışır; kurulacak çalışma zamanı kitaplığı yoktur. Girdi denetimi ve kanonik "
    "yazım paketin içinde taşınan, değiştirilmemiş iki açık kaynak kodla yapılır: fastjsonschema 2.22.3 (BSD-3-Clause) "
    "ve rfc8785 0.1.4 (Apache-2.0); ikisi de vendor/ altındadır.\n\n"
    "JSON notu: JSON tam sayı ile ondalığı ayırmaz; kaynaktaki `52.0` sonucu yanıtta `52` olarak yazılır (değer aynıdır).")
_DEGER = {"type": ["number", "string", "boolean", "null"]}
_ARGUMAN = {"anyOf": [_DEGER, {"type": "array", "items": _DEGER}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["value1"],
    "description": "SUM(value1, *more_values) çağrısının argümanları.",
    "properties": {"value1": _ARGUMAN, "more_values": {"type": "array", "items": _ARGUMAN}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["value"],
                "properties": {"value": {"type": "number"}}}
BOLUMLER = ["array", "arguments"]
SINIRLAR = []
UCLAR = ["logical", "non-numeric"]
BOS_GEREKCE = {"boundaries": "kaynaktaki SUM açıklamasında sınır örneği yok; örnek uydurulmadı."}
KAPSAM = {
    "array": "Tek dizi argümanı (kaynaktaki 1. örnek).",
    "arguments": "Birden çok argüman, sayı ve dizi karışık (kaynaktaki 2. ve 3. örnek).",
    "non-numeric": "Sayı olmayan değerler yok sayılır (kaynaktaki \"More tests\" 1. örnek).",
    "logical": "Mantıksal değerler sayıya çevrilir (kaynaktaki \"More tests\" 2. örnek).",
}
ORNEK_GECERLI = "ornek-1"
ORNEK_GECERSIZ = "missing"
OGRETI = ("İşlev kaynaktaki SUM'dır; paket yalnız JSON isteğini argümanlara çevirir. Örnekler ve sonuçları kaynaktaki "
          "açıklamadan alınmıştır.")
KAYNAK = "Paketin kendi kodu yalnız `perform`dur (iki satır). Başka kural eklenmedi."

ORACLE_BETIK = r'''"""Kaynak kıyası: SUM örnekleri ve beklenen sonuçları kaynak dosyadaki açıklamadan (docstring) okunur.
Çalıştırma (paket kökünden): python references/upstream-oracle.py"""
import ast
import doctest
import json
import sys
from pathlib import Path


def ornekler(yol):
    agac = ast.parse(Path(yol).read_text(encoding="utf-8"))
    islev = next(d for d in agac.body if isinstance(d, ast.FunctionDef) and d.name == "SUM")
    sonuc = []
    for o in doctest.DocTestParser().get_examples(ast.get_docstring(islev)):
        cagri = ast.parse(o.source.strip(), mode="eval").body
        assert isinstance(cagri, ast.Call) and cagri.func.id == "SUM" and not cagri.keywords
        sonuc.append({"kaynak": o.source.strip(), "argumanlar": [ast.literal_eval(a) for a in cagri.args],
                      "beklenen": ast.literal_eval(o.want.strip())})
    return sonuc


if __name__ == "__main__":
    yol = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "upstream" / "sandbox" / "grist" / "functions" / "math.py"
    for o in ornekler(yol):
        print(json.dumps(o, ensure_ascii=False))
'''
_o = {}
exec(compile(ORACLE_BETIK, "upstream-oracle.py", "exec"), _o)
ORNEKLER = _o["ornekler"](Path(__file__).resolve().parent.parent.parent / _YEREL / "sandbox" / "grist" / "functions" / "math.py")
assert len(ORNEKLER) == 5, len(ORNEKLER)

BEKLENEN_MD = "\n".join([
    "# Önceden belirlenmiş beklenen sonuçlar", "",
    f"Kaynak: gristlabs/grist-core commit `{_COMMIT}`, sandbox/grist/functions/math.py, `SUM` açıklamasındaki örnekler. "
    "Örnekler ve sonuçları kaynaktan okunmuştur; elle yazılmamıştır.", "",
    "| Vektör | Kaynaktaki çağrı | Kaynaktaki sonuç |", "|---|---|---|",
    *[f"| ornek-{n} | `{o['kaynak']}` | `{o['beklenen']!r}` |" for n, o in enumerate(ORNEKLER, 1)], "",
    "## Geçersizler", "", "`value1` eksik, bildirilmemiş alan, nesne türünde argüman → INVALID_INPUT.", ""])

_KAPSAR = [("typical", ["array"]), ("typical", ["arguments"]), ("typical", ["arguments"]), ("edge", ["non-numeric"]), ("edge", ["logical"])]
VEKTORLER = []
for _n, (_ornek, (_tur, _kapsar)) in enumerate(zip(ORNEKLER, _KAPSAR), 1):
    _a = _ornek["argumanlar"]
    VEKTORLER.append({"id": f"ornek-{_n}", "case": _tur, "covers": _kapsar, "oracle": f"upstream:ornek-{_n}",
                      "input": {"value1": _a[0], **({"more_values": _a[1:]} if len(_a) > 1 else {})},
                      "expected": {"value": _ornek["beklenen"]}})
VEKTORLER += [
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {"value1": 1, "values": [2]}},
    {"id": "object-argument", "case": "invalid", "oracle": "sozlesme", "input": {"value1": {"a": 1}}},
]
