from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-group-sum"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Group the rows of the shared table by one or more key columns and sum decimal columns exactly. Use it "
            "for totals per line, per product, per day or any other key.")
GOVDE = (
    "Satırları `keys` sütunlarının değerlerine göre gruplar ve `sum_columns` sütunlarını her grupta toplar. Sonuç "
    "tablosunun sütunları önce `keys`, sonra `sum_columns` sırasıyladır; gruplar ilk görüldükleri sırada gelir. "
    "Anahtar değerleri metin olarak karşılaştırılır (`H1` ile `h1` ayrı gruptur).\n\n"
    "Birimler: toplanan değerler birimsiz ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`). Toplam kesindir ve "
    "yuvarlanmaz; kesir basamağı gruptaki en çok kesir basamağı kadardır (`1.50` + `1` = `2.50`). `-0` yazılmaz.\n\n"
    "Önkoşullar: `keys` ve `sum_columns` boş değil, kendi içinde benzersiz, ortak sütunsuz ve hepsi tabloda var. "
    "Toplam 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo satırsız sonuç verir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "keys", "sum_columns"],
    "description": "Tablo, gruplama sütunları ve toplanacak ondalık sütunlar.",
    "properties": {
        "table": TABLO,
        "keys": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "sum_columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-key", "single-key"]
SINIRLAR = ["integer-digits-max", "no-rows"]
UCLAR = ["mixed-scale", "negative-zero"]
KAPSAM = {
    "single-key": "Tek anahtar sütunu, birden çok toplam sütunu.",
    "multi-key": "Birden çok anahtar sütunu; grup anahtarı değerlerin birlikte eşitliğidir.",
    "integer-digits-max": "32 tam basamaklı toplam geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sonuç sütunları yazılır, `rows` boş.",
    "mixed-scale": "Farklı kesir basamakları en uzun olana göre yazılır.",
    "negative-zero": "Sıfır toplam `-0.0` değil `0.0` yazılır.",
}
ORNEK_GECERLI = "single-key"
ORNEK_GECERSIZ = "key-also-sum"
OGRETI = ("Gruplama sırası ilk görülme sırasıdır; sıralama ayrı bir beceridir. Toplam yuvarlanmaz, girdideki "
          "ondalıklar kayıpsız toplanır.")
KAYNAK = "Hesap: CPython standart kütüphanesi `decimal` (100 basamak bağlam), ortak `fabrika/tablo.py` gömülü."

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı.

## single-key
hat'a göre: H1 = 360 + 360 = 720 toplam, 350 + 350 = 700 sağlam; H2 = 300 ve 290. Sıra H1, H2.

## multi-key
(hat, vardiya): (H1, V1) = 240 + 200.5 = 440.5; (H1, V2) = 180; (H2, V1) = 60. Sıra ilk görülme.

## integer-digits-max
50000000000000000000000000000000 + 49999999999999999999999999999999 = 99999999999999999999999999999999
(32 basamak). 50000000000000000000000000000000 iki kez = 100000000000000000000000000000000 (33) → INVALID_INPUT.

## no-rows
columns [k, v], rows [].

## mixed-scale
1.50 + 1 = 2.50.

## negative-zero
-1.5 + 1.5 = 0.0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
TOPLA = lambda tablo, anahtar, toplam: {"table": tablo, "keys": anahtar, "sum_columns": toplam}  # noqa: E731
BUYUK = "5" + "0" * 31
VEKTORLER = [
    {"id": "single-key", "case": "typical", "covers": ["single-key"], "oracle": "single-key",
     "input": TOPLA(T(["hat", "toplam_adet", "saglam_adet"],
                      [["H1", "360", "350"], ["H2", "300", "290"], ["H1", "360", "350"]]),
                    ["hat"], ["toplam_adet", "saglam_adet"]),
     "expected": {"table": T(["hat", "toplam_adet", "saglam_adet"], [["H1", "720", "700"], ["H2", "300", "290"]])}},
    {"id": "multi-key", "case": "typical", "covers": ["multi-key"], "oracle": "multi-key",
     "input": TOPLA(T(["dk", "hat", "vardiya"],
                      [["240", "H1", "V1"], ["180", "H1", "V2"], ["200.5", "H1", "V1"], ["60", "H2", "V1"]]),
                    ["hat", "vardiya"], ["dk"]),
     "expected": {"table": T(["hat", "vardiya", "dk"], [["H1", "V1", "440.5"], ["H1", "V2", "180"], ["H2", "V1", "60"]])}},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": TOPLA(T(["k", "v"], [["x", BUYUK], ["x", "4" + "9" * 31]]), ["k"], ["v"]),
     "expected": {"table": T(["k", "v"], [["x", "9" * 32]])}},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TOPLA(T(["k", "v"], [["x", BUYUK], ["x", BUYUK]]), ["k"], ["v"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TOPLA(T(["v", "k"], []), ["k"], ["v"]), "expected": {"table": T(["k", "v"], [])}},
    {"id": "mixed-scale", "case": "edge", "covers": ["mixed-scale"], "oracle": "mixed-scale",
     "input": TOPLA(T(["k", "v"], [["x", "1.50"], ["x", "1"]]), ["k"], ["v"]),
     "expected": {"table": T(["k", "v"], [["x", "2.50"]])}},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": TOPLA(T(["k", "v"], [["x", "-1.5"], ["x", "1.5"]]), ["k"], ["v"]),
     "expected": {"table": T(["k", "v"], [["x", "0.0"]])}},
    {"id": "key-also-sum", "case": "invalid", "oracle": "sozlesme",
     "input": TOPLA(T(["k", "v"], [["1", "2"]]), ["k"], ["k", "v"])},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": TOPLA(T(["k", "v"], [["x", "2"]]), ["k"], ["yok"])},
    {"id": "not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": TOPLA(T(["k", "v"], [["x", "1e3"]]), ["k"], ["v"])},
    {"id": "empty-keys", "case": "invalid", "oracle": "sozlesme", "input": TOPLA(T(["k", "v"], []), [], ["v"])},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**TOPLA(T(["k", "v"], []), ["k"], ["v"]), "order": "asc"}},
]
