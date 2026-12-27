"""rar-butunle tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "rar-butunle"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Join ordered parts (words, roots or sentences) into one whole by the RAR rule: every part counts 1, the "
            "only bond is juxtaposition, and the whole counts 1. Use when parts must be combined without weights, "
            "priorities or scoring.")
GOVDE = (
    "Yan yana gelen parçaları RAR ilkesiyle tek bütüne eşitler.\n\n"
    "Girdi: `parcalar` (en az bir, en çok 4096 parça; her biri boş olmayan metin); zorunlu, başka alan yok.\n\n"
    "Kural: her parça 1 değerindedir; parçalar arasındaki tek bağ artıdır (yan yana gelme); bütün de 1 değerindedir "
    "(1 + 1 = 1). Parça sayısı, uzunluğu ya da yinelenmesi değeri değiştirmez. Parçaların sırası korunur. `degil` "
    "alanı, parçalardan biri `değil` sözüyse (`DEĞİL`, `Değil` dahil) `true` olur; `değil` ayırmaz, doğru / yanlış "
    "değeri üretilmez.\n\n"
    "Sonuç: `deger` (1), `parca_sayisi`, `bag` (`+`), `parcalar` (sırasıyla `sira`, `parca`, `deger`: 1), `degil`. "
    "Beceri anlam, doğruluk, benzerlik ya da öncelik hesaplamaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["parcalar"],
    "description": "Sırasıyla bütünlenecek parçalar.",
    "properties": {"parcalar": {"type": "array", "minItems": 1, "maxItems": 4096,
                                "items": {"type": "string", "minLength": 1}}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["deger", "parca_sayisi", "bag", "parcalar", "degil"],
    "properties": {
        "deger": {"const": 1}, "parca_sayisi": {"type": "integer", "minimum": 1}, "bag": {"const": "+"},
        "degil": {"type": "boolean"},
        "parcalar": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["sira", "parca", "deger"],
            "properties": {"sira": {"type": "integer", "minimum": 1}, "parca": {"type": "string"}, "deger": {"const": 1}}}},
    },
}
BOLUMLER = ["cok-parca"]
SINIRLAR = ["tek-parca"]
UCLAR = ["degil-parcasi", "yinelenen-parca"]
KAPSAM = {
    "cok-parca": "Birden çok parça: sıra korunur, her parça 1, bütün 1.",
    "tek-parca": "Tek parça: bütün yine 1'dir.",
    "degil-parcasi": "`değil` parçası ayırmaz; `degil` alanı `true` olur (büyük harfli yazım dahil).",
    "yinelenen-parca": "Aynı parça iki kez gelirse iki ayrı parçadır; değeri değişmez.",
}
ORNEK_GECERLI = "ornek-uc-parca"
ORNEK_GECERSIZ = "bos-liste"
OGRETI = ("RAR ilkesinde her parça 1'dir ve bütün de 1'dir: 1 + 1 = 1. Parçalar arasındaki tek bağ yan yana gelmedir; "
          "öncelik, ağırlık ya da puan yoktur. `değil` sözü bütünü bölmez. Beceri yalnız bunu yazar: sırayı korur, "
          "saymaz dışında bir şey hesaplamaz.")
KAYNAK = ("Özgün kural (sözleşme). Kural Savaş Göktaş'ın Kökses Teorisi'ndeki RAR ilkesinin (s. 129-130, 102-103) "
          "ustanın seçtiği okumasıdır; kitaptan kod ya da metin alınmadı. Beklenen sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = "Kapsanmayan: parçaların anlamı, doğruluğu, sıralanması ya da eşleştirilmesi (bağlanma `rar-baglanir` işidir)."

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle yazıldı: her parça 1, bağ `+`, bütün 1; sıra girdideki sıra; `degil` yalnız `değil` parçası varsa.

## cok-parca
`ben`, `okula`, `gidiyorum` → 3 parça; sıra 1, 2, 3; bütün 1; `degil` false.

## tek-parca
`ev` → 1 parça; bütün 1.

## degil-parcasi
`bu`, `Değil` → 2 parça; `degil` true (büyük harf küçültülerek karşılaştırılır).

## yinelenen-parca
`olmaz`, `olmaz` → 2 parça, ikisi de 1; bütün 1.
'''


def _s(parcalar, degil=False):
    return {"deger": 1, "parca_sayisi": len(parcalar), "bag": "+", "degil": degil,
            "parcalar": [{"sira": i, "parca": p, "deger": 1} for i, p in enumerate(parcalar, 1)]}


VEKTORLER = [
    {"id": "ornek-uc-parca", "case": "typical", "covers": ["cok-parca"], "oracle": "cok-parca",
     "input": {"parcalar": ["ben", "okula", "gidiyorum"]}, "expected": _s(["ben", "okula", "gidiyorum"])},
    {"id": "tek-parca", "case": "boundary", "covers": ["tek-parca"], "oracle": "tek-parca",
     "input": {"parcalar": ["ev"]}, "expected": _s(["ev"])},
    {"id": "degil", "case": "edge", "covers": ["degil-parcasi"], "oracle": "degil-parcasi",
     "input": {"parcalar": ["bu", "Değil"]}, "expected": _s(["bu", "Değil"], True)},
    {"id": "yinelenen", "case": "edge", "covers": ["yinelenen-parca"], "oracle": "yinelenen-parca",
     "input": {"parcalar": ["olmaz", "olmaz"]}, "expected": _s(["olmaz", "olmaz"])},
    {"id": "bos-liste", "case": "invalid", "covers": [], "oracle": "sozlesme", "input": {"parcalar": []}},
    {"id": "bos-parca", "case": "invalid", "covers": [], "oracle": "sozlesme", "input": {"parcalar": ["ev", ""]}},
    {"id": "parca-sayi", "case": "invalid", "covers": [], "oracle": "sozlesme", "input": {"parcalar": ["ev", 3]}},
    {"id": "fazla-alan", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": {"parcalar": ["ev"], "bag": "+"}},
    {"id": "alan-yok", "case": "invalid", "covers": [], "oracle": "sozlesme", "input": {}},
]
