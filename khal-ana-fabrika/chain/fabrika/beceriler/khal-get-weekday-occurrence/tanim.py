"""khal-get-weekday-occurrence: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-get-weekday-occurrence"
SURUM = "1.0.0"
SEMBOL = "get_weekday_occurrence"
MODUL = "khal.utils"
KOD = ["khal/utils.py"]
TEST = "tests/utils_test.py"
TEST_YERI = "`test_get_weekday_occurrence`"
KOPYA = "khal/utils.py: satır 25 (içe aktarma), satır 107-113 (get_weekday_occurrence)"
ESLEME = ("`day` metnini `datetime.date.fromisoformat` ile tarihe çevirir (sabit girdi eşlemesi), "
          "`get_weekday_occurrence(tarih)` çağırır ve dönen demeti listeye çevirir (sabit çıktı eşlemesi).")
BEKLENEN_EK = ("Testte `dt.datetime(2017, 3, 1)` gibi yazılan örnekler burada aynı günün tarihi olarak verilir; "
               "işlev yalnız gün ve hafta günü bilgisini kullanır. ")
ACIKLAMA = ("khal get_weekday_occurrence işleviyle bir tarihin haftanın hangi günü olduğunu ve o günün ay içinde kaçıncı kez "
            "geldiğini verir. Ayın üçüncü salısı gibi bir tekrar kuralı için günün sırası gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir tarihin hafta günü ve o hafta gününün ay içindeki sırası khal takvim uygulamasının `get_weekday_occurrence`
işleviyle bulunur. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: Calculate how often this weekday has already occurred in a given month.
returns: weekday (0=Monday, ..., 6=Sunday), occurrence.

## İşlev

`day`, `YYYY-MM-DD` biçiminde tarihtir; `datetime.date` değerine çevrilip `get_weekday_occurrence(day)` çağrılır.
Sonuç iki öğeli dizidir: hafta günü (pazartesi 0, pazar 6) ve o günün ay içinde kaçıncı kez geldiği (1'den başlar).
Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Tarih miladi takvimdedir. Biçime uymayan ya da takvimde olmayan tarih `INVALID_INPUT` verir."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["day"],
                "properties": {"day": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}}}
SONUC_SEMASI = {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer"}}
BOLUMLER = ["ay-ici-gun"]
SINIRLAR = ["yedi-gun-gecisi"]
UCLAR = []
KAPSAM = {
    "ay-ici-gun": "Ayın herhangi bir günü; hafta günü ve sırası verilir.",
    "yedi-gun-gecisi": "Sıra her yedi günde bir artar: ayın 7. günü 1., 8. günü 2., 28. günü 4., 29. günü 5. tekrardır.",
}
BOS_GEREKCE = {"known_edge_cases": "khal'ın testindeki bütün örnekler girdi sınıfı ve sınır olarak kapsanır."}
VEKTORLER = [
    _v("2017-03-01", "typical", ["ay-ici-gun"], {"day": "2017-03-01"}, [2, 1]),
    _v("2017-03-02", "typical", ["ay-ici-gun"], {"day": "2017-03-02"}, [3, 1]),
    _v("2017-03-03", "typical", ["ay-ici-gun"], {"day": "2017-03-03"}, [4, 1]),
    _v("2017-03-04", "typical", ["ay-ici-gun"], {"day": "2017-03-04"}, [5, 1]),
    _v("2017-03-05", "typical", ["ay-ici-gun"], {"day": "2017-03-05"}, [6, 1]),
    _v("2017-03-06", "typical", ["ay-ici-gun"], {"day": "2017-03-06"}, [0, 1]),
    _v("2017-03-07", "boundary", ["yedi-gun-gecisi"], {"day": "2017-03-07"}, [1, 1]),
    _v("2017-03-08", "boundary", ["yedi-gun-gecisi"], {"day": "2017-03-08"}, [2, 2]),
    _v("2017-03-09", "typical", ["ay-ici-gun"], {"day": "2017-03-09"}, [3, 2]),
    _v("2017-03-10", "typical", ["ay-ici-gun"], {"day": "2017-03-10"}, [4, 2]),
    _v("2017-03-31", "typical", ["ay-ici-gun"], {"day": "2017-03-31"}, [4, 5]),
    _v("2017-05-01", "typical", ["ay-ici-gun"], {"day": "2017-05-01"}, [0, 1]),
    _v("2017-05-07", "boundary", ["yedi-gun-gecisi"], {"day": "2017-05-07"}, [6, 1]),
    _v("2017-05-08", "boundary", ["yedi-gun-gecisi"], {"day": "2017-05-08"}, [0, 2]),
    _v("2017-05-28", "boundary", ["yedi-gun-gecisi"], {"day": "2017-05-28"}, [6, 4]),
    _v("2017-05-29", "boundary", ["yedi-gun-gecisi"], {"day": "2017-05-29"}, [0, 5]),
    _g("gecersiz-fazla-alan", {"day": "2017-03-01", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {}),
    _g("gecersiz-tur", {"day": 20170301}),
    _g("gecersiz-bicim", {"day": "01.03.2017"}),
]
ORNEK_GECERLI = "2017-03-01"
ORNEK_GECERSIZ = "gecersiz-bicim"
OGRETI = ("Sonuç, kaynak `get_weekday_occurrence` işlevinin aynı tarihle döndürdüğü ikilidir: hafta günü ve "
          "`1 + (gün - 1) // 7` ile bulunan sıra.")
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
Girdi eşlemesi: day metni datetime.date.fromisoformat ile tarihe çevrilir. Çıktı eşlemesi: demet listeye çevrilir."""
import datetime as dt
from khal.utils import get_weekday_occurrence as islev
ORNEKLER = {k: {'day': k} for k in (
    '2017-03-01', '2017-03-02', '2017-03-03', '2017-03-04', '2017-03-05', '2017-03-06', '2017-03-07', '2017-03-08',
    '2017-03-09', '2017-03-10', '2017-03-31', '2017-05-01', '2017-05-07', '2017-05-08', '2017-05-28', '2017-05-29')}


def cagir(girdi):
    return list(islev(dt.date.fromisoformat(girdi['day'])))


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
