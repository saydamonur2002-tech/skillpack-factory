"""khal-find-unmatched-sgr: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-find-unmatched-sgr"
SURUM = "1.0.0"
SEMBOL = "find_unmatched_sgr"
MODUL = "khal.utils"
KOD = ["khal/utils.py"]
TEST = "tests/utils_test.py"
TEST_YERI = "`test_find_unmatched_sgr`"
KOPYA = ("khal/utils.py: satır 28 ve 33 (içe aktarmalar), satır 55-59 (ansi_reset, ansi_sgr), "
         "satır 62-86 (find_last_reset, find_last_sgr, find_unmatched_sgr)")
ESLEME = "`find_unmatched_sgr(**girdi)` çağırır ve dönen değeri verir; `None`, JSON `null` olur."
BEKLENEN_EK = ""
ACIKLAMA = ("khal find_unmatched_sgr işleviyle bir metinde sıfırlama koduyla kapatılmamış son ANSI SGR kodunu verir, yoksa "
            "null döner. ANSI renk kodlu bir satırın sonunda açık kalan renk kodunun bulunması gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metinde sıfırlama koduyla (ESC[0m) kapatılmamış son ANSI SGR kodu khal takvim uygulamasının `find_unmatched_sgr`
işleviyle bulunur. Paket yalnız bu işi yapar.

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `find_unmatched_sgr(string)` biçimindedir. Son SGR kodu son sıfırlama kodundan
sonra geliyorsa sonuç o kodun metnidir, değilse `null`. Hesap kodu khal deposundaki tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}"""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["string"],
                "properties": {"string": {"type": "string"}}}
SONUC_SEMASI = {"type": ["string", "null"]}
BOLUMLER = ["kapanmis", "acik-kalmis"]
SINIRLAR = []
UCLAR = []
KAPSAM = {
    "kapanmis": "Son SGR kodundan sonra sıfırlama kodu gelir; sonuç `null` olur.",
    "acik-kalmis": "Son SGR kodundan sonra sıfırlama kodu yoktur; sonuç o SGR kodudur.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez.",
               "known_edge_cases": "khal'ın testindeki bütün örnekler girdi sınıfı olarak kapsanır."}
VEKTORLER = [
    _v("weekheader", "typical", ["kapanmis"], {"string": "\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m"}, None),
    _v("today-line", "typical", ["kapanmis"], {"string": "\x1b[1mToday\x1b[0m\x1b[0m"}, None),
    _v("calendarline", "typical", ["kapanmis"], {"string": (
        "\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m "
        "\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m 6\x1b[0m")}, None),
    _v("acik-kirmizi", "typical", ["acik-kalmis"], {"string": "\x1b[31mHello World"}, "\x1b[31m"),
    _v("son-renk-acik", "typical", ["acik-kalmis"], {"string": "\x1b[31mHello\x1b[0m \x1b[32mWorld"}, "\x1b[32m"),
    _v("kalin-kirmizi", "typical", ["acik-kalmis"], {"string": "foo\x1b[1;31mbar"}, "\x1b[1;31m"),
    _v("sifirlamadan-sonra", "typical", ["acik-kalmis"], {"string": "\x1b[0mfoo\x1b[1;31m"}, "\x1b[1;31m"),
    _g("gecersiz-fazla-alan", {"string": "foo", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {}),
    _g("gecersiz-tur", {"string": 1}),
]
ORNEK_GECERLI = "kalin-kirmizi"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `find_unmatched_sgr` işlevinin aynı metinle döndürdüğü değerdir: son SGR kodunun konumu son "
          "sıfırlama kodunun konumundan büyükse o kod, değilse `null`.")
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
b467fc89840acba578f86a532208415ad1207404; ilgili kaynak dosyanın baytları commit ile aynı)."""
from khal.utils import find_unmatched_sgr as islev
ORNEKLER = {
    'weekheader': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
    'today-line': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
    'calendarline': {'string': ('\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m '
                                '\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m 6\x1b[0m')},
    'acik-kirmizi': {'string': '\x1b[31mHello World'},
    'son-renk-acik': {'string': '\x1b[31mHello\x1b[0m \x1b[32mWorld'},
    'kalin-kirmizi': {'string': 'foo\x1b[1;31mbar'},
    'sifirlamadan-sonra': {'string': '\x1b[0mfoo\x1b[1;31m'},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
