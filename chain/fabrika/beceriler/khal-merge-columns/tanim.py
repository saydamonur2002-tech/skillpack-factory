"""khal-merge-columns: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-merge-columns"
SURUM = "1.1.0"
SEMBOL = "merge_columns"
MODUL = "khal.terminal"
KOD = ['khal/terminal.py']
TEST = "tests/terminal_test.py"
TEST_YERI = "`TestMergeColumns`"
KOPYA = 'khal/terminal.py: satır 24, 140-153'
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
OGRETI = ("Sonuç, kaynak `merge_columns` işlevinin aynı argümanlarla döndürdüğü satırlardır: aynı sıradaki sol ve sağ satır "
          "dört boşlukla birleştirilir.")
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-merge-columns (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['sag-sutun-uzun', 'sol-sutun-uzun']

SINIRLAR = []

UCLAR = []

KAPSAM = {'sag-sutun-uzun': 'rcolumn, lcolumn listesinden daha çok satır içerir; eksik sol satırlar width genişliğinde boşlukla doldurulur.',
 'sol-sutun-uzun': 'lcolumn, rcolumn listesinden daha çok satır içerir; eksik sağ satırlar boş kalır.'}

BOS_GEREKCE = {'boundaries': 'khal testlerindeki iki örnek bir sınır değeri göstermez; sınır ilan edilmez.',
 'known_edge_cases': 'khal testleri iki girdi sınıfı dışında ayrı bir tuzak göstermez.'}

VEKTORLER = [{'id': 'longer-right',
  'case': 'typical',
  'covers': ['sag-sutun-uzun'],
  'oracle': 'upstream:longer-right',
  'input': {'lcolumn': ['uiae', 'nrtd'], 'rcolumn': ['123456', '234567', '345678'], 'width': 4},
  'expected': ['uiae    123456', 'nrtd    234567', '        345678']},
 {'id': 'longer-left',
  'case': 'typical',
  'covers': ['sol-sutun-uzun'],
  'oracle': 'upstream:longer-left',
  'input': {'lcolumn': ['uiae', 'nrtd', 'xvlc'], 'rcolumn': ['123456', '234567'], 'width': 4},
  'expected': ['uiae    123456', 'nrtd    234567', 'xvlc    ']},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'lcolumn': ['uiae', 'nrtd'],
            'rcolumn': ['123456', '234567', '345678'],
            'width': 4,
            'fazla': 1}},
 {'id': 'gecersiz-eksik-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'lcolumn': ['uiae', 'nrtd'], 'width': 4}},
 {'id': 'gecersiz-yanlis-tip',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'lcolumn': 'uiae', 'rcolumn': ['123456', '234567', '345678'], 'width': 4}}]

ORNEK_GECERLI = 'longer-right'

ORNEK_GECERSIZ = 'gecersiz-eksik-alan'

ORACLE_BETIK = r'''"""khal-merge-columns: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.terminal.merge_columns` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `merge_columns(**girdi)`; khal testindeki konumsal argümanlar sırasıyla `lcolumn`, `rcolumn` alanlarıdır. Çıktı eşlemesi yoktur; dönen metin listesi aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.terminal import merge_columns

ORNEKLER = {'longer-right': {'lcolumn': ['uiae', 'nrtd'],
                  'rcolumn': ['123456', '234567', '345678'],
                  'width': 4},
 'longer-left': {'lcolumn': ['uiae', 'nrtd', 'xvlc'], 'rcolumn': ['123456', '234567'], 'width': 4}}


def cagir(girdi):
    return merge_columns(**girdi)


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
