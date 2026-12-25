"""khal-find-last-reset: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-find-last-reset"
SURUM = "1.1.0"
SEMBOL = "find_last_reset"
MODUL = "khal.utils"
KOD = ['khal/utils.py']
TEST = "tests/utils_test.py"
TEST_YERI = "`test_last_reset`"
KOPYA = 'khal/utils.py: satır 28, 55, 62-68'
ESLEME = "`find_last_reset(**girdi)` çağırır ve dönen demeti (tuple) listeye çevirir (sabit çıktı eşlemesi)."
BEKLENEN_EK = ""
ACIKLAMA = ("khal find_last_reset işleviyle bir metindeki son ANSI sıfırlama kodunun (ESC[0m) yerini bulur: başlangıç, bitiş ve kodun kendisi. "
            "ANSI renk kodlu bir terminal satırında son kodun konumu gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metindeki son ANSI sıfırlama kodu (ESC[0m) khal takvim uygulamasının `find_last_reset` işleviyle bulunur. Paket yalnız bu işi yapar.

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `find_last_reset(string)` biçimindedir. Sonuç üç öğeli dizidir: eşleşmenin
başlangıç konumu, bitiş konumu ve eşleşen kod metni. Konumlar karakter sayısıdır, 0'dan başlar; bitiş dışarıda kalır.
Hesap kodu khal deposundaki tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Metinde aranan kod yoksa sonuç `[-2, -1, ""]` olur."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["string"],
                "properties": {"string": {"type": "string"}}}
SONUC_SEMASI = {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": ["integer", "string"]}}
OGRETI = "Sonuç, kaynak `find_last_reset` işlevinin aynı metinle döndürdüğü üçlüdür: son eşleşmenin başı, sonu ve metni."
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-find-last-reset (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['sifirlama-icermeyen', 'sifirlama-iceren']

SINIRLAR = []

UCLAR = ['art-arda-sifirlama']

KAPSAM = {'sifirlama-icermeyen': 'string hiç sıfırlama kodu içermez; sonuç [-2, -1, boş metin] olur.',
 'sifirlama-iceren': 'string en az bir ANSI sıfırlama kodu (ESC[0m) içerir; sonuç son kodun başlangıcı, bitişi ve metnidir.',
 'art-arda-sifirlama': 'Metin art arda iki sıfırlama koduyla biter; yalnız sonuncusunun konumu verilir.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sınır değeri göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'weekheader',
  'case': 'typical',
  'covers': ['sifirlama-iceren'],
  'oracle': 'upstream:weekheader',
  'input': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
  'expected': [31, 35, '\x1b[0m']},
 {'id': 'today-line',
  'case': 'edge',
  'covers': ['art-arda-sifirlama', 'sifirlama-iceren'],
  'oracle': 'upstream:today-line',
  'input': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
  'expected': [13, 17, '\x1b[0m']},
 {'id': 'calendarline',
  'case': 'typical',
  'covers': ['sifirlama-iceren'],
  'oracle': 'upstream:calendarline',
  'input': {'string': '\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m 2\x1b[0m '
                      '\x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m \x1b[32m '
                      '6\x1b[0m'},
  'expected': [99, 103, '\x1b[0m']},
 {'id': 'hello-world',
  'case': 'typical',
  'covers': ['sifirlama-icermeyen'],
  'oracle': 'upstream:hello-world',
  'input': {'string': 'Hello World'},
  'expected': [-2, -1, '']},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'string': 'Hello World', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'string': 0}}]

ORNEK_GECERLI = 'hello-world'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-find-last-reset: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.utils.find_last_reset` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `find_last_reset(**girdi)`. Çıktı eşlemesi: dönen üç öğeli demet `list(...)` ile listeye çevrilir.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.utils import find_last_reset

ORNEKLER = {'weekheader': {'string': '\x1b[1m    Mo Tu We Th Fr Sa Su   \x1b[0m'},
 'today-line': {'string': '\x1b[1mToday\x1b[0m\x1b[0m'},
 'calendarline': {'string': '\x1b[1mNov \x1b[0m\x1b[1;33m31\x1b[0m \x1b[32m 1\x1b[0m \x1b[1;33m '
                            '2\x1b[0m \x1b[1;33m 3\x1b[0m \x1b[1;33m 4\x1b[0m \x1b[32m 5\x1b[0m '
                            '\x1b[32m 6\x1b[0m'},
 'hello-world': {'string': 'Hello World'}}


def cagir(girdi):
    return list(find_last_reset(**girdi))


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
