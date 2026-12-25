"""khal-get-weekday-occurrence: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-get-weekday-occurrence"
SURUM = "1.1.0"
SEMBOL = "get_weekday_occurrence"
MODUL = "khal.utils"
KOD = ['khal/utils.py']
TEST = "tests/utils_test.py"
TEST_YERI = "`test_get_weekday_occurrence`"
KOPYA = 'khal/utils.py: satır 25, 107-113'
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
OGRETI = ("Sonuç, kaynak `get_weekday_occurrence` işlevinin aynı tarihle döndürdüğü ikilidir: hafta günü ve "
          "`1 + (gün - 1) // 7` ile bulunan sıra.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-get-weekday-occurrence (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['ay-ici-tarih']

SINIRLAR = ['ay-ilk-gunu', 'ay-son-gunu', 'tekrar-gecisi']

UCLAR = []

KAPSAM = {'ay-ici-tarih': 'day, YYYY-MM-DD biçiminde geçerli bir takvim tarihidir; sonuç [hafta günü (pazartesi 0), o hafta gününün ay içindeki sırası] '
                 'çiftidir.',
 'ay-ilk-gunu': 'day ayın 1. günüdür; sıra 1 olur (2017-03-01, 2017-05-01).',
 'ay-son-gunu': 'day ayın son günüdür (2017-03-31); 31 günlük ayda sıra 5 olur.',
 'tekrar-gecisi': 'Sıranın arttığı yedi günlük eşik: ayın 7. günü hâlâ 1., 8. günü 2. tekrardır; 28. gün 4., 29. gün 5. tekrardır.'}

BOS_GEREKCE = {'known_edge_cases': 'khal testleri ilan edilen sınırlar dışında ayrı bir tuzak göstermez; tarih-saat (datetime) örnekleri sözleşmenin girdi '
                     'eşlemesiyle aynı günün tarihine iner.'}

VEKTORLER = [{'id': '2017-03-01',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'ay-ilk-gunu'],
  'oracle': 'upstream:2017-03-01',
  'input': {'day': '2017-03-01'},
  'expected': [2, 1]},
 {'id': '2017-03-02',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-02',
  'input': {'day': '2017-03-02'},
  'expected': [3, 1]},
 {'id': '2017-03-03',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-03',
  'input': {'day': '2017-03-03'},
  'expected': [4, 1]},
 {'id': '2017-03-04',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-04',
  'input': {'day': '2017-03-04'},
  'expected': [5, 1]},
 {'id': '2017-03-05',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-05',
  'input': {'day': '2017-03-05'},
  'expected': [6, 1]},
 {'id': '2017-03-06',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-06',
  'input': {'day': '2017-03-06'},
  'expected': [0, 1]},
 {'id': '2017-03-07',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-03-07',
  'input': {'day': '2017-03-07'},
  'expected': [1, 1]},
 {'id': '2017-03-08',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-03-08',
  'input': {'day': '2017-03-08'},
  'expected': [2, 2]},
 {'id': '2017-03-09',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-09',
  'input': {'day': '2017-03-09'},
  'expected': [3, 2]},
 {'id': '2017-03-10',
  'case': 'typical',
  'covers': ['ay-ici-tarih'],
  'oracle': 'upstream:2017-03-10',
  'input': {'day': '2017-03-10'},
  'expected': [4, 2]},
 {'id': '2017-03-31',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'ay-son-gunu'],
  'oracle': 'upstream:2017-03-31',
  'input': {'day': '2017-03-31'},
  'expected': [4, 5]},
 {'id': '2017-05-01',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'ay-ilk-gunu'],
  'oracle': 'upstream:2017-05-01',
  'input': {'day': '2017-05-01'},
  'expected': [0, 1]},
 {'id': '2017-05-07',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-05-07',
  'input': {'day': '2017-05-07'},
  'expected': [6, 1]},
 {'id': '2017-05-08',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-05-08',
  'input': {'day': '2017-05-08'},
  'expected': [0, 2]},
 {'id': '2017-05-28',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-05-28',
  'input': {'day': '2017-05-28'},
  'expected': [6, 4]},
 {'id': '2017-05-29',
  'case': 'boundary',
  'covers': ['ay-ici-tarih', 'tekrar-gecisi'],
  'oracle': 'upstream:2017-05-29',
  'input': {'day': '2017-05-29'},
  'expected': [0, 5]},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'day': '2017-03-01', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'day': 20170301}},
 {'id': 'gecersiz-desen', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'day': '01.03.2017'}}]

ORNEK_GECERLI = '2017-03-02'

ORNEK_GECERSIZ = 'gecersiz-desen'

ORACLE_BETIK = r'''"""khal-get-weekday-occurrence: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.utils.get_weekday_occurrence` sembolü doğrudan çağrılır.
Girdi eşlemesi: `day` alanı YYYY-MM-DD metnidir, `get_weekday_occurrence(datetime.date.fromisoformat(girdi["day"]))`; khal testinde `dt.datetime(y, a, g)` olarak yazılan örnekler aynı günün tarihi olarak verilir. Çıktı eşlemesi: dönen iki öğeli demet `list(...)` ile listeye çevrilir.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import datetime
import sys

from khal.utils import get_weekday_occurrence

ORNEKLER = {'2017-03-01': {'day': '2017-03-01'},
 '2017-03-02': {'day': '2017-03-02'},
 '2017-03-03': {'day': '2017-03-03'},
 '2017-03-04': {'day': '2017-03-04'},
 '2017-03-05': {'day': '2017-03-05'},
 '2017-03-06': {'day': '2017-03-06'},
 '2017-03-07': {'day': '2017-03-07'},
 '2017-03-08': {'day': '2017-03-08'},
 '2017-03-09': {'day': '2017-03-09'},
 '2017-03-10': {'day': '2017-03-10'},
 '2017-03-31': {'day': '2017-03-31'},
 '2017-05-01': {'day': '2017-05-01'},
 '2017-05-07': {'day': '2017-05-07'},
 '2017-05-08': {'day': '2017-05-08'},
 '2017-05-28': {'day': '2017-05-28'},
 '2017-05-29': {'day': '2017-05-29'}}


def cagir(girdi):
    return list(get_weekday_occurrence(datetime.date.fromisoformat(girdi["day"])))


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
