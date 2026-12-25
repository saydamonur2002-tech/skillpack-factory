"""khal-colored: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-colored"
SURUM = "1.1.0"
SEMBOL = "colored"
MODUL = "khal.terminal"
KOD = ['khal/terminal.py']
TEST = "tests/terminal_test.py"
TEST_YERI = "`test_colored`"
KOPYA = 'khal/terminal.py: satır 25, 28-30, 36-54, 57-118, 121-137'
ESLEME = "`colored(**girdi)` çağırır ve dönen metni verir."
BEKLENEN_EK = ""
ACIKLAMA = ("khal colored işleviyle bir metni ANSI renk kodlarıyla sarar: yazı rengi, zemin rengi ve sondaki sıfırlama kodu. "
            "Bir metnin terminal için khal'ın renk adları, 256 renk numarası ya da HTML renk koduyla renklendirilmesi "
            "gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir metin khal takvim uygulamasının `colored` işleviyle ANSI renk kodlarına sarılır. Paket yalnız bu işi yapar; ekrana
yazmaz, kodlu metni döndürür.

Kaynak dosyadaki açıklama: colorize `string` with ANSI color codes. Renkler: colors can be a color name from the ANSI color
palette (e.g. 'dark green'), a number between 0 and 255 (still pass them as a string) or an HTML color in the style
`#00FF00` or `#ABC`.

## İşlev

Girdi alanları işlevin argümanlarıdır; çağrı `colored(string, fg, bg, bold_for_light_color)` biçimindedir. `fg` yazı,
`bg` zemin rengidir. `bold_for_light_color` verilmezse kaynak işlevin varsayılanı `true`'dur. Sonuç renk kodları,
metin ve sıfırlama kodundan oluşan metindir. Hesap kodu khal deposundaki tanımların değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Renk adları kaynak koddaki 16 renklik listedendir (örnek `white`, `dark green`, `light cyan`, `light magenta`)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["string"], "properties": {
    "string": {"type": "string"}, "fg": {"type": "string"}, "bg": {"type": "string"},
    "bold_for_light_color": {"type": "boolean"}}}
SONUC_SEMASI = {"type": "string"}
OGRETI = ("Sonuç, kaynak `colored` işlevinin aynı argümanlarla döndürdüğü metindir: `get_color` ile üretilen yazı ve zemin "
          "kodları, metin ve renk verildiyse sıfırlama kodu.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-colored (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['adli-renk', 'onaltilik-renk', 'palet-256-renk']

SINIRLAR = []

UCLAR = ['acik-renk-kalin', 'acik-renk-parlak']

KAPSAM = {'adli-renk': 'fg ve varsa bg, white ya da dark green gibi renk adlarıdır.',
 'onaltilik-renk': 'fg ve bg, # ile başlayan üç ya da altı haneli onaltılık RGB değerleridir (#F0F, #00AABB).',
 'palet-256-renk': 'fg ve bg, 256 renkli paletin numarasını taşıyan metinlerdir (5, 20).',
 'acik-renk-kalin': 'Renk adı light ile başlar ve bold_for_light_color verilmemiş ya da true değerindedir; açık yazı rengi kalın koyu renk koduyla, '
                    'açık zemin koyu zemin koduyla yazılır.',
 'acik-renk-parlak': 'Renk adı light ile başlar ve bold_for_light_color false değerindedir; açık renkler parlak renk kodlarıyla (9x, 10x) yazılır.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki örnekler bu işlev için bir sınır değeri göstermez; sınır ilan edilmez.'}

VEKTORLER = [{'id': 'light-cyan',
  'case': 'edge',
  'covers': ['acik-renk-kalin', 'adli-renk'],
  'oracle': 'upstream:light-cyan',
  'input': {'string': 'test', 'fg': 'light cyan'},
  'expected': '\x1b[1;36mtest\x1b[0m'},
 {'id': 'white',
  'case': 'typical',
  'covers': ['adli-renk'],
  'oracle': 'upstream:white',
  'input': {'string': 'täst', 'fg': 'white'},
  'expected': '\x1b[37mtäst\x1b[0m'},
 {'id': 'white-dark-green',
  'case': 'typical',
  'covers': ['adli-renk'],
  'oracle': 'upstream:white-dark-green',
  'input': {'string': 'täst', 'fg': 'white', 'bg': 'dark green'},
  'expected': '\x1b[37m\x1b[42mtäst\x1b[0m'},
 {'id': 'light-magenta-dark-green-bold',
  'case': 'edge',
  'covers': ['acik-renk-kalin', 'adli-renk'],
  'oracle': 'upstream:light-magenta-dark-green-bold',
  'input': {'string': 'täst',
            'fg': 'light magenta',
            'bg': 'dark green',
            'bold_for_light_color': True},
  'expected': '\x1b[1;35m\x1b[42mtäst\x1b[0m'},
 {'id': 'light-magenta-dark-green-nobold',
  'case': 'edge',
  'covers': ['acik-renk-parlak', 'adli-renk'],
  'oracle': 'upstream:light-magenta-dark-green-nobold',
  'input': {'string': 'täst',
            'fg': 'light magenta',
            'bg': 'dark green',
            'bold_for_light_color': False},
  'expected': '\x1b[95m\x1b[42mtäst\x1b[0m'},
 {'id': 'light-magenta-light-green-bold',
  'case': 'edge',
  'covers': ['acik-renk-kalin', 'adli-renk'],
  'oracle': 'upstream:light-magenta-light-green-bold',
  'input': {'string': 'täst',
            'fg': 'light magenta',
            'bg': 'light green',
            'bold_for_light_color': True},
  'expected': '\x1b[1;35m\x1b[42mtäst\x1b[0m'},
 {'id': 'light-magenta-light-green-nobold',
  'case': 'edge',
  'covers': ['acik-renk-parlak', 'adli-renk'],
  'oracle': 'upstream:light-magenta-light-green-nobold',
  'input': {'string': 'täst',
            'fg': 'light magenta',
            'bg': 'light green',
            'bold_for_light_color': False},
  'expected': '\x1b[95m\x1b[102mtäst\x1b[0m'},
 {'id': 'palette-5-20',
  'case': 'typical',
  'covers': ['palet-256-renk'],
  'oracle': 'upstream:palette-5-20',
  'input': {'string': 'täst', 'fg': '5', 'bg': '20'},
  'expected': '\x1b[38;5;5m\x1b[48;5;20mtäst\x1b[0m'},
 {'id': 'hex-f0f-00aabb',
  'case': 'typical',
  'covers': ['onaltilik-renk'],
  'oracle': 'upstream:hex-f0f-00aabb',
  'input': {'string': 'täst', 'fg': '#F0F', 'bg': '#00AABB'},
  'expected': '\x1b[38;2;255;0;255m\x1b[48;2;0;170;187mtäst\x1b[0m'},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'string': 'test', 'fg': 'light cyan', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'fg': 'light cyan'}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'string': 5, 'fg': 'light cyan'}}]

ORNEK_GECERLI = 'white'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-colored: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.terminal.colored` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `colored(**girdi)`; khal testindeki konumsal argümanlar sırasıyla `string`, `fg`, `bg`, `bold_for_light_color` alanlarıdır. Çıktı eşlemesi yoktur; dönen metin aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.terminal import colored

ORNEKLER = {'light-cyan': {'string': 'test', 'fg': 'light cyan'},
 'white': {'string': 'täst', 'fg': 'white'},
 'white-dark-green': {'string': 'täst', 'fg': 'white', 'bg': 'dark green'},
 'light-magenta-dark-green-bold': {'string': 'täst',
                                   'fg': 'light magenta',
                                   'bg': 'dark green',
                                   'bold_for_light_color': True},
 'light-magenta-dark-green-nobold': {'string': 'täst',
                                     'fg': 'light magenta',
                                     'bg': 'dark green',
                                     'bold_for_light_color': False},
 'light-magenta-light-green-bold': {'string': 'täst',
                                    'fg': 'light magenta',
                                    'bg': 'light green',
                                    'bold_for_light_color': True},
 'light-magenta-light-green-nobold': {'string': 'täst',
                                      'fg': 'light magenta',
                                      'bg': 'light green',
                                      'bold_for_light_color': False},
 'palette-5-20': {'string': 'täst', 'fg': '5', 'bg': '20'},
 'hex-f0f-00aabb': {'string': 'täst', 'fg': '#F0F', 'bg': '#00AABB'}}


def cagir(girdi):
    return colored(**girdi)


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
