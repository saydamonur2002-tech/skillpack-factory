"""khal-guesstimedeltafstr: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek guesstimedeltafstr çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
AD = "khal-guesstimedeltafstr"
SURUM = "1.0.0"
ACIKLAMA = ("khal guesstimedeltafstr işleviyle '1h 15m' gibi bir süre metnini çözer ve süreyi toplam saniye olarak verir. "
            "Gün, saat, dakika, saniye birimleriyle yazılmış bir süre metninin khal kurallarıyla okunması gerektiğinde seçilir.")
GOVDE = """## Görev

Bir süre metni khal takvim uygulamasının `guesstimedeltafstr` işleviyle çözülür. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: parses a timedelta from a string. `delta_string`: string encoding time-delta, e.g. '1h 15m'.

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `guesstimedeltafstr(delta_string)` biçimindedir. İşlev `datetime.timedelta`
döndürür; `result` bu sürenin `total_seconds()` değeridir (saniye, sayı). Hesap kodu khal deposundaki tanımların
değiştirilmemiş kopyasıdır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- Metin işaretli ya da işaretsiz tamsayı ve birim çiftlerinden oluşur. Kaynak kodun tanıdığı birimler: `d`, `day`, `days`,
  `h`, `hour`, `hours`, `m`, `min`, `minute`, `minutes`, `s`, `sec`, `second`, `seconds`; büyük küçük harf ayrılmaz.
- Tanınmayan birim ya da sayıyla başlamayan metin `INVALID_INPUT` verir (kaynak işlev `ValueError` atar).
- Sonuç birimi saniyedir. Saat, saat dilimi ve yerel ayar kullanılmaz."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["delta_string"],
                "properties": {"delta_string": {"type": "string"}}}
