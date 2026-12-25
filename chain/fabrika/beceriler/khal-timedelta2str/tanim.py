"""khal-timedelta2str: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-timedelta2str"
SURUM = "1.1.0"
SEMBOL = "timedelta2str"
MODUL = "khal.parse_datetime"
KOD = ['khal/parse_datetime.py']
TEST = "tests/parse_datetime_test.py"
TEST_YERI = "`TestTimeDelta2Str`"
KOPYA = 'khal/parse_datetime.py: satır 25, 256-283'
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
- Süre negatifse her parçanın başına `-` konur. Saniyenin altındaki kesirler yok sayılır (kaynak koddaki not).
- Alanlar `datetime.timedelta` aralığını aşarsa (yaklaşık bir milyar gün) yanıt `INTERNAL_ERROR`, çıkış kodu 3 olur."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "properties": {
    "days": {"type": "integer"}, "hours": {"type": "integer"}, "minutes": {"type": "integer"},
    "seconds": {"type": "integer"}}}
SONUC_SEMASI = {"type": "string"}
OGRETI = ("Sonuç, kaynak `timedelta2str` işlevinin aynı süreyle döndürdüğü metindir. Toplam saniye gün, saat, dakika ve "
          "saniyeye bölünür; sıfır olan parça yazılmaz.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-timedelta2str (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['cok-birim', 'tek-birim']

SINIRLAR = []

UCLAR = ['negatif-sure']

KAPSAM = {'cok-birim': 'Süre birden çok birime yayılır; sonuç gün, saat, dakika ve saniye parçalarının boşlukla ayrılmış dizisidir.',
 'tek-birim': 'Süre tek bir birimle ifade edilir (yalnız gün ya da yalnız dakika); sonuç tek parçadır, örneğin 10m ya da 2d.',
 'negatif-sure': 'Toplam süre sıfırdan küçüktür; sonuç başında eksi işaretiyle yazılır (-10m).'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sınır değeri göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'single',
  'case': 'typical',
  'covers': ['tek-birim'],
  'oracle': 'upstream:single',
  'input': {'minutes': 10},
  'expected': '10m'},
 {'id': 'negative',
  'case': 'edge',
  'covers': ['negatif-sure', 'tek-birim'],
  'oracle': 'upstream:negative',
  'input': {'minutes': -10},
  'expected': '-10m'},
 {'id': 'days',
  'case': 'typical',
  'covers': ['tek-birim'],
  'oracle': 'upstream:days',
  'input': {'days': 2},
  'expected': '2d'},
 {'id': 'multi',
  'case': 'typical',
  'covers': ['cok-birim'],
  'oracle': 'upstream:multi',
  'input': {'days': 6, 'hours': -3, 'minutes': 10, 'seconds': -3},
  'expected': '5d 21h 9m 57s'},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'minutes': 10, 'fazla': 1}},
 {'id': 'gecersiz-yanlis-tip', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'minutes': '10'}}]

ORNEK_GECERLI = 'single'

ORNEK_GECERSIZ = 'gecersiz-yanlis-tip'

ORACLE_BETIK = r'''"""khal-timedelta2str: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.parse_datetime.timedelta2str` sembolü doğrudan çağrılır.
Girdi eşlemesi: `days`, `hours`, `minutes`, `seconds` alanları süreye çevrilir, `timedelta2str(datetime.timedelta(**girdi))`. Çıktı eşlemesi yoktur; dönen metin aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import datetime
import sys

from khal.parse_datetime import timedelta2str

ORNEKLER = {'single': {'minutes': 10},
 'negative': {'minutes': -10},
 'days': {'days': 2},
 'multi': {'days': 6, 'hours': -3, 'minutes': 10, 'seconds': -3}}


def cagir(girdi):
    return timedelta2str(datetime.timedelta(**girdi))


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
