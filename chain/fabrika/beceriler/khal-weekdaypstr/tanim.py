"""khal-weekdaypstr: fabrika tanımı. Tasarım bölümlerini yürütücü oturum, test bölümünü ayrı KUDÜS ajanı yazdı;
beklenen değerler khal 0.13.0'daki gerçek sembol çağrısından alındı."""
COMMIT = "b467fc89840acba578f86a532208415ad1207404"
GOMULU = []
DOGRULUK = "sozlesme"
SINIR_NOTU = ("- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak "
              "örneklerinde görülenlerdir.\n- Saat, saat dilimi ve yerel ayar kullanılmaz.")
# ---- Tasarım (yürütücü oturum): kimlik, şemalar, belge metinleri
AD = "khal-weekdaypstr"
SURUM = "1.1.0"
SEMBOL = "weekdaypstr"
MODUL = "khal.parse_datetime"
KOD = ['khal/parse_datetime.py']
TEST = "tests/parse_datetime_test.py"
TEST_YERI = "`test_weekdaypstr` ve `test_weekdaypstr_invalid`"
KOPYA = 'khal/parse_datetime.py: satır 104-125'
ESLEME = "`weekdaypstr(**girdi)` çağırır ve dönen tamsayıyı verir."
BEKLENEN_EK = "Testteki `foobar` adı kaynakta `ValueError` atar. "
ACIKLAMA = ("khal weekdaypstr işleviyle İngilizce gün adını ya da üç harfli kısaltmasını gün numarasına çevirir "
            "(pazartesi 0, pazar 6). Bir gün adının khal'ın gün numarasına çevrilmesi gerektiğinde seçilir.")
GOVDE = f"""## Görev

Bir gün adı khal takvim uygulamasının `weekdaypstr` işleviyle haftanın gün numarasına çevrilir. Paket yalnız bu işi yapar.

Kaynak dosyadaki açıklama: converts an (abbreviated) dayname to a number (mon=0, sun=6).

## İşlev

Girdi alanı işlevin argümanıdır; çağrı `weekdaypstr(dayname)` biçimindedir. Sonuç 0 ile 6 arasında tamsayıdır.
Hesap kodu khal deposundaki tanımın değiştirilmemiş kopyasıdır.

## Sınırlar

{SINIR_NOTU}
- Kabul edilen adlar küçük harfli İngilizce tam adlar (`monday` … `sunday`) ve üç harfli kısaltmalardır (`mon` … `sun`).
- Başka her metin `INVALID_INPUT` verir (kaynak işlev `ValueError` atar)."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["dayname"],
                "properties": {"dayname": {"type": "string"}}}
SONUC_SEMASI = {"type": "integer"}
OGRETI = "Sonuç, kaynak `weekdaypstr` işlevinin aynı adla döndürdüğü numaradır: pazartesi 0, salı 1, … pazar 6."
# ---- KUDÜS (ayrı ajan, perform.py görmeden): kapsam kimlikleri, vektörler, kıyas betiği
# KUDUS test tanimi: khal-weekdaypstr (yalniz sabitler; uret.py ile yazildi)

BOLUMLER = ['tam-ad', 'uc-harf-kisaltma']

SINIRLAR = []

UCLAR = []

KAPSAM = {'tam-ad': 'dayname İngilizce gün adının tamamıdır (monday, wednesday, thursday, saturday).',
 'uc-harf-kisaltma': 'dayname İngilizce gün adının üç harfli kısaltmasıdır (tue, fri, sun).'}

BOS_GEREKCE = {'boundaries': 'Girdi sonlu bir ad kümesidir; khal testleri bir sınır değeri göstermez.',
 'known_edge_cases': 'khal testleri geçerli adlar ve tek bir geçersiz ad dışında ayrı bir tuzak göstermez.'}

VEKTORLER = [{'id': 'monday',
  'case': 'typical',
  'covers': ['tam-ad'],
  'oracle': 'upstream:monday',
  'input': {'dayname': 'monday'},
  'expected': 0},
 {'id': 'tue',
  'case': 'typical',
  'covers': ['uc-harf-kisaltma'],
  'oracle': 'upstream:tue',
  'input': {'dayname': 'tue'},
  'expected': 1},
 {'id': 'wednesday',
  'case': 'typical',
  'covers': ['tam-ad'],
  'oracle': 'upstream:wednesday',
  'input': {'dayname': 'wednesday'},
  'expected': 2},
 {'id': 'thursday',
  'case': 'typical',
  'covers': ['tam-ad'],
  'oracle': 'upstream:thursday',
  'input': {'dayname': 'thursday'},
  'expected': 3},
 {'id': 'fri',
  'case': 'typical',
  'covers': ['uc-harf-kisaltma'],
  'oracle': 'upstream:fri',
  'input': {'dayname': 'fri'},
  'expected': 4},
 {'id': 'saturday',
  'case': 'typical',
  'covers': ['tam-ad'],
  'oracle': 'upstream:saturday',
  'input': {'dayname': 'saturday'},
  'expected': 5},
 {'id': 'sun',
  'case': 'typical',
  'covers': ['uc-harf-kisaltma'],
  'oracle': 'upstream:sun',
  'input': {'dayname': 'sun'},
  'expected': 6},
 {'id': 'invalid-foobar',
  'case': 'invalid',
  'oracle': 'upstream:invalid-foobar',
  'input': {'dayname': 'foobar'}},
 {'id': 'gecersiz-fazla-alan',
  'case': 'invalid',
  'oracle': 'sozlesme',
  'input': {'dayname': 'monday', 'fazla': 1}},
 {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
 {'id': 'gecersiz-yanlis-tip', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'dayname': 0}}]

ORNEK_GECERLI = 'monday'

ORNEK_GECERSIZ = 'invalid-foobar'

ORACLE_BETIK = r'''"""khal-weekdaypstr: gerçek sembolün doğrudan çağrısı (upstream oracle).

Python 3.12 ve PyPI khal==0.13.0 (commit b467fc89840acba578f86a532208415ad1207404)
üzerinde `khal.parse_datetime.weekdaypstr` sembolü doğrudan çağrılır.
Girdi eşlemesi: alanlar doğrudan argümandır, `weekdaypstr(**girdi)`. Çıktı eşlemesi yoktur; dönen tamsayı aynen yazılır.
Çalıştırma: /home/khal-oracle/bin/python -I oracle.py
Her örnek için bir satır yazılır: `<kimlik> <repr(sonuç)>` ya da çağrı hata atarsa
`<kimlik> <hata türünün adı>`.
"""
import sys

from khal.parse_datetime import weekdaypstr

ORNEKLER = {'monday': {'dayname': 'monday'},
 'tue': {'dayname': 'tue'},
 'wednesday': {'dayname': 'wednesday'},
 'thursday': {'dayname': 'thursday'},
 'fri': {'dayname': 'fri'},
 'saturday': {'dayname': 'saturday'},
 'sun': {'dayname': 'sun'},
 'invalid-foobar': {'dayname': 'foobar'}}


def cagir(girdi):
    return weekdaypstr(**girdi)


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
