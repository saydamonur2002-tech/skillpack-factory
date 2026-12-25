"""grist-sum: fabrika tanımı. Beklenen değerler commit'teki gerçek functions.math.SUM çağrısından alındı."""
AD = "grist-sum"
SURUM = "2.2.0"
ACIKLAMA = ("Grist SUM işleviyle bir dizi değerin toplamını verir: sayıları, mantıksal değerleri ve dizileri alır, "
            "sayı olmayan öğeleri 0 sayar. Değerlerin Grist SUM kurallarıyla toplanması gerektiğinde seçilir.")
GOVDE = """## Görev

Bir dizi değerin toplamını Grist hesap işlevi `SUM` ile verir. Paket yalnız bu işi yapar.

## İşlev

`values`, `SUM` işlevine sırayla verilen argümanların dizisidir; çağrı `SUM(*values)` biçimindedir. Her argüman bir sayı,
bir mantıksal değer ya da bir dizidir. Dizinin öğeleri sayı, mantıksal değer, metin ya da `null` olabilir. Sonuç `result`
alanında tek sayıdır. Hesap kodu Grist deposundaki `SUM`, `_chain`, `_chain_numeric_a`, `ISNUMBER` ve `ISLOGICAL`
tanımlarının değiştirilmemiş kopyasıdır.

## Sınırlar

- Girdi en çok 65.536 bayttır ve en az bir argüman taşır. Başka alan kabul edilmez.
- Argüman olarak metin, `null` ya da nesne kabul edilmez. Dizi içinde dizi ve nesne kabul edilmez.
- Girdideki sayılar sonlu olmalı, tamsayıların mutlak değeri 2^53−1'i aşmamalıdır.
- Değerler birimsizdir. Yuvarlama yapılmaz; toplam, ikili64 sayıların verilen sırayla toplanmasıdır. Yazımda `52.0` ile
  `52` aynı sayıdır. Varsayılan değer yoktur. Saat dilimi ve yerel ayar kullanılmaz.

## Önkoşullar

Linux ve Python 3.12; künyenin `runtime.dependencies` alanındaki bağımlılıklar çalışma ortamında kurulu olmalıdır."""
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["values"],
    "properties": {"values": {
        "description": "SUM işlevine sırayla verilen argümanlar. Birimsizdir; yuvarlama yapılmaz; sayılar ikili64 olarak "
                       "okunur; varsayılan değer yoktur.",
        "type": "array", "minItems": 1,
        "items": {"anyOf": [{"type": "number"}, {"type": "boolean"},
                            {"type": "array", "items": {"type": ["number", "boolean", "string", "null"]}}]}}},
}
SONUC_SEMASI = {"description": "Toplam. Birimsizdir; yuvarlama yapılmaz.", "type": "number"}
GOMULU = []
BOLUMLER = ["dizi-ve-sayi", "tek-dizi"]
SINIRLAR = []
UCLAR = ["mantiksal-deger", "sayi-olmayan-oge"]
KAPSAM = {
    "tek-dizi": "`values` tek bir sayı dizisi taşır; dizinin öğeleri toplanır.",
    "dizi-ve-sayi": "`values` dizileri ve tek sayıları birlikte taşır; hepsi sırayla toplanır.",
    "mantiksal-deger": "`true` 1, `false` 0 sayılır.",
    "sayi-olmayan-oge": "Dizideki metin ve `null` öğeleri 0 sayılır; sayı gibi görünen metin de 0 sayılır.",
}
BOS_GEREKCE = {"boundaries": "kaynak dosya SUM için sınır ilan etmez ve sınır örneği vermez."}
VEKTORLER = [
    {"id": "ornek-1", "case": "typical", "covers": ["tek-dizi"], "oracle": "upstream:ornek-1",
     "input": {"values": [[5, 15, 30]]}, "expected": 50},
    {"id": "ornek-2", "case": "typical", "covers": ["dizi-ve-sayi"], "oracle": "upstream:ornek-2",
     "input": {"values": [[5.0, 15, 30], 2]}, "expected": 52.0},
    {"id": "ornek-3", "case": "typical", "covers": ["dizi-ve-sayi"], "oracle": "upstream:ornek-3",
     "input": {"values": [5, 15, [30], [2]]}, "expected": 52},
    {"id": "ornek-4", "case": "edge", "covers": ["mantiksal-deger", "sayi-olmayan-oge"], "oracle": "upstream:ornek-4",
     "input": {"values": [[10.25, None, "", False, "other", 20.5]]}, "expected": 30.75},
    {"id": "ornek-5", "case": "edge", "covers": ["mantiksal-deger", "sayi-olmayan-oge"], "oracle": "upstream:ornek-5",
     "input": {"values": [[True, "3", 4], True]}, "expected": 6},
    {"id": "gecersiz-1", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "gecersiz-2", "case": "invalid", "oracle": "sozlesme", "input": {"values": "5"}},
    {"id": "gecersiz-3", "case": "invalid", "oracle": "sozlesme", "input": {"values": [1], "extra": 1}},
    {"id": "gecersiz-4", "case": "invalid", "oracle": "sozlesme", "input": {"values": []}},
]
ORNEK_GECERLI = "ornek-1"
ORNEK_GECERSIZ = "gecersiz-1"
DOGRULUK = "sozlesme"
BEKLENEN_MD = """# Beklenen sonuçlar

`ornek-1` … `ornek-5` girdileri kaynak dosyadaki `SUM` belge örnekleridir (math.py satır 789–800). Beklenen değerler,
commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.SUM` sembolünün ayrı süreçte doğrudan
çağrısından alınmıştır: 50, 52.0, 52, 30.75, 6. `gecersiz-…` girdileri kaynaktan gelmez; girdi şemasına dayanır.
"""
KAYNAK = ("Kopyalanan tanımlar: math.py satır 15-24 (`_chain`), 34-37 (`_chain_numeric_a`), 784-802 (`SUM`); info.py satır "
          "108-123 (`ISLOGICAL`), 162-189 (`ISNUMBER`).")
