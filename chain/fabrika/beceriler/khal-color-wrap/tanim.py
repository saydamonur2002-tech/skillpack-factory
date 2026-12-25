"""khal-color-wrap: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-color-wrap"
SURUM = "1.1.0"
SEMBOL = "color_wrap"
MODUL = "khal.utils"
KOD = ['khal/utils.py']
TEST = "tests/utils_test.py"
TEST_YERI = "`test_color_wrap`, `test_color_wrap_256`, `test_color_wrap_multiple_colors_and_tabs`"
KOPYA = 'khal/utils.py: satır 28, 32-33, 53, 55-59, 62-68, 71-77, 80-86, 89-104'
ESLEME = "`color_wrap(**girdi)` çağırır ve dönen satır listesini verir."
BEKLENEN_EK = ("`test_color_wrap_multiple_colors_and_tabs` testinin beş satırı ayrı ayrı vektördür; test her satırı "
               "ayrı çağırıp sonuçları art arda ekler. ")
ACIKLAMA = ("khal color_wrap işleviyle ANSI renk kodlu bir metni verilen genişlikte satırlara böler; renk açık kalan satırı "
            "sıfırlama koduyla kapatır ve rengi sonraki satıra taşır. Renkli terminal metninin satırlara bölünmesi "
            "gerektiğinde seçilir.")
GOVDE = f"""## Görev

ANSI renk kodlu bir metin khal takvim uygulamasının `color_wrap` işleviyle satırlara bölünür. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: A variant of wrap that takes SGR codes (somewhat) into account. This doesn't actually adjust
the length, but makes sure that lines that enable some attribues also contain a RESET, and also adds that code to the
next line.

## İşlev

Girdi alanları işlevin argümanlarıdır; çağrı `color_wrap(text, width)` biçimindedir. `width` satır genişliğidir
(karakter); verilmezse kaynak işlevin varsayılanı 70'tir. Sonuç satırların dizisidir. Hesap kodu khal deposundaki
tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Genişlik ölçülürken renk kodları da karakter sayılır (kaynak koddaki not)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["text"],
                "properties": {"text": {"type": "string"}, "width": {"type": "integer"}}}