SONUC_SEMASI = {"type": "number"}
GOMULU = []
BOLUMLER = ["tek-parca", "isaretli", "cok-parca"]
SINIRLAR = []
UCLAR = ["ayni-birim-yinelenir"]
KAPSAM = {
    "tek-parca": "Metin işaretsiz tek sayı ve birimden oluşur, örnek `10m`.",
    "isaretli": "Sayının önünde `+` ya da `-` vardır, örnek `+10days`, `-10m`.",
    "cok-parca": "Metin birden çok sayı ve birim çifti taşır, aralarında boşluk olabilir ya da olmayabilir; parçalar toplanır.",
    "ayni-birim-yinelenir": "Aynı birim birden çok kez yazılırsa değerleri toplanır, örnek `10min 10minutes`.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}


def _v(kimlik, case, covers, metin, beklenen=None):
    v = {"id": kimlik, "case": case, "covers": covers, "oracle": f"upstream:{kimlik}", "input": {"delta_string": metin}}
    if case != "invalid":
        v["expected"] = beklenen
    return v


# Girdiler tests/parse_datetime_test.py, TestGuessTimedeltafstr sınıfındaki örneklerdir (test adı = kimlik).
VEKTORLER = [
    _v("test-single", "typical", ["tek-parca"], "10m", 600),
    _v("test-seconds", "typical", ["tek-parca"], "10s", 10),
    _v("test-single-plus", "typical", ["isaretli"], "+10m", 600),
    _v("test-seconds-plus", "typical", ["isaretli"], "+10s", 10),
    _v("test-days-plus", "typical", ["isaretli"], "+10days", 864000),
    _v("test-negative", "typical", ["isaretli"], "-10m", -600),
    _v("test-multi", "typical", ["cok-parca", "isaretli"], " 1d -3H 10min ", 76200),
    _v("test-multi-plus", "typical", ["cok-parca", "isaretli"], " 1d +3H 10min ", 97800),
    _v("test-multi-plus-minus", "typical", ["cok-parca", "isaretli"], "+1d -3H 10min ", 76200),
    _v("test-multi-nospace", "typical", ["cok-parca", "isaretli"], "1D-3hour10m", 76200),
    _v("test-same", "edge", ["ayni-birim-yinelenir", "cok-parca"], "10min 10minutes", 1200),
    _v("test-garbage", "invalid", [], "10mbar"),
    _v("test-moregarbage", "invalid", [], "foo10m"),
    {"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {"delta_string": "10m", "ek_alan": 1}},
    {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"delta_string": 10}},
]
ORNEK_GECERLI = "test-single"
ORNEK_GECERSIZ = "test-garbage"
DOGRULUK = "sozlesme"
BEKLENEN_MD = f"""# Beklenen sonuçlar

`test-…` girdileri khal'ın kendi testindeki örneklerdir (`tests/parse_datetime_test.py`, `TestGuessTimedeltafstr`; kopyası
references/upstream/tests/parse_datetime_test.py). Beklenen değerler khal 0.13.0 (commit {COMMIT}) üzerinde gerçek
`khal.parse_datetime.guesstimedeltafstr` sembolünün ayrı süreçte doğrudan çağrısından, beceri koşusundan önce alınmıştır
(references/upstream-oracle.py). Aynı testteki `datetime.timedelta` sabitleriyle uyuşur: örneğin `test-multi` için
`timedelta(days=1, hours=-3, minutes=10)` = 76200 saniye. `test-garbage` ve `test-moregarbage` kaynakta `ValueError`
atar. `gecersiz-…` girdileri girdi şemasına dayanır.
"""
KAYNAK = ("Kopyalanan tanımlar: khal/parse_datetime.py: satır 25 ve 27 (içe aktarmalar), satır 286-321 (guesstimedeltafstr); "
          "khal/exceptions.py: satır 23-36 (Error, FatalError, DateTimeParseError). Etiket: v0.13.0. Bu pakette khal wheel'i "
          "kurulmaz ve çalışma zamanı bağımlılığı değildir; kod tool/main.py içindedir. Kıyas betiği PyPI khal==0.13.0 kurulu "
          "ayrı bir ortamda çalışır; o dağıtımdaki khal/parse_datetime.py ve khal/exceptions.py baytları commit ile aynıdır.")
OGRETI = ("Sonuç, kaynak `guesstimedeltafstr` işlevinin aynı metinle döndürdüğü sürenin toplam saniyesidir. Her sayı kendi "
          "birimiyle süreye çevrilir ve parçalar toplanır: gün 86400, saat 3600, dakika 60 saniyedir.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/khal-{COMMIT}",
    "repository": "https://github.com/pimutils/khal",
    "commit": COMMIT,
    "entry_path": "khal/parse_datetime.py",
    "symbol": "guesstimedeltafstr",
    "esleme": ("perform, `guesstimedeltafstr(**girdi)` çağırır ve dönen `datetime.timedelta` için `total_seconds()` değerini "
               "verir (sabit çıktı eşlemesi). Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları "
               "alınmadı. Pakete ait tek kod `perform` işlevidir."),
    "files": [
        {"upstream_path": "khal/parse_datetime.py", "role": "code"},
        {"upstream_path": "khal/exceptions.py", "role": "code"},
        {"upstream_path": "tests/parse_datetime_test.py", "role": "test"},
        {"upstream_path": "COPYING", "role": "license", "package_path": "licenses/khal-COPYING"},
    ],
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
ORACLE_BETIK = '''"""Gerçek sembolün doğrudan çağrısı. Ortam: Python 3.12, PyPI khal==0.13.0 kurulu (commit
b467fc89840acba578f86a532208415ad1207404; khal/parse_datetime.py baytları commit ile aynı).
Çıktı eşlemesi: dönen datetime.timedelta için total_seconds()."""
from khal.parse_datetime import guesstimedeltafstr as islev
ORNEKLER = {
    'test-single': {'delta_string': '10m'},
    'test-seconds': {'delta_string': '10s'},
    'test-single-plus': {'delta_string': '+10m'},
    'test-seconds-plus': {'delta_string': '+10s'},
    'test-days-plus': {'delta_string': '+10days'},
    'test-negative': {'delta_string': '-10m'},
    'test-multi': {'delta_string': ' 1d -3H 10min '},
    'test-multi-plus': {'delta_string': ' 1d +3H 10min '},
    'test-multi-plus-minus': {'delta_string': '+1d -3H 10min '},
    'test-multi-nospace': {'delta_string': '1D-3hour10m'},
    'test-same': {'delta_string': '10min 10minutes'},
    'test-garbage': {'delta_string': '10mbar'},
    'test-moregarbage': {'delta_string': 'foo10m'},
}
for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(islev(**girdi).total_seconds()))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
