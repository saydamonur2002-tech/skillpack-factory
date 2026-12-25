"""khal-getweeknumber: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-getweeknumber"
SURUM = "1.1.0"
SEMBOL = "getweeknumber"
MODUL = "khal.calendar_display"
KOD = ['khal/calendar_display.py']
TEST = "tests/cal_display_test.py"
TEST_YERI = "`test_getweeknumber`"
KOPYA = 'khal/calendar_display.py: satır 23, 46-51'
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
OGRETI = "Sonuç, kaynak `getweeknumber` işlevinin aynı tarihle döndürdüğü ISO hafta numarasıdır (`date.isocalendar` ikinci öğesi)."
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-getweeknumber (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['takvim-tarihi']

SINIRLAR = ['iso-yil-siniri']

UCLAR = []

KAPSAM = {'takvim-tarihi': 'date, YYYY-MM-DD biçiminde geçerli bir takvim tarihidir; sonuç o tarihin ISO hafta numarasıdır.',
 'iso-yil-siniri': 'ISO hafta yılının değiştiği yer: 2012-01-01 hâlâ önceki yılın 52. haftasındadır, 2012-01-02 yeni yılın 1. haftasının ilk '
                   'günüdür.'}

BOS_GEREKCE = {'known_edge_cases': 'khal testinin gösterdiği tek tuzak (ocak başının önceki yılın haftasına düşmesi) ilan edilen iso-yil-siniri sınırının '
                     'kendisidir; ayrı uç durum yoktur.'}

VEKTORLER = [{'id': '2011-12-12',
  'case': 'typical',
  'covers': ['takvim-tarihi'],
  'oracle': 'upstream:2011-12-12',
  'input': {'date': '2011-12-12'},
  'expected': 50},
 {'id': '2011-12-31',
  'case': 'typical',
  'covers': ['takvim-tarihi'],
  'oracle': 'upstream:2011-12-31',
  'input': {'date': '2011-12-31'},
  'expected': 52},
 {'id': '2012-01-01',
  'case': 'boundary',
  'covers': ['iso-yil-siniri', 'takvim-tarihi'],
  'oracle': 'upstream:2012-01-01',
  'input': {'date': '2012-01-01'},
  'expected': 52},
 {'id': '2012-01-02',
  'case': 'boundary',
  'covers': ['iso-yil-siniri', 'takvim-tarihi'],
  'oracle': 'upstream:2012-01-02',
  'input': {'date': '2012-01-02'},
  'expected': 1},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'date': '2011-12-12', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'date': 20111212}},
 {'id': 'gecersiz-desen', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'date': '12.12.2011'}}]

ORNEK_GECERLI = '2011-12-12'

ORNEK_GECERSIZ = 'gecersiz-desen'

ORACLE_BETIK = r'''"""khal-getweeknumber: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.calendar_display.getweeknumber` sembolü doğrudan çağrılır.
Girdi eşlemesi: `date` alanı YYYY-MM-DD metnidir, `getweeknumber(datetime.date.fromisoformat(girdi["date"]))`. Çıktı eşlemesi yoktur; dönen tamsayı aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import datetime
import sys

from khal.calendar_display import getweeknumber

ORNEKLER = {'2011-12-12': {'date': '2011-12-12'},
 '2011-12-31': {'date': '2011-12-31'},
 '2012-01-01': {'date': '2012-01-01'},
 '2012-01-02': {'date': '2012-01-02'}}


def cagir(girdi):
    return getweeknumber(datetime.date.fromisoformat(girdi["date"]))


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
