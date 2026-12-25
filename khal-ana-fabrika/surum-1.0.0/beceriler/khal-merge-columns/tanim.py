"""khal-merge-columns: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-merge-columns"
SURUM = "1.0.0"
SEMBOL = "merge_columns"
MODUL = "khal.terminal"
KOD = ["khal/terminal.py"]
TEST = "tests/terminal_test.py"
TEST_YERI = "`TestMergeColumns`"
KOPYA = "khal/terminal.py: satır 24 (içe aktarma), satır 140-153 (merge_columns)"
ESLEME = "`merge_columns(**girdi)` çağırır ve dönen satır listesini verir."
BEKLENEN_EK = ""
ACIKLAMA = ("khal merge_columns işleviyle iki satır listesini yan yana tek listede birleştirir; satırlar dört boşlukla ayrılır. "
            "İki sütunluk metnin (örneğin takvim ve etkinlik listesi) satır satır yan yana getirilmesi gerektiğinde seçilir.")
GOVDE = f"""## Görev

İki satır listesi khal takvim uygulamasının `merge_columns` işleviyle yan yana birleştirilir. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: merge two lists elementwise together. If the right list(column) is longer, first lengthen the
left one. We assume that the left column has width `width`, we cannot find out its (real) width automatically since it
might contain ANSI escape sequences.

## İşlev

Girdi alanları işlevin argümanlarıdır; çağrı `merge_columns(lcolumn, rcolumn, width)` biçimindedir. `width` sol sütunun
karakter genişliğidir; verilmezse kaynak işlevin varsayılanı 25'tir. Sonuç birleştirilmiş satırların dizisidir.
Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Sol sütunun gerçek genişliği ölçülmez; `width` olduğu varsayılır (kaynak koddaki not)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["lcolumn", "rcolumn"], "properties": {
    "lcolumn": {"type": "array", "items": {"type": "string"}},
    "rcolumn": {"type": "array", "items": {"type": "string"}},
    "width": {"type": "integer"}}}
SONUC_SEMASI = {"type": "array", "items": {"type": "string"}}
BOLUMLER = ["sag-uzun", "sol-uzun"]
SINIRLAR = []
UCLAR = []
KAPSAM = {
    "sag-uzun": "Sağ liste daha uzundur; sol liste `width` kadar boşluktan oluşan satırlarla uzatılır.",
    "sol-uzun": "Sol liste daha uzundur; eksik sağ satırlar boş metin sayılır.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez.",
               "known_edge_cases": "khal'ın testindeki bütün örnekler girdi sınıfı olarak kapsanır."}
VEKTORLER = [
    _v("test-longer-right", "typical", ["sag-uzun"],
       {"lcolumn": ["uiae", "nrtd"], "rcolumn": ["123456", "234567", "345678"], "width": 4},
       ["uiae    123456", "nrtd    234567", "        345678"]),
    _v("test-longer-left", "typical", ["sol-uzun"],
       {"lcolumn": ["uiae", "nrtd", "xvlc"], "rcolumn": ["123456", "234567"], "width": 4},
       ["uiae    123456", "nrtd    234567", "xvlc    "]),
    _g("gecersiz-fazla-alan", {"lcolumn": ["uiae"], "rcolumn": ["123456"], "width": 4, "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {"lcolumn": ["uiae"]}),
    _g("gecersiz-tur", {"lcolumn": "uiae", "rcolumn": ["123456"]}),
]
ORNEK_GECERLI = "test-longer-right"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `merge_columns` işlevinin aynı argümanlarla döndürdüğü satırlardır: aynı sıradaki sol ve sağ satır "
          "dört boşlukla birleştirilir.")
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
from khal.terminal import merge_columns as islev
ORNEKLER = {
    'test-longer-right': {'lcolumn': ['uiae', 'nrtd'], 'rcolumn': ['123456', '234567', '345678'], 'width': 4},
    'test-longer-left': {'lcolumn': ['uiae', 'nrtd', 'xvlc'], 'rcolumn': ['123456', '234567'], 'width': 4},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
