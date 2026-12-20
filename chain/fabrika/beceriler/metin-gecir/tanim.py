AD = "metin-gecir"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Pass a text value through unchanged and reject a null one. Use it between a step whose result may be "
            "null (for example a missing remote file) and a step that requires text.")
GOVDE = (
    "Yalnız veri aktarır: `metin` alanı metinse onu hiç değiştirmeden sonuç olarak verir; `null` ise girdi "
    "geçersizdir (INVALID_INPUT). Hesap yapmaz, karar vermez, metni okumaz ya da kırpmaz. Boş metin (`\"\"`) "
    "metindir, aynen geçer.\n\n"
    "Girdi: yalnız `metin` (metin ya da `null`); başka alan yok, eksik alan yok.\n\n"
    "Kullanım: veri alma adımının `content_text` sonucu (`null` olabilir) ile yalnız metin kabul eden okuma adımı "
    "arasında tür farkını kapatır. Kullanıcının isteği: \"Ara paket ekle\" (20 Aralık 2026).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["metin"],
    "description": "Aktarılacak metin; yoksa null.",
    "properties": {"metin": {"type": ["string", "null"]}},
}
SONUC_SEMASI = {"type": "string"}
BOLUMLER = ["metin-var"]
SINIRLAR = ["bos-metin"]
UCLAR = ["degismeden"]
KAPSAM = {
    "metin-var": "CSV metni aynen sonuç olur.",
    "bos-metin": "Boş metin `\"\"` geçerli, aynen geçer; `null` INVALID_INPUT.",
    "degismeden": "Baş ve sondaki boşluk, satır sonları ve Türkçe harfler değişmeden kalır.",
}
ORNEK_GECERLI = "metin-var"
ORNEK_GECERSIZ = "null-metin"
OGRETI = "Ara paket yalnız aktarır: metin geçer, yokluk (null) reddedilir. İçerik denetimi sonraki adımın işidir."
KAYNAK = "Hesap yok; CPython standart kütüphanesi dışında bir şey kullanılmaz."
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı.

## metin-var
Girdi `tarih,tutar` başlıklı iki satırlık CSV; sonuç aynı metin.

## bos-metin
`""` → `""`.

## degismeden
Baş ve sonda boşluk, `\\r\\n` satır sonu ve `ğüşiöç` harfleri içeren metin aynen döner.
"""
CSV = "tarih,tutar\n2026-01-05,1200.00\n"
GARIP = "  baş\r\nğüşiöç ÇĞİÖŞÜ\n\tson  "
VEKTORLER = [
    {"id": "metin-var", "case": "typical", "covers": ["metin-var"], "oracle": "metin-var",
     "input": {"metin": CSV}, "expected": CSV},
    {"id": "bos-metin", "case": "boundary", "covers": ["bos-metin"], "oracle": "bos-metin",
     "input": {"metin": ""}, "expected": ""},
    {"id": "null-metin", "case": "invalid", "covers": ["bos-metin"], "oracle": "sozlesme", "input": {"metin": None}},
    {"id": "degismeden", "case": "edge", "covers": ["degismeden"], "oracle": "degismeden",
     "input": {"metin": GARIP}, "expected": GARIP},
    {"id": "sayi", "case": "invalid", "oracle": "sozlesme", "input": {"metin": 5}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {"metin": "a", "kirp": True}},
]
