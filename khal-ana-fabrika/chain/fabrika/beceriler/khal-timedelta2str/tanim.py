"""khal-timedelta2str: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-timedelta2str"
SURUM = "1.0.0"
SEMBOL = "timedelta2str"
MODUL = "khal.parse_datetime"
KOD = ["khal/parse_datetime.py"]
TEST = "tests/parse_datetime_test.py"
TEST_YERI = "`TestTimeDelta2Str`"
KOPYA = "khal/parse_datetime.py: satır 25 (içe aktarma), satır 256-283 (timedelta2str)"
ESLEME = "girdi alanlarını `datetime.timedelta(**girdi)` ile süreye çevirir (sabit girdi eşlemesi) ve `timedelta2str(süre)` çağırır."
BEKLENEN_EK = ""
ACIKLAMA = ("khal timedelta2str işleviyle bir süreyi '5d 21h 9m 57s' biçiminde kısa metne çevirir. Gün, saat, dakika, saniye "
            "olarak verilen bir sürenin khal'ın yazım biçimiyle metne dökülmesi gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir süre khal takvim uygulamasının `timedelta2str` işleviyle metne çevrilir. Paket yalnız bu işi yapar.

## İşlev

Girdi alanları (`days`, `hours`, `minutes`, `seconds`; tamsayı) `datetime.timedelta` kurucusuna verilir ve çağrı
`timedelta2str(süre)` biçimindedir. Sonuç, sıfır olmayan gün, saat, dakika, saniye parçalarının `d`, `h`, `m`, `s`
ekleriyle boşlukla birleştirilmiş metnidir. Hesap kodu khal deposundaki tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Süre negatifse her parçanın başına `-` konur. Saniyenin altındaki kesirler yok sayılır (kaynak koddaki not)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "properties": {
    "days": {"type": "integer"}, "hours": {"type": "integer"}, "minutes": {"type": "integer"},
    "seconds": {"type": "integer"}}}
SONUC_SEMASI = {"type": "string"}
BOLUMLER = ["tek-birim", "cok-birim"]
SINIRLAR = []
UCLAR = ["eksi-sure"]
KAPSAM = {
    "tek-birim": "Süre tek birimle verilir ve tek parça yazılır, örnek 10 dakika için `10m`.",
    "cok-birim": "Süre birden çok alanla verilir; alanlar toplanır ve sonuç gün, saat, dakika, saniyeye ayrılır.",
    "eksi-sure": "Süre negatiftir; parçanın başına `-` gelir, örnek `-10m`.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}
VEKTORLER = [
    _v("test-single", "typical", ["tek-birim"], {"minutes": 10}, "10m"),
    _v("test-negative", "edge", ["eksi-sure", "tek-birim"], {"minutes": -10}, "-10m"),
    _v("test-days", "typical", ["tek-birim"], {"days": 2}, "2d"),
    _v("test-multi", "typical", ["cok-birim"], {"days": 6, "hours": -3, "minutes": 10, "seconds": -3}, "5d 21h 9m 57s"),
    _g("gecersiz-fazla-alan", {"minutes": 10, "ek_alan": 1}),
    _g("gecersiz-tur", {"minutes": "10"}),
]
ORNEK_GECERLI = "test-single"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `timedelta2str` işlevinin aynı süreyle döndürdüğü metindir. Toplam saniye gün, saat, dakika ve "
          "saniyeye bölünür; sıfır olan parça yazılmaz.")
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
Girdi eşlemesi: girdi alanları datetime.timedelta(**girdi) ile süreye çevrilir."""
import datetime as dt
from khal.parse_datetime import timedelta2str as islev
ORNEKLER = {
    'test-single': {'minutes': 10},
    'test-negative': {'minutes': -10},
    'test-days': {'days': 2},
    'test-multi': {'days': 6, 'hours': -3, 'minutes': 10, 'seconds': -3},
}


def cagir(girdi):
    return islev(dt.timedelta(**girdi))


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
