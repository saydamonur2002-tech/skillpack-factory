"""khal-getweeknumber: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-getweeknumber"
SURUM = "1.0.0"
SEMBOL = "getweeknumber"
MODUL = "khal.calendar_display"
KOD = ["khal/calendar_display.py"]
TEST = "tests/cal_display_test.py"
TEST_YERI = "`test_getweeknumber`"
KOPYA = "khal/calendar_display.py: satır 23 (içe aktarma), satır 46-51 (getweeknumber)"
ESLEME = ("`date` metnini `datetime.date.fromisoformat` ile tarihe çevirir (sabit girdi eşlemesi), `getweeknumber(tarih)` "
          "çağırır ve dönen tamsayıyı verir.")
BEKLENEN_EK = ""
ACIKLAMA = ("khal getweeknumber işleviyle bir tarihin ISO hafta numarasını verir. Bir günün yılın kaçıncı ISO haftasında "
            "olduğu gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir tarihin ISO hafta numarası khal takvim uygulamasının `getweeknumber` işleviyle bulunur. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: return iso week number for datetime.date object.

## İşlev

`date`, `YYYY-MM-DD` biçiminde tarihtir; `datetime.date` değerine çevrilip `getweeknumber(date)` çağrılır. Sonuç ISO
8601 hafta numarasıdır (tamsayı). Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Tarih miladi takvimdedir. Biçime uymayan ya da takvimde olmayan tarih `INVALID_INPUT` verir.
- Sonuç yalnız hafta numarasıdır; haftanın ait olduğu ISO yılı verilmez."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["date"],
                "properties": {"date": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}}}
SONUC_SEMASI = {"type": "integer"}
BOLUMLER = ["yil-ici"]
SINIRLAR = []
UCLAR = ["yil-donumu"]
KAPSAM = {
    "yil-ici": "Tarih kendi yılının ISO haftalarından birindedir.",
    "yil-donumu": ("Yılın ilk günleri önceki yılın son ISO haftasına düşebilir: 1 Ocak 2012 pazar günü 52. haftadadır, "
                   "2 Ocak 2012 pazartesi 1. haftadır."),
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}
VEKTORLER = [
    _v("2011-12-12", "typical", ["yil-ici"], {"date": "2011-12-12"}, 50),
    _v("2011-12-31", "typical", ["yil-ici"], {"date": "2011-12-31"}, 52),
    _v("2012-01-01", "edge", ["yil-donumu"], {"date": "2012-01-01"}, 52),
    _v("2012-01-02", "edge", ["yil-donumu"], {"date": "2012-01-02"}, 1),
    _g("gecersiz-fazla-alan", {"date": "2011-12-12", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {}),
    _g("gecersiz-tur", {"date": 20111212}),
    _g("gecersiz-bicim", {"date": "12.12.2011"}),
]
ORNEK_GECERLI = "2011-12-12"
ORNEK_GECERSIZ = "gecersiz-bicim"
OGRETI = "Sonuç, kaynak `getweeknumber` işlevinin aynı tarihle döndürdüğü ISO hafta numarasıdır (`date.isocalendar` ikinci öğesi)."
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
Girdi eşlemesi: date metni datetime.date.fromisoformat ile tarihe çevrilir."""
import datetime as dt
from khal.calendar_display import getweeknumber as islev
ORNEKLER = {k: {'date': k} for k in ('2011-12-12', '2011-12-31', '2012-01-01', '2012-01-02')}


def cagir(girdi):
    return islev(dt.date.fromisoformat(girdi['date']))


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