SONUC_SEMASI = {"type": "array", "items": {"type": "string"}}
OGRETI = ("Sonuç, kaynak `color_wrap` işlevinin aynı metin ve genişlikle döndürdüğü satırlardır. Metin `textwrap.wrap` ile "
          "bölünür; kapatılmamış renk kodu olan satıra sıfırlama kodu eklenir ve o renk kodu sonraki satırın başına konur.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-color-wrap (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['renkli-metin', 'renksiz-metin']

SINIRLAR = []

UCLAR = ['kapatilmamis-renk']

KAPSAM = {'renkli-metin': 'text en az bir ANSI SGR renk kodu içerir; renk satır sonunda kapatılır ve sonraki satırın başında yeniden açılır.',
 'renksiz-metin': 'text hiç ANSI kodu içermez; yalnız width genişliğinde satırlara bölünür.',
 'kapatilmamis-renk': 'text bir renk koduyla başlar ama sıfırlama kodu içermez; üretilen her satırın sonuna sıfırlama kodu eklenir.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sınır değeri göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'color-wrap',
  'case': 'typical',
  'covers': ['renkli-metin'],
  'oracle': 'upstream:color-wrap',
  'input': {'text': 'Lorem ipsum \x1b[31mdolor sit amet, consetetur sadipscing elitr, sed diam '
                    'nonumy\x1b[0m eirmod tempor',
            'width': 35},
  'expected': ['Lorem ipsum \x1b[31mdolor sit amet,\x1b[0m',
               '\x1b[31mconsetetur sadipscing elitr, sed\x1b[0m',
               '\x1b[31mdiam nonumy\x1b[0m eirmod tempor']},
 {'id': 'color-wrap-256',
  'case': 'typical',
  'covers': ['renkli-metin'],
  'oracle': 'upstream:color-wrap-256',
  'input': {'text': '\x1b[38;2;17;255;0mLorem ipsum dolor sit amet, consetetur sadipscing elitr, '
                    'sed diam nonumy\x1b[0m',
            'width': 30},
  'expected': ['\x1b[38;2;17;255;0mLorem ipsum\x1b[0m',
               '\x1b[38;2;17;255;0mdolor sit amet, consetetur\x1b[0m',
               '\x1b[38;2;17;255;0msadipscing elitr, sed diam\x1b[0m',
               '\x1b[38;2;17;255;0mnonumy\x1b[0m']},
 {'id': 'multiple-colors-line-1',
  'case': 'edge',
  'covers': ['kapatilmamis-renk', 'renkli-metin'],
  'oracle': 'upstream:multiple-colors-line-1',
  'input': {'text': '\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX (R) Classes',
            'width': 60},
  'expected': ['\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX (R)\x1b[0m',
               '\x1b[31mClasses\x1b[0m']},
 {'id': 'multiple-colors-line-2',
  'case': 'typical',
  'covers': ['renksiz-metin'],
  'oracle': 'upstream:multiple-colors-line-2',
  'input': {'text': '15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) Classes',
            'width': 60},
  'expected': ['15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R)', 'Classes']},
 {'id': 'multiple-colors-line-3',
  'case': 'edge',
  'covers': ['kapatilmamis-renk', 'renkli-metin'],
  'oracle': 'upstream:multiple-colors-line-3',
  'input': {'text': '\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar', 'width': 60},
  'expected': ['\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar\x1b[0m']},
 {'id': 'multiple-colors-line-4',
  'case': 'typical',
  'covers': ['renksiz-metin'],
  'oracle': 'upstream:multiple-colors-line-4',
  'input': {'text': '09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R) Classes',
            'width': 60},
  'expected': ['09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R)', 'Classes']},
 {'id': 'multiple-colors-line-5',
  'case': 'edge',
  'covers': ['kapatilmamis-renk', 'renkli-metin'],
  'oracle': 'upstream:multiple-colors-line-5',
  'input': {'text': '\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and pizza) (R) Calendar',
            'width': 60},
  'expected': ['\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and\x1b[0m',
               '\x1b[38;2;255;0mpizza) (R) Calendar\x1b[0m']},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'text': '15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) Classes',
            'width': 60,
            'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'width': 60}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'text': '15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) Classes',
            'width': '60'}}]

ORNEK_GECERLI = 'multiple-colors-line-2'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-color-wrap: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.utils.color_wrap` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `color_wrap(**girdi)`; khal testindeki konumsal argümanlar sırasıyla `text`, `width` alanlarıdır; `test_color_wrap_multiple_colors_and_tabs` testinin her satırı ayrı bir çağrıdır. Çıktı eşlemesi yoktur; dönen metin listesi aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.utils import color_wrap

ORNEKLER = {'color-wrap': {'text': 'Lorem ipsum \x1b[31mdolor sit amet, consetetur sadipscing elitr, sed diam '
                        'nonumy\x1b[0m eirmod tempor',
                'width': 35},
 'color-wrap-256': {'text': '\x1b[38;2;17;255;0mLorem ipsum dolor sit amet, consetetur sadipscing '
                            'elitr, sed diam nonumy\x1b[0m',
                    'width': 30},
 'multiple-colors-line-1': {'text': '\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX '
                                    '(R) Classes',
                            'width': 60},
 'multiple-colors-line-2': {'text': '15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) '
                                    'Classes',
                            'width': 60},
 'multiple-colors-line-3': {'text': '\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar',
                            'width': 60},
 'multiple-colors-line-4': {'text': '09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R) '
                                    'Classes',
                            'width': 60},
 'multiple-colors-line-5': {'text': '\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and '
                                    'pizza) (R) Calendar',
                            'width': 60}}


def cagir(girdi):
    return color_wrap(**girdi)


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
