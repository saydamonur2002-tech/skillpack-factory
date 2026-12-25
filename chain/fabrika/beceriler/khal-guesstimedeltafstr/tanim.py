"""khal-guesstimedeltafstr: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-guesstimedeltafstr"
SURUM = "1.1.0"
SEMBOL = "guesstimedeltafstr"
MODUL = "khal.parse_datetime"
KOD = ['khal/parse_datetime.py', 'khal/exceptions.py']
TEST = "tests/parse_datetime_test.py"
TEST_YERI = "`TestGuessTimedeltafstr`"
KOPYA = 'khal/exceptions.py: satır 23-26, 29-32, 35-36; khal/parse_datetime.py: satır 25, 27, 286-321'
ESLEME = ("`guesstimedeltafstr(**girdi)` çağırır ve dönen `datetime.timedelta` için `total_seconds()` değerini verir "
          "(sabit çıktı eşlemesi).")
BEKLENEN_EK = ""
ACIKLAMA = ("khal guesstimedeltafstr işleviyle '1h 15m' gibi bir süre metnini çözer ve süreyi toplam saniye olarak verir. "
            "Gün, saat, dakika, saniye birimleriyle yazılmış bir süre metninin khal kurallarıyla okunması gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir süre metni khal takvim uygulamasının `guesstimedeltafstr` işleviyle çözülür. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: parses a timedelta from a string. `delta_string`: string encoding time-delta, e.g. '1h 15m'.

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `guesstimedeltafstr(delta_string)` biçimindedir. İşlev `datetime.timedelta`
döndürür; `result` bu sürenin `total_seconds()` değeridir (saniye, sayı). Hesap kodu khal deposundaki tanımların
değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Metin işaretli ya da işaretsiz tamsayı ve birim çiftlerinden oluşur. Kaynak kodun tanıdığı birimler: `d`, `day`, `days`,
  `h`, `hour`, `hours`, `m`, `min`, `minute`, `minutes`, `s`, `sec`, `second`, `seconds`; büyük küçük harf ayrılmaz.
- Tanınmayan birim ya da sayıyla başlamayan metin `INVALID_INPUT` verir (kaynak işlev `ValueError` atar).
- Sonuç birimi saniyedir."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["delta_string"],
                "properties": {"delta_string": {"type": "string"}}}
SONUC_SEMASI = {"type": "number"}
OGRETI = ("Sonuç, kaynak `guesstimedeltafstr` işlevinin aynı metinle döndürdüğü sürenin toplam saniyesidir. Her sayı kendi "
          "birimiyle süreye çevrilir ve parçalar toplanır: gün 86400, saat 3600, dakika 60 saniyedir.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-guesstimedeltafstr (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['cok-bilesen', 'tek-bilesen']

SINIRLAR = []

UCLAR = ['bitisik-yazim', 'tekrarlanan-birim']

KAPSAM = {'cok-bilesen': 'delta_string birden çok sayı-birim bileşeni içerir ve sonuç bileşenlerin işaretli toplamıdır, örneğin 1d -3H 10min.',
 'tek-bilesen': 'delta_string tek bir sayı ve birimden oluşur (başında + ya da - işareti olabilir), örneğin 10m.',
 'bitisik-yazim': 'Bileşenler arada boşluk olmadan bitişik yazılmıştır (1D-3hour10m); yine ayrı bileşenler olarak çözülür.',
 'tekrarlanan-birim': 'Aynı birim farklı yazımlarla birden çok kez geçer (10min 10minutes); değerler toplanır.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sayısal ya da uzunluk sınırı göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'single',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:single',
  'input': {'delta_string': '10m'},
  'expected': 600.0},
 {'id': 'seconds',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:seconds',
  'input': {'delta_string': '10s'},
  'expected': 10.0},
 {'id': 'single-plus',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:single-plus',
  'input': {'delta_string': '+10m'},
  'expected': 600.0},
 {'id': 'seconds-plus',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:seconds-plus',
  'input': {'delta_string': '+10s'},
  'expected': 10.0},
 {'id': 'days-plus',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:days-plus',
  'input': {'delta_string': '+10days'},
  'expected': 864000.0},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['tek-bilesen'],
  'oracle': 'upstream:negative',
  'input': {'delta_string': '-10m'},
  'expected': -600.0},
 {'id': 'multi',
  'case': 'typical',
  'covers': ['cok-bilesen'],
  'oracle': 'upstream:multi',
  'input': {'delta_string': ' 1d -3H 10min '},
  'expected': 76200.0},
 {'id': 'multi-plus',
  'case': 'typical',
  'covers': ['cok-bilesen'],
  'oracle': 'upstream:multi-plus',
  'input': {'delta_string': ' 1d +3H 10min '},
  'expected': 97800.0},
 {'id': 'multi-plus-minus',
  'case': 'typical',
  'covers': ['cok-bilesen'],
  'oracle': 'upstream:multi-plus-minus',
  'input': {'delta_string': '+1d -3H 10min '},
  'expected': 76200.0},
 {'id': 'multi-nospace',
  'case': 'edge',
  'covers': ['bitisik-yazim', 'cok-bilesen'],
  'oracle': 'upstream:multi-nospace',
  'input': {'delta_string': '1D-3hour10m'},
  'expected': 76200.0},
 {'id': 'garbage',
  'case': 'invalid',
  'oracle': 'upstream:garbage',
  'input': {'delta_string': '10mbar'}},
 {'id': 'moregarbage',
  'case': 'invalid',
  'oracle': 'upstream:moregarbage',
  'input': {'delta_string': 'foo10m'}},
 {'id': 'same',
  'case': 'edge',
  'covers': ['cok-bilesen', 'tekrarlanan-birim'],
  'oracle': 'upstream:same',
  'input': {'delta_string': '10min 10minutes'},
  'expected': 1200.0},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'delta_string': '10m', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'delta_string': 10}}]

ORNEK_GECERLI = 'single'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-guesstimedeltafstr: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.parse_datetime.guesstimedeltafstr` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `guesstimedeltafstr(**girdi)`. Çıktı eşlemesi: dönen `datetime.timedelta` değerinin `total_seconds()` sonucu (saniye).
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.parse_datetime import guesstimedeltafstr

ORNEKLER = {'single': {'delta_string': '10m'},
 'seconds': {'delta_string': '10s'},
 'single-plus': {'delta_string': '+10m'},
 'seconds-plus': {'delta_string': '+10s'},
 'days-plus': {'delta_string': '+10days'},
 'negative': {'delta_string': '-10m'},
 'multi': {'delta_string': ' 1d -3H 10min '},
 'multi-plus': {'delta_string': ' 1d +3H 10min '},
 'multi-plus-minus': {'delta_string': '+1d -3H 10min '},
 'multi-nospace': {'delta_string': '1D-3hour10m'},
 'garbage': {'delta_string': '10mbar'},
 'moregarbage': {'delta_string': 'foo10m'},
 'same': {'delta_string': '10min 10minutes'}}


def cagir(girdi):
    return guesstimedeltafstr(**girdi).total_seconds()


sys.stdout.reconfigure(encoding="utf-8")
for kimlik, girdi in ORNEKLER.items():
    try:
        sonuc = cagir(girdi)
    except Exception as hata:
        print(kimlik, type(hata).__name__)
    else:
        print(kimlik, repr(sonuc))
'''
# ---- Tasarım (yürütücü oturum): köken ve lisans kaydı
BEKLENEN_MD = f"""# Beklenen sonuçlar

