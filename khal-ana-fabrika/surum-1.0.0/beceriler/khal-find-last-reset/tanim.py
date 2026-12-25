"""khal-find-last-reset: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")


def _v(kimlik, case, covers, girdi, beklenen=None):
    v = {"id": kimlik, "case": case, "covers": covers, "oracle": f"upstream:{kimlik}", "input": girdi}
    if case != "invalid":
        v["expected"] = beklenen
    return v


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "oracle": "sozlesme", "input": girdi}


AD = "khal-find-last-reset"
SURUM = "1.0.0"
SEMBOL = "find_last_reset"
MODUL = "khal.utils"
KOD = ["khal/utils.py"]
TEST = "tests/utils_test.py"
TEST_YERI = "`test_last_reset`"
KOPYA = "khal/utils.py: satır 28 (içe aktarma), satır 55 (ansi_reset), satır 62-68 (find_last_reset)"
ESLEME = "`find_last_reset(**girdi)` çağırır ve dönen demeti (tuple) listeye çevirir (sabit çıktı eşlemesi)."
BEKLENEN_EK = ""
ACIKLAMA = ("khal find_last_reset işleviyle bir metindeki son ANSI sıfırlama kodunun (ESC[0m) yerini bulur: başlangıç, bitiş ve kodun kendisi. "
            "ANSI renk kodlu bir terminal satırında son kodun konumu gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metindeki son ANSI sıfırlama kodu (ESC[0m) khal takvim uygulamasının `find_last_reset` işleviyle bulunur. Paket yalnız bu işi yapar.

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `find_last_reset(string)` biçimindedir. Sonuç üç öğeli dizidir: eşleşmenin
başlangıç konumu, bitiş konumu ve eşleşen kod metni. Konumlar karakter sayısıdır, 0'dan başlar; bitiş dışarıda kalır.
Hesap kodu khal deposundaki tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Metinde aranan kod yoksa sonuç `[-2, -1, ""]` olur."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["string"],
                "properties": {"string": {"type": "string"}}}
SONUC_SEMASI = {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": ["integer", "string"]}}
BOLUMLER = ["sifirlama-var"]
SINIRLAR = []
UCLAR = ["sifirlama-yok"]
KAPSAM = {
    "sifirlama-var": "Metinde aranan kod en az bir kez geçer; son geçtiği yer verilir.",
    "sifirlama-yok": "Metinde aranan kod yoktur; sonuç `[-2, -1, \"\"]` olur.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}
VEKTORLER = [
    _v("weekheader", "typical", ["sifirlama-var"], {"string": "\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m"}, [31, 35, "\x1b[0m"]),
    _v("today-line", "typical", ["sifirlama-var"], {"string": "\x1b[1mToday\x1b[0m\x1b[0m"}, [13, 17, "\x1b[0m"]),
    _v("calendarline", "typical", ["sifirlama-var"], {"string": (
        "\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m "
        "\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m 6\x1b[0m")}, [99, 103, "\x1b[0m"]),
    _v("hello-world", "edge", ["sifirlama-yok"], {"string": "Hello World"}, [-2, -1, ""]),
    _g("gecersiz-fazla-alan", {"string": "Hello World", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {}),
    _g("gecersiz-tur", {"string": 1}),
]
ORNEK_GECERLI = "hello-world"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = "Sonuç, kaynak `find_last_reset` işlevinin aynı metinle döndürdüğü üçlüdür: son eşleşmenin başı, sonu ve metni."
BEKLENEN_MD = f"""# Beklenen sonuçlar

Girdiler khal'ın kendi testindeki örneklerdir (`{TEST}`, {TEST_YERI}; kopyası references/upstream/{TEST}).
Beklenen değerler khal 0.13.0 (commit {COMMIT}) üzerinde gerçek `{MODUL}.{SEMBOL}` sembolünün ayrı süreçte doğrudan
çağrısından, beceri koşusundan önce alınmıştır (references/upstream-oracle.py) ve aynı testteki beklenen değerlerle
uyuşur. {BEKLENEN_EK}`gecersiz-…` girdileri girdi şemasına dayanır.
"""
KAYNAK = (f"Kopyalanan tanımlar: {KOPYA}. Etiket: v0.13.0. Bu pakette khal wheel'i kurulmaz ve çalışma zamanı bağımlılığı "
          "değildir; kod tool/main.py içindedir. Kıyas betiği PyPI khal==0.13.0 kurulu ayrı bir ortamda çalışır; o "
          f"dağıtımdaki {', '.join(KOD)} baytları commit ile aynıdır.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/khal-{COMMIT}",
    "repository": "https://github.com/pimutils/khal",
    "commit": COMMIT,
    "entry_path": KOD[0],
    "symbol": SEMBOL,
    "esleme": (f"perform, {ESLEME} Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı. "
               "Pakete ait tek kod `perform` işlevidir."),
    "files": [{"upstream_path": yol, "role": "code"} for yol in KOD] + [
        {"upstream_path": TEST, "role": "test"},
        {"upstream_path": "COPYING", "role": "license", "package_path": "licenses/khal-COPYING"}],
    "bilesen": "khal",
    "spdx": "MIT",
    "bildirim": (
        "Skillpack contributors · MIT\n"
        f"Bu pakette üçüncü taraf malzeme vardır: hesap kodu khal'dan alınmıştır (https://github.com/pimutils/khal commit "
        f"{COMMIT}, v0.13.0, MIT).\n"
        "Copyright (c) 2013-2022 khal contributors\n"
        "Kopyalanan tanımlar değiştirilmemiştir. Değişmemiş kaynak dosyalar references/upstream/ altında, lisans metni "
        "licenses/khal-COPYING içindedir.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
ORACLE_BETIK = r'''"""Gerçek sembolün doğrudan çağrısı. Ortam: Python 3.12, PyPI khal==0.13.0 kurulu (commit
b467fc89840acba578f86a532208415ad1207404; ilgili kaynak dosyanın baytları commit ile aynı).
Çıktı eşlemesi: dönen demet (tuple) listeye çevrilir."""
from khal.utils import find_last_reset as islev
ORNEKLER = {
    'weekheader': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
    'today-line': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
    'calendarline': {'string': ('\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m '
                                '\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m 6\x1b[0m')},
    'hello-world': {'string': 'Hello World'},
}


def cagir(girdi):
    return list(islev(**girdi))


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
