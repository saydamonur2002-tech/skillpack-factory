"""tr-tumce-bol tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "tr-tumce-bol"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Split plain text into sentences: break after a full stop, question mark or exclamation mark followed by "
            "whitespace, never after a digit plus full stop, and join a line to the next when the sentence continues "
            "in lower case. Use to cut book, lecture-note or wiki text into sentences.")
GOVDE = (
    "Düz yazıyı tümcelere böler.\n\n"
    "Girdi: `metin` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Kural, sırasıyla: (1) Metin satırlara ayrılır (Python 3.12 `str.splitlines`); her satırın baş ve son boşlukları "
    "atılır. (2) Satır sonu tek başına tümce bitirmez: önceki satır boş değilse, `.` `?` `!` `:` `;` imlerinden biriyle "
    "bitmiyorsa ve bu satır küçük harfle başlıyorsa (`str.islower`) bu satır öncekine tek boşlukla eklenir. Boş satır, "
    "büyük harfle, rakamla ya da imle başlayan satır yeni tümcedir (başlık, madde). (3) Her satır, `.` `?` `!` iminden "
    "sonra gelen boşlukta bölünür; rakamdan hemen sonraki noktadan sonra bölünmez (`18. yüzyıl`). (4) Boş parçalar "
    "atılır; parçaların baş ve son boşlukları atılır.\n\n"
    "Sonuç: `tumceler` (sırasıyla). Tümcenin içi değiştirilmez; im eklenmez, silinmez.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["metin"],
    "description": "Tümcelere bölünecek düz yazı.",
    "properties": {"metin": {"type": "string"}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["tumceler"],
    "properties": {"tumceler": {"type": "array", "items": {"type": "string", "minLength": 1}}},
}
BOLUMLER = ["tek-satir", "cok-satir"]
SINIRLAR = ["bos-metin"]
UCLAR = ["baslik-satiri", "sira-sayisi", "suren-satir"]
KAPSAM = {
    "tek-satir": "Tek satırda birkaç tümce: nokta, soru imi ve ünlemden sonraki boşlukta bölünür.",
    "cok-satir": "Her satırı ayrı tümce olan metin; boş satırlar atılır.",
    "bos-metin": "Boş ya da yalnız boşluktan oluşan metin: tümce yok.",
    "baslik-satiri": "İmle bitmeyen ama ardından büyük harfli satır gelen satır (başlık) ayrı kalır.",
    "sira-sayisi": "Rakamdan sonraki nokta tümce bitirmez: `18. yüzyılda`.",
    "suren-satir": "İmle bitmeyen satırdan sonra küçük harfle başlayan satır aynı tümcedir, birleştirilir.",
}
ORNEK_GECERLI = "ornek-iki-tumce"
ORNEK_GECERSIZ = "metin-sayi"
OGRETI = ("Tümceyi im bitirir, satır sonu bitirmez. Kitap ve ders notu sayfalarında tümce satır sonunda bölünür; "
          "küçük harfle süren satır öncekinin devamıdır. Sıra sayısındaki nokta (18.) tümce sonu değildir.")
KAYNAK = ("Özgün kural (sözleşme). Beklenen sonuçlar kuraldan elle yazıldı. Kural, bu depoda ders notu sayfalarında "
          "görülen satır bölme hatası üzerine yazıldı (yarım kalan tümce: \"… koşulu kılarken,\").")
KAPSANMAYAN = ("Kapsanmayan: kısaltmalardaki nokta (`Dr.`, `vb.`) tümce sonu sayılır; büyük harfle süren satır "
               "birleştirilmez; tırnak içindeki tümce ayrı ele alınmaz.")

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle izlendi.

## tek-satir
`Kant bir filozoftur. Bilgi nedir? Dur! Tamam` → `.`, `?`, `!` sonrası boşlukta bölünür → 4 tümce.

## cok-satir
`Bir.\\n\\nİki.\\n` → satırlar `Bir.`, boş, `İki.` → 2 tümce.

## bos-metin
`` → tümce yok. `  \\n ` → satırlar boş → tümce yok.

## baslik-satiri
`Bilgi Felsefesi\\nKant bir filozoftur.` → ilk satır imle bitmiyor ama ikinci satır büyük harfle başlıyor → birleşmez → 2 parça.

## sira-sayisi
`Kant 18. yüzyılda yaşadı. Öldü.` → `18.` rakamdan sonraki nokta, bölmez; `yaşadı.` sonrası böler → 2 tümce.

## suren-satir
`Kant insanı koşul kılarken,\\nşeylerin gerçekliğini de kabul eder.` → ilk satır `,` ile bitiyor, ikinci küçük harfle başlıyor → tek tümce.
`Ali 18. yüzyılda\\nyaşadı.` → birleşir, `18.` bölmez → tek tümce.
'''


def _v(kimlik, case, covers, metin, tumceler):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": covers[0], "input": {"metin": metin},
            "expected": {"tumceler": tumceler}}


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    _v("ornek-iki-tumce", "typical", ["tek-satir"], "Kant bir filozoftur. Bilgi nedir? Dur! Tamam",
       ["Kant bir filozoftur.", "Bilgi nedir?", "Dur!", "Tamam"]),
    _v("satirlar", "typical", ["cok-satir"], "Bir.\n\nİki.\n", ["Bir.", "İki."]),
    _v("bos", "boundary", ["bos-metin"], "", []),
    _v("yalniz-bosluk", "boundary", ["bos-metin"], "  \n ", []),
    _v("baslik", "edge", ["baslik-satiri"], "Bilgi Felsefesi\nKant bir filozoftur.",
       ["Bilgi Felsefesi", "Kant bir filozoftur."]),
    _v("sira-sayisi", "edge", ["sira-sayisi"], "Kant 18. yüzyılda yaşadı. Öldü.", ["Kant 18. yüzyılda yaşadı.", "Öldü."]),
    _v("suren-satir", "edge", ["suren-satir"], "Kant insanı koşul kılarken,\nşeylerin gerçekliğini de kabul eder.",
       ["Kant insanı koşul kılarken, şeylerin gerçekliğini de kabul eder."]),
    _v("suren-sira-sayisi", "edge", ["suren-satir", "sira-sayisi"], "Ali 18. yüzyılda\nyaşadı.", ["Ali 18. yüzyılda yaşadı."]),
    _g("metin-sayi", {"metin": 5}),
    _g("alan-yok", {}),
    _g("fazla-alan", {"metin": "a", "dil": "tr"}),
]
