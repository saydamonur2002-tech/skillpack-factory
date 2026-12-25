"""khal-color-wrap: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-color-wrap"
SURUM = "1.0.0"
SEMBOL = "color_wrap"
MODUL = "khal.utils"
KOD = ["khal/utils.py"]
TEST = "tests/utils_test.py"
TEST_YERI = "`test_color_wrap`, `test_color_wrap_256`, `test_color_wrap_multiple_colors_and_tabs`"
KOPYA = ("khal/utils.py: satır 28 ve 32-33 (içe aktarmalar), satır 53-59 (RESET, ansi_reset, ansi_sgr), "
         "satır 62-104 (find_last_reset, find_last_sgr, find_unmatched_sgr, color_wrap)")
ESLEME = "`color_wrap(**girdi)` çağırır ve dönen satır listesini verir."
BEKLENEN_EK = ("`cok-renk-satir-1` … `-5`, `test_color_wrap_multiple_colors_and_tabs` testinin beş satırıdır; test her satırı "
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
BOLUMLER = ["renkli-metin", "renksiz-metin"]
SINIRLAR = []
UCLAR = []
KAPSAM = {
    "renkli-metin": "Metin ANSI renk kodu taşır; renk açık kalan her satır sıfırlama koduyla biter, sonraki satır o renk koduyla başlar.",
    "renksiz-metin": "Metin renk kodu taşımaz; yalnız satırlara bölünür.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez.",
               "known_edge_cases": "khal'ın testindeki bütün örnekler girdi sınıfı olarak kapsanır."}
VEKTORLER = [
    _v("test-color-wrap", "typical", ["renkli-metin"], {"text": (
        "Lorem ipsum \x1b[31mdolor sit amet, consetetur sadipscing "
        "elitr, sed diam nonumy\x1b[0m eirmod tempor"), "width": 35}, [
        "Lorem ipsum \x1b[31mdolor sit amet,\x1b[0m",
        "\x1b[31mconsetetur sadipscing elitr, sed\x1b[0m",
        "\x1b[31mdiam nonumy\x1b[0m eirmod tempor"]),
    _v("test-color-wrap-256", "typical", ["renkli-metin"], {"text": (
        "\x1b[38;2;17;255;0mLorem ipsum dolor sit amet, consetetur sadipscing "
        "elitr, sed diam nonumy\x1b[0m"), "width": 30}, [
        "\x1b[38;2;17;255;0mLorem ipsum\x1b[0m",
        "\x1b[38;2;17;255;0mdolor sit amet, consetetur\x1b[0m",
        "\x1b[38;2;17;255;0msadipscing elitr, sed diam\x1b[0m",
        "\x1b[38;2;17;255;0mnonumy\x1b[0m"]),
    _v("cok-renk-satir-1", "typical", ["renkli-metin"], {
        "text": "\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX (R) Classes", "width": 60}, [
        "\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX (R)\x1b[0m", "\x1b[31mClasses\x1b[0m"]),
    _v("cok-renk-satir-2", "typical", ["renksiz-metin"], {
        "text": "15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) Classes", "width": 60}, [
        "15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R)", "Classes"]),
    _v("cok-renk-satir-3", "typical", ["renkli-metin"], {
        "text": "\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar", "width": 60}, [
        "\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar\x1b[0m"]),
    _v("cok-renk-satir-4", "typical", ["renksiz-metin"], {
        "text": "09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R) Classes", "width": 60}, [
        "09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R)", "Classes"]),
    _v("cok-renk-satir-5", "typical", ["renkli-metin"], {
        "text": "\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and pizza) (R) Calendar", "width": 60}, [
        "\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and\x1b[0m",
        "\x1b[38;2;255;0mpizza) (R) Calendar\x1b[0m"]),
    _g("gecersiz-fazla-alan", {"text": "Lorem ipsum", "width": 35, "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {"width": 35}),
    _g("gecersiz-tur", {"text": "Lorem ipsum", "width": "35"}),
]
ORNEK_GECERLI = "cok-renk-satir-2"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `color_wrap` işlevinin aynı metin ve genişlikle döndürdüğü satırlardır. Metin `textwrap.wrap` ile "
          "bölünür; kapatılmamış renk kodu olan satıra sıfırlama kodu eklenir ve o renk kodu sonraki satırın başına konur.")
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
from khal.utils import color_wrap as islev
ORNEKLER = {
    'test-color-wrap': {'text': ('Lorem ipsum \x1b[31mdolor sit amet, consetetur sadipscing '
                                 'elitr, sed diam nonumy\x1b[0m eirmod tempor'), 'width': 35},
    'test-color-wrap-256': {'text': ('\x1b[38;2;17;255;0mLorem ipsum dolor sit amet, consetetur sadipscing '
                                     'elitr, sed diam nonumy\x1b[0m'), 'width': 30},
    'cok-renk-satir-1': {'text': '\x1b[31m14:00-14:50    AST-1002-102 INTRO AST II/STAR GALAX (R) Classes', 'width': 60},
    'cok-renk-satir-2': {'text': '15:30-16:45    PHL-2000-104 PHILOSOPHY, SOCIETY & ETHICS (R) Classes', 'width': 60},
    'cok-renk-satir-3': {'text': '\x1b[38;2;255;0m17:00-18:00    Pay Ticket Deadline Calendar', 'width': 60},
    'cok-renk-satir-4': {'text': '09:30-10:45    PHL-1501-101 MIND, KNOWLEDGE & REALITY (R) Classes', 'width': 60},
    'cok-renk-satir-5': {'text': '\x1b[38;2;255;0m11:00-14:00    Rivers Street (noodles and pizza) (R) Calendar',
                         'width': 60},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