Girdiler khal'ın kendi testindeki örneklerdir (`{TEST}`, {TEST_YERI}; kopyası references/upstream/{TEST}).
Beklenen değerler khal 0.13.0 (commit {COMMIT}) üzerinde gerçek `{MODUL}.{SEMBOL}` sembolünün ayrı süreçte doğrudan
çağrısından, beceri koşusundan önce alınmıştır (references/upstream-oracle.py) ve aynı testteki beklenen değerlerle
uyuşur. {BEKLENEN_EK}`gecersiz-…` girdileri girdi şemasına dayanır.
"""
KAYNAK = (f"Kopyalanan tanımlar: {KOPYA}. Etiket: v0.13.0. Kıyas betiğinin çağırdığı PyPI khal==0.13.0 dağıtımındaki "
          f"{', '.join(KOD)} baytları commit ile aynıdır.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/khal-{COMMIT}",
    "repository": "https://github.com/pimutils/khal",
    "commit": COMMIT,
    "entry_path": KOD[0],
    "symbol": SEMBOL,
    "calisma_yolu": ("kopyalanan tanımlar tool/main.py içinde çalışır; khal dağıtımı kurulmaz ve çalışma zamanı "
                     "bağımlılığı değildir."),
    "kiyas_ortami": "PyPI khal==0.13.0 kurulu Python 3.12 ortamında",
    "kopya_yollari": ["tool/main.py"],
    "esleme": (f"perform, {ESLEME} Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı. "
               "Pakete ait tek kod `perform` işlevidir ve yalnız girdi-çıktı uyarlaması yapar."),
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
        "Kopyalanan tanımlar tool/main.py içindedir ve değiştirilmemiştir. Değişmemiş kaynak dosyalar references/upstream/ "
        "altında, lisans metni licenses/khal-COPYING içindedir.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
