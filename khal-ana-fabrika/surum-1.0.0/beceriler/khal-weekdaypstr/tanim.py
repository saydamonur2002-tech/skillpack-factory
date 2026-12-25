"""khal-weekdaypstr: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-weekdaypstr"
SURUM = "1.0.0"
SEMBOL = "weekdaypstr"
MODUL = "khal.parse_datetime"
KOD = ["khal/parse_datetime.py"]
TEST = "tests/parse_datetime_test.py"
TEST_YERI = "`test_weekdaypstr` ve `test_weekdaypstr_invalid`"
KOPYA = "khal/parse_datetime.py: satır 104-125 (weekdaypstr)"
ESLEME = "`weekdaypstr(**girdi)` çağırır ve dönen tamsayıyı verir."
BEKLENEN_EK = "`invalid-foobar` kaynakta `ValueError` atar. "
ACIKLAMA = ("khal weekdaypstr işleviyle İngilizce gün adını ya da üç harfli kısaltmasını gün numarasına çevirir "
            "(pazartesi 0, pazar 6). Bir gün adının khal'ın gün numarasına çevrilmesi gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir gün adı khal takvim uygulamasının `weekdaypstr` işleviyle haftanın gün numarasına çevrilir. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: converts an (abbreviated) dayname to a number (mon=0, sun=6).

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `weekdaypstr(dayname)` biçimindedir. Sonuç 0 ile 6 arasında tamsayıdır.
Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Kabul edilen adlar küçük harfli İngilizce tam adlar (`monday` … `sunday`) ve üç harfli kısaltmalardır (`mon` … `sun`).
- Başka her metin `INVALID_INPUT` verir (kaynak işlev `ValueError` atar)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["dayname"],
                "properties": {"dayname": {"type": "string"}}}
SONUC_SEMASI = {"type": "integer"}
BOLUMLER = ["tam-ad", "kisaltma"]
SINIRLAR = []
UCLAR = []
KAPSAM = {
    "tam-ad": "Gün adı tam yazılır, örnek `monday`.",
    "kisaltma": "Gün adı üç harfli kısaltmadır, örnek `tue`.",
}
BOS_GEREKCE = {"boundaries": "işlev sabit bir ad listesini eşler; sayısal sınır yoktur.",
               "known_edge_cases": "khal'ın testindeki bütün örnekler girdi sınıfı olarak kapsanır."}
VEKTORLER = [
    _v("monday", "typical", ["tam-ad"], {"dayname": "monday"}, 0),
    _v("tue", "typical", ["kisaltma"], {"dayname": "tue"}, 1),
    _v("wednesday", "typical", ["tam-ad"], {"dayname": "wednesday"}, 2),
    _v("thursday", "typical", ["tam-ad"], {"dayname": "thursday"}, 3),
    _v("fri", "typical", ["kisaltma"], {"dayname": "fri"}, 4),
    _v("saturday", "typical", ["tam-ad"], {"dayname": "saturday"}, 5),
    _v("sun", "typical", ["kisaltma"], {"dayname": "sun"}, 6),
    _v("invalid-foobar", "invalid", [], {"dayname": "foobar"}),
    _g("gecersiz-fazla-alan", {"dayname": "monday", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {}),
    _g("gecersiz-tur", {"dayname": 1}),
]
ORNEK_GECERLI = "monday"
ORNEK_GECERSIZ = "invalid-foobar"
OGRETI = "Sonuç, kaynak `weekdaypstr` işlevinin aynı adla döndürdüğü numaradır: pazartesi 0, salı 1, … pazar 6."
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
from khal.parse_datetime import weekdaypstr as islev
ORNEKLER = {
    'monday': {'dayname': 'monday'},
    'tue': {'dayname': 'tue'},
    'wednesday': {'dayname': 'wednesday'},
    'thursday': {'dayname': 'thursday'},
    'fri': {'dayname': 'fri'},
    'saturday': {'dayname': 'saturday'},
    'sun': {'dayname': 'sun'},
    'invalid-foobar': {'dayname': 'foobar'},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
