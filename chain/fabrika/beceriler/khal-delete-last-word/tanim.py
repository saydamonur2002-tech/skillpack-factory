"""khal-delete-last-word: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-delete-last-word"
SURUM = "1.1.0"
SEMBOL = "delete_last_word"
MODUL = "khal.ui.widgets"
KOD = ['khal/ui/widgets.py']
TEST = "tests/ui/test_widgets.py"
TEST_YERI = "`test_delete_last_word`"
KOPYA = 'khal/ui/widgets.py: satır 28, 40-48'
ESLEME = "`delete_last_word(**girdi)` çağırır ve dönen metni verir."
BEKLENEN_EK = "Vektörler testteki listenin on üç satırıdır. "
ACIKLAMA = ("khal delete_last_word işleviyle bir metnin sonundan verilen sayıda sözcüğü siler. Düzenlenen bir satırda son "
            "sözcüğün ya da son birkaç sözcüğün silinmesi gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metnin sonundaki sözcükler khal takvim uygulamasının `delete_last_word` işleviyle silinir. Paket yalnız bu işi yapar;
ekran ya da klavye kullanmaz, kısaltılmış metni döndürür.

Kaynak dosyadaki açıklama: delete last `number` of words from text.

## İşlev

Girdi alanları işlevin argümanlarıdır; çağrı `delete_last_word(text, number)` biçimindedir. `number` silinecek sözcük
sayısıdır; verilmezse kaynak işlevin varsayılanı 1'dir. Harf, rakam ve alt çizgi dizileri birer sözcüktür; boşluk
olmayan öteki her karakter tek başına bir sözcük sayılır. Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Her adımda önce sondaki boşluklar silinir. Metin boşalırsa sonuç boş metindir."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["text"],
                "properties": {"text": {"type": "string"}, "number": {"type": "integer"}}}
SONUC_SEMASI = {"type": "string"}
OGRETI = ("Sonuç, kaynak `delete_last_word` işlevinin aynı argümanlarla döndürdüğü metindir: her adımda sondaki boşluklar "
          "atılır, sonra sondan sıradaki sözcüğün uzunluğu kadar karakter silinir.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-delete-last-word (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['cok-sozcuk-silme', 'tek-sozcuk-silme']

SINIRLAR = ['bos-metin']

UCLAR = ['noktalama-ayirici', 'sondaki-bosluk']

KAPSAM = {'cok-sozcuk-silme': 'number 1 değerinden büyüktür; metnin sonundan o sayıda sözcük silinir.',
 'tek-sozcuk-silme': 'number 1 değerindedir; metnin sonundan bir sözcük silinir.',
 'bos-metin': 'text boş metindir (uzunluk 0); sonuç yine boş metindir.',
 'noktalama-ayirici': 'Metnin son sözcüğü noktalama işaretiyle biter ya da ondan bir noktalama işaretiyle ayrılır; noktalama da sözcük sınırı '
                      'sayılır.',
 'sondaki-bosluk': 'Metin bir ya da daha çok boşlukla biter; sondaki boşluklar önlerindeki sözcükle birlikte silinir.'}

BOS_GEREKCE = {}

VEKTORLER = [{'id': 'delete-last-word-01',
  'case': 'edge',
  'covers': ['noktalama-ayirici', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-01',
  'input': {'text': 'Fü1ü  Bär!', 'number': 1},
  'expected': 'Fü1ü  Bär'},
 {'id': 'delete-last-word-02',
  'case': 'typical',
  'covers': ['tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-02',
  'input': {'text': 'Füü Bär1', 'number': 1},
  'expected': 'Füü '},
 {'id': 'delete-last-word-03',
  'case': 'typical',
  'covers': ['tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-03',
  'input': {'text': 'Füü1 Bär1', 'number': 1},
  'expected': 'Füü1 '},
 {'id': 'delete-last-word-04',
  'case': 'typical',
  'covers': ['tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-04',
  'input': {'text': ' Füü Bär', 'number': 1},
  'expected': ' Füü '},
 {'id': 'delete-last-word-05',
  'case': 'edge',
  'covers': ['noktalama-ayirici', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-05',
  'input': {'text': 'Füü Bär.Füü', 'number': 1},
  'expected': 'Füü Bär.'},
 {'id': 'delete-last-word-06',
  'case': 'edge',
  'covers': ['noktalama-ayirici', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-06',
  'input': {'text': 'Füü Bär.(Füü)', 'number': 1},
  'expected': 'Füü Bär.(Füü'},
 {'id': 'delete-last-word-07',
  'case': 'edge',
  'covers': ['sondaki-bosluk', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-07',
  'input': {'text': 'Füü ', 'number': 1},
  'expected': ''},
 {'id': 'delete-last-word-08',
  'case': 'edge',
  'covers': ['sondaki-bosluk', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-08',
  'input': {'text': 'Füü  ', 'number': 1},
  'expected': ''},
 {'id': 'delete-last-word-09',
  'case': 'typical',
  'covers': ['tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-09',
  'input': {'text': 'Füü', 'number': 1},
  'expected': ''},
 {'id': 'delete-last-word-10',
  'case': 'boundary',
  'covers': ['bos-metin', 'tek-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-10',
  'input': {'text': '', 'number': 1},
  'expected': ''},
 {'id': 'delete-last-word-11',
  'case': 'typical',
  'covers': ['cok-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-11',
  'input': {'text': 'Füü Bär.(Füü)', 'number': 3},
  'expected': 'Füü Bär.'},
 {'id': 'delete-last-word-12',
  'case': 'typical',
  'covers': ['cok-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-12',
  'input': {'text': 'Füü Bär1', 'number': 2},
  'expected': ''},
 {'id': 'delete-last-word-13',
  'case': 'typical',
  'covers': ['cok-sozcuk-silme'],
  'oracle': 'upstream:delete-last-word-13',
  'input': {'text': 'Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy '
                    'eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam '
                    'volest.',
            'number': 10},
  'expected': 'Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod '
              'tempor invidunt ut labore '},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'text': 'Füü Bär1', 'number': 1, 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'number': 1}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'text': 'Füü Bär1', 'number': '1'}}]

ORNEK_GECERLI = 'delete-last-word-02'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-delete-last-word: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.ui.widgets.delete_last_word` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `delete_last_word(**girdi)`; khal testindeki konumsal argümanlar sırasıyla `text`, `number` alanlarıdır. Çıktı eşlemesi yoktur; dönen metin aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.ui.widgets import delete_last_word

ORNEKLER = {'delete-last-word-01': {'text': 'Fü1ü  Bär!', 'number': 1},
 'delete-last-word-02': {'text': 'Füü Bär1', 'number': 1},
 'delete-last-word-03': {'text': 'Füü1 Bär1', 'number': 1},
 'delete-last-word-04': {'text': ' Füü Bär', 'number': 1},
 'delete-last-word-05': {'text': 'Füü Bär.Füü', 'number': 1},
 'delete-last-word-06': {'text': 'Füü Bär.(Füü)', 'number': 1},
 'delete-last-word-07': {'text': 'Füü ', 'number': 1},
 'delete-last-word-08': {'text': 'Füü  ', 'number': 1},
 'delete-last-word-09': {'text': 'Füü', 'number': 1},
 'delete-last-word-10': {'text': '', 'number': 1},
 'delete-last-word-11': {'text': 'Füü Bär.(Füü)', 'number': 3},
 'delete-last-word-12': {'text': 'Füü Bär1', 'number': 2},
 'delete-last-word-13': {'text': 'Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed '
                                 'diam nonumy eirmod tempor invidunt ut labore et dolore magna '
                                 'aliquyam erat, sed diam volest.',
                         'number': 10}}


def cagir(girdi):
    return delete_last_word(**girdi)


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