OGRETI = ("Dizi argümanının öğeleri ve tek sayılar sırayla toplanır. `true` 1, `false` 0 sayılır. Dizideki metin ve `null` "
          "0 sayılır. Yuvarlama yapılmaz.")
UPSTREAM = {
    "yerel_kok": "../../../grist/kaynak/grist-core",
    "repository": "https://github.com/gristlabs/grist-core",
    "commit": "feea36f89ac0a73d72fe7e2e952f8122e7408fc6",
    "entry_path": "sandbox/grist/functions/math.py",
    "symbol": "SUM",
    "bilesen": "grist-core",
    "spdx": "Apache-2.0",
    "bildirim": ("Skillpack contributors · MIT\n"
                 "Bu pakette üçüncü taraf malzeme vardır: hesap kodu Grist'ten alınmıştır "
                 "(https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0).\n"
                 "Grist Software\nCopyright 2014-2022 Grist Labs Inc.\n"
                 "This product includes software developed at\nGrist Labs Inc. (https://www.getgrist.com/).\n"
                 "Kopyalanan tanımlar değiştirilmemiştir. Değişmemiş kaynak dosyalar references/upstream/ altında, lisans metni "
                 "licenses/grist-core-LICENSE.txt, Grist bildirimi licenses/grist-core-NOTICE.txt içindedir.\n"
                 "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
    "esleme": ("perform, `SUM(*values)` çağırır. `SUM`, `_chain`, `_chain_numeric_a` (math.py) ve `ISNUMBER`, `ISLOGICAL` "
               "(info.py) tanımları satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı."),
    "files": [
        {"upstream_path": "sandbox/grist/functions/math.py", "role": "code"},
        {"upstream_path": "sandbox/grist/functions/info.py", "role": "code"},
        {"upstream_path": "LICENSE.txt", "role": "license", "package_path": "licenses/grist-core-LICENSE.txt"},
        {"upstream_path": "NOTICE.txt", "role": "notice", "package_path": "licenses/grist-core-NOTICE.txt"},
    ],
}
ORACLE_BETIK = '''"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6
çıkarımındaki sandbox/grist; ortam: aynı commit'teki sandbox/requirements.txt kurulu Python 3.12."""
import sys
sys.path.insert(0, ".")
from functions.math import SUM
ORNEKLER = {
    "ornek-1": [[5, 15, 30]],
    "ornek-2": [[5.0, 15, 30], 2],
    "ornek-3": [5, 15, [30], [2]],
    "ornek-4": [[10.25, None, "", False, "other", 20.5]],
    "ornek-5": [[True, "3", 4], True],
}
for kimlik, argumanlar in ORNEKLER.items():
    print(kimlik, repr(SUM(*argumanlar)))
'''
