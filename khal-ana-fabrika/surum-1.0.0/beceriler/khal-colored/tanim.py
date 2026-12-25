"""khal-colored: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")


def _v(kimlik, case, covers, girdi, beklenen=None):
    v = {"id": kimlik, "case": case, "covers": covers, "oracle": f"upstream:{kimlik}", "input": girdi}
    if case != "invalid":
        v["expected"] = beklenen
    return v


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "oracle": "sozlesme", "input": girdi}


AD = "khal-colored"
SURUM = "1.0.0"
SEMBOL = "colored"
MODUL = "khal.terminal"
KOD = ["khal/terminal.py"]
TEST = "tests/terminal_test.py"
TEST_YERI = "`test_colored`"
KOPYA = ("khal/terminal.py: satır 25 (içe aktarma), satır 28-30 (NamedColor), satır 36-54 (RESET, COLORS), "
         "satır 57-137 (get_color, colored)")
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
BOLUMLER = ["palet-16", "palet-256", "html-renk"]
SINIRLAR = []
UCLAR = ["acik-renk-kalin"]
KAPSAM = {
    "palet-16": "Renk 16 renklik paletten bir addır, örnek `white`, `dark green`.",
    "palet-256": "Renk 0-255 arası numaradır ve metin olarak verilir, örnek `5`.",
    "html-renk": "Renk `#F0F` ya da `#00AABB` biçiminde HTML renk kodudur.",
    "acik-renk-kalin": ("Açık (light) renk adında `bold_for_light_color` sonucu değiştirir: `true` iken yazı rengi kalın "
                        "koduyla (`1;`), `false` iken parlak renk koduyla (60 eklenerek) yazılır; zemin rengi `true` iken "
                        "koyu karşılığıyla yazılır."),
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}
VEKTORLER = [
    _v("acik-camgobegi", "typical", ["palet-16"], {"string": "test", "fg": "light cyan"}, "\x1b[1;36mtest\x1b[0m"),
    _v("beyaz", "typical", ["palet-16"], {"string": "täst", "fg": "white"}, "\x1b[37mtäst\x1b[0m"),
    _v("beyaz-koyu-yesil", "typical", ["palet-16"], {"string": "täst", "fg": "white", "bg": "dark green"},
       "\x1b[37m\x1b[42mtäst\x1b[0m"),
    _v("acik-on-kalin", "edge", ["acik-renk-kalin", "palet-16"],
       {"string": "täst", "fg": "light magenta", "bg": "dark green", "bold_for_light_color": True},
       "\x1b[1;35m\x1b[42mtäst\x1b[0m"),
    _v("acik-on-kalin-degil", "edge", ["acik-renk-kalin", "palet-16"],
       {"string": "täst", "fg": "light magenta", "bg": "dark green", "bold_for_light_color": False},
       "\x1b[95m\x1b[42mtäst\x1b[0m"),
    _v("acik-zemin-kalin", "edge", ["acik-renk-kalin", "palet-16"],
       {"string": "täst", "fg": "light magenta", "bg": "light green", "bold_for_light_color": True},
       "\x1b[1;35m\x1b[42mtäst\x1b[0m"),
    _v("acik-zemin-kalin-degil", "edge", ["acik-renk-kalin", "palet-16"],
       {"string": "täst", "fg": "light magenta", "bg": "light green", "bold_for_light_color": False},
       "\x1b[95m\x1b[102mtäst\x1b[0m"),
    _v("palet-256", "typical", ["palet-256"], {"string": "täst", "fg": "5", "bg": "20"},
       "\x1b[38;5;5m\x1b[48;5;20mtäst\x1b[0m"),
    _v("html-renk", "typical", ["html-renk"], {"string": "täst", "fg": "#F0F", "bg": "#00AABB"},
       "\x1b[38;2;255;0;255m\x1b[48;2;0;170;187mtäst\x1b[0m"),
    _g("gecersiz-fazla-alan", {"string": "test", "fg": "white", "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {"fg": "white"}),
    _g("gecersiz-tur", {"string": "test", "fg": 5}),
]
ORNEK_GECERLI = "beyaz"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `colored` işlevinin aynı argümanlarla döndürdüğü metindir: `get_color` ile üretilen yazı ve zemin "
          "kodları, metin ve renk verildiyse sıfırlama kodu.")
BEKLENEN_MD = f"""# Beklenen sonuçlar

Girdiler khal'ın kendi testindeki örneklerdir (`{TEST}`, {TEST_YERI}; kopyası references/upstream/{TEST}).
Beklenen değerler khal 0.13.0 (commit {COMMIT}) üzerinde gerçek `{MODUL}.{SEMBOL}` sembolünün ayrı süreçte doğrudan
çağrısından, beceri koşusundan önce alınmıştır (references/upstream-oracle.py) ve aynı testteki beklenen değerlerle
uyuşur. {BEKLENEN_EK}`gecersiz-…` girdileri girdi şemasına dayanır.
"""
KAYNAK = (f"Kopyalanan tanımlar: {KOPYA}. Etiket: v0.13.0. Bu pakette khal wheel'i kurulmaz ve çalışma zamanı bağımlılığı "
          "değildir; kod tool/main.py içindedir. Kıyas betiği PyPI khal==0.13.0 kurulu ayrı bir ortamda çalışır; o "
          f"dağıtımdaki {', '.join(KOD)} baytları commit ile aynıdır.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/khal-{COMMIT}",
    "repository": "https://github.com/pimutils/khal",
    "commit": COMMIT,
    "entry_path": KOD[0],
    "symbol": SEMBOL,
    "esleme": (f"perform, {ESLEME} Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı. "
               "Pakete ait tek kod `perform` işlevidir."),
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
        "Kopyalanan tanımlar değiştirilmemiştir. Değişmemiş kaynak dosyalar references/upstream/ altında, lisans metni "
        "licenses/khal-COPYING içindedir.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
ORACLE_BETIK = r'''"""Gerçek sembolün doğrudan çağrısı. Ortam: Python 3.12, PyPI khal==0.13.0 kurulu (commit
b467fc89840acba578f86a532208415ad1207404; ilgili kaynak dosyanın baytları commit ile aynı)."""
from khal.terminal import colored as islev
ORNEKLER = {
    'acik-camgobegi': {'string': 'test', 'fg': 'light cyan'},
    'beyaz': {'string': 'täst', 'fg': 'white'},
    'beyaz-koyu-yesil': {'string': 'täst', 'fg': 'white', 'bg': 'dark green'},
    'acik-on-kalin': {'string': 'täst', 'fg': 'light magenta', 'bg': 'dark green', 'bold_for_light_color': True},
    'acik-on-kalin-degil': {'string': 'täst', 'fg': 'light magenta', 'bg': 'dark green', 'bold_for_light_color': False},
    'acik-zemin-kalin': {'string': 'täst', 'fg': 'light magenta', 'bg': 'light green', 'bold_for_light_color': True},
    'acik-zemin-kalin-degil': {'string': 'täst', 'fg': 'light magenta', 'bg': 'light green',
                               'bold_for_light_color': False},
    'palet-256': {'string': 'täst', 'fg': '5', 'bg': '20'},
    'html-renk': {'string': 'täst', 'fg': '#F0F', 'bg': '#00AABB'},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
