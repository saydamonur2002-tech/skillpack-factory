"""khal-delete-last-word: fabrika tanımı. Beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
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


AD = "khal-delete-last-word"
SURUM = "1.0.0"
SEMBOL = "delete_last_word"
MODUL = "khal.ui.widgets"
KOD = ["khal/ui/widgets.py"]
TEST = "tests/ui/test_widgets.py"
TEST_YERI = "`test_delete_last_word`"
KOPYA = "khal/ui/widgets.py: satır 28 (içe aktarma), satır 40-48 (delete_last_word)"
ESLEME = "`delete_last_word(**girdi)` çağırır ve dönen metni verir."
BEKLENEN_EK = "`ornek-01` … `ornek-13`, testteki listenin sırasıyla on üç satırıdır. "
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
BOLUMLER = ["tek-sozcuk", "cok-sozcuk"]
SINIRLAR = []
UCLAR = ["metin-bosalir"]
KAPSAM = {
    "tek-sozcuk": "`number` 1'dir; sondaki tek sözcük ya da noktalama karakteri silinir.",
    "cok-sozcuk": "`number` 1'den büyüktür; sondan o kadar sözcük silinir.",
    "metin-bosalir": "Metin boştur, yalnız tek sözcük ve boşluk taşır ya da bütün sözcükleri silinir; sonuç boş metindir.",
}
BOS_GEREKCE = {"boundaries": "khal'ın testleri ve belgesi bu işlev için sınır değeri örneği vermez."}
VEKTORLER = [
    _v("ornek-01", "typical", ["tek-sozcuk"], {"text": "Fü1ü  Bär!", "number": 1}, "Fü1ü  Bär"),
    _v("ornek-02", "typical", ["tek-sozcuk"], {"text": "Füü Bär1", "number": 1}, "Füü "),
    _v("ornek-03", "typical", ["tek-sozcuk"], {"text": "Füü1 Bär1", "number": 1}, "Füü1 "),
    _v("ornek-04", "typical", ["tek-sozcuk"], {"text": " Füü Bär", "number": 1}, " Füü "),
    _v("ornek-05", "typical", ["tek-sozcuk"], {"text": "Füü Bär.Füü", "number": 1}, "Füü Bär."),
    _v("ornek-06", "typical", ["tek-sozcuk"], {"text": "Füü Bär.(Füü)", "number": 1}, "Füü Bär.(Füü"),
    _v("ornek-07", "edge", ["metin-bosalir", "tek-sozcuk"], {"text": "Füü ", "number": 1}, ""),
    _v("ornek-08", "edge", ["metin-bosalir", "tek-sozcuk"], {"text": "Füü  ", "number": 1}, ""),
    _v("ornek-09", "edge", ["metin-bosalir", "tek-sozcuk"], {"text": "Füü", "number": 1}, ""),
    _v("ornek-10", "edge", ["metin-bosalir", "tek-sozcuk"], {"text": "", "number": 1}, ""),
    _v("ornek-11", "typical", ["cok-sozcuk"], {"text": "Füü Bär.(Füü)", "number": 3}, "Füü Bär."),
    _v("ornek-12", "edge", ["cok-sozcuk", "metin-bosalir"], {"text": "Füü Bär1", "number": 2}, ""),
    _v("ornek-13", "typical", ["cok-sozcuk"], {"text": (
        "Lorem ipsum dolor sit amet, consetetur sadipscing elitr, "
        "sed diam nonumy eirmod tempor invidunt ut labore et dolore "
        "magna aliquyam erat, sed diam volest."), "number": 10},
       "Lorem ipsum dolor sit amet, consetetur sadipscing elitr, "
       "sed diam nonumy eirmod tempor invidunt ut labore "),
    _g("gecersiz-fazla-alan", {"text": "Füü Bär", "number": 1, "ek_alan": 1}),
    _g("gecersiz-eksik-alan", {"number": 1}),
    _g("gecersiz-tur", {"text": "Füü Bär", "number": "1"}),
]
ORNEK_GECERLI = "ornek-02"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
OGRETI = ("Sonuç, kaynak `delete_last_word` işlevinin aynı argümanlarla döndürdüğü metindir: her adımda sondaki boşluklar "
          "atılır, sonra sondan sıradaki sözcüğün uzunluğu kadar karakter silinir.")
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
from khal.ui.widgets import delete_last_word as islev
ORNEKLER = {
    'ornek-01': {'text': 'Fü1ü  Bär!', 'number': 1},
    'ornek-02': {'text': 'Füü Bär1', 'number': 1},
    'ornek-03': {'text': 'Füü1 Bär1', 'number': 1},
    'ornek-04': {'text': ' Füü Bär', 'number': 1},
    'ornek-05': {'text': 'Füü Bär.Füü', 'number': 1},
    'ornek-06': {'text': 'Füü Bär.(Füü)', 'number': 1},
    'ornek-07': {'text': 'Füü ', 'number': 1},
    'ornek-08': {'text': 'Füü  ', 'number': 1},
    'ornek-09': {'text': 'Füü', 'number': 1},
    'ornek-10': {'text': '', 'number': 1},
    'ornek-11': {'text': 'Füü Bär.(Füü)', 'number': 3},
    'ornek-12': {'text': 'Füü Bär1', 'number': 2},
    'ornek-13': {'text': ('Lorem ipsum dolor sit amet, consetetur sadipscing elitr, '
                          'sed diam nonumy eirmod tempor invidunt ut labore et dolore '
                          'magna aliquyam erat, sed diam volest.'), 'number': 10},
}


def cagir(girdi):
    return islev(**girdi)


for kimlik, girdi in ORNEKLER.items():
    try:
        print(kimlik, repr(cagir(girdi)))
    except Exception as hata:
        print(kimlik, type(hata).__name__)
'''
