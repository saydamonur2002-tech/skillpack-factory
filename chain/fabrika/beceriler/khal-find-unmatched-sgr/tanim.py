"""khal-find-unmatched-sgr: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-find-unmatched-sgr"
SURUM = "1.1.0"
SEMBOL = "find_unmatched_sgr"
MODUL = "khal.utils"
KOD = ['khal/utils.py']
TEST = "tests/utils_test.py"
TEST_YERI = "`test_find_unmatched_sgr`"
KOPYA = 'khal/utils.py: satır 28, 33, 55-59, 62-68, 71-77, 80-86'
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
OGRETI = ("Sonuç, kaynak `find_unmatched_sgr` işlevinin aynı metinle döndürdüğü değerdir: son SGR kodunun konumu son "
          "sıfırlama kodunun konumundan büyükse o kod, değilse `null`.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-find-unmatched-sgr (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['kapatilmamis-sgr', 'kapatilmis-sgr']

SINIRLAR = []

UCLAR = ['sifirlamadan-sonra-acik']

KAPSAM = {'kapatilmamis-sgr': 'string içindeki son SGR kodundan sonra sıfırlama kodu yoktur; sonuç o SGR kodunun metnidir.',
 'kapatilmis-sgr': 'string içindeki her SGR kodundan sonra bir sıfırlama kodu gelir; sonuç null olur.',
 'sifirlamadan-sonra-acik': 'Metinde bir sıfırlama kodu vardır ama ondan sonra yeni bir SGR kodu açılmıştır; sonuç null değil, sonradan açılan '
                            'koddur.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sınır değeri göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'weekheader',
  'case': 'typical',
  'covers': ['kapatilmis-sgr'],
  'oracle': 'upstream:weekheader',
  'input': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
  'expected': None},
 {'id': 'today-line',
  'case': 'typical',
  'covers': ['kapatilmis-sgr'],
  'oracle': 'upstream:today-line',
  'input': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
  'expected': None},
 {'id': 'calendarline',
  'case': 'typical',
  'covers': ['kapatilmis-sgr'],
  'oracle': 'upstream:calendarline',
  'input': {'string': '\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m '
                      '\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m '
                      '6\x1b[0m'},
  'expected': None},
 {'id': 'red-hello-world',
  'case': 'typical',
  'covers': ['kapatilmamis-sgr'],
  'oracle': 'upstream:red-hello-world',
  'input': {'string': '\x1b[31mHello World'},
  'expected': '\x1b[31m'},
 {'id': 'red-hello-reset-green-world',
  'case': 'edge',
  'covers': ['kapatilmamis-sgr', 'sifirlamadan-sonra-acik'],
  'oracle': 'upstream:red-hello-reset-green-world',
  'input': {'string': '\x1b[31mHello\x1b[0m \x1b[32mWorld'},
  'expected': '\x1b[32m'},
 {'id': 'foo-bold-red-bar',
  'case': 'typical',
  'covers': ['kapatilmamis-sgr'],
  'oracle': 'upstream:foo-bold-red-bar',
  'input': {'string': 'foo\x1b[1;31mbar'},
  'expected': '\x1b[1;31m'},
 {'id': 'reset-foo-bold-red',
  'case': 'edge',
  'covers': ['kapatilmamis-sgr', 'sifirlamadan-sonra-acik'],
  'oracle': 'upstream:reset-foo-bold-red',
  'input': {'string': '\x1b[0mfoo\x1b[1;31m'},
  'expected': '\x1b[1;31m'},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'string': 'Hello World', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'string': 0}}]

ORNEK_GECERLI = 'red-hello-world'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-find-unmatched-sgr: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.utils.find_unmatched_sgr` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `find_unmatched_sgr(**girdi)`. Çıktı eşlemesi yoktur; dönen değer aynen yazılır (None, JSON null olur).
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.utils import find_unmatched_sgr

ORNEKLER = {'weekheader': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
 'today-line': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
 'calendarline': {'string': '\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m '
                            '2\x1b[0m \x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m '
                            '\x1b[32m 6\x1b[0m'},
 'red-hello-world': {'string': '\x1b[31mHello World'},
 'red-hello-reset-green-world': {'string': '\x1b[31mHello\x1b[0m \x1b[32mWorld'},
 'foo-bold-red-bar': {'string': 'foo\x1b[1;31mbar'},
 'reset-foo-bold-red': {'string': '\x1b[0mfoo\x1b[1;31m'}}


def cagir(girdi):
    return find_unmatched_sgr(**girdi)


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
