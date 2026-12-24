"""ulak-sec tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "ulak-sec"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Decide whether a memory sentence is taken for a topic, from the directives of the Heidegger and "
            "Weisgerber vectors: the topic must be the sentence's object or a bare noun that can be its subject, and "
            "the sentence must state something (no question, command or wish). Use as the matcher's selection step.")
GOVDE = (
    "Hafızadan gelen bir tümce konu için alınır mı, onu seçer. Bu, eşleştirici arayüzün (Ulak) seçimidir; vektörler "
    "yönerge verir, seçmez.\n\n"
    "Girdi: `tumce` (tümcenin yazısı), `konu` (konu kavramı: kök, küçük harfle), `nesne` ve `yalin` (o tümce için "
    "`dil-nesne` vektörünün verdiği listeler: `sozcuk`, `kavram`), `baglam` (o tümce için `dil-baglam` vektörünün "
    "verdiği liste: `sozcuk`, `gramer`). Beşi de zorunlu, başka alan yok.\n\n"
    "Kural, sırasıyla: (1) Heidegger yönergesi (\"Tümcenşn hitap ettigi nesneyi bilirler.\", \"Özne-nesne ilişkisini "
    "belirtir\"): `konu`, `nesne` ya da `yalin` listesindeki bir kavrama eşit değilse tümce konuya hitap etmez; "
    "alınmaz, `yonerge: Heidegger`. (2) Weisgerber yönergesi (\"Nesnel bir durum bildirme en tutarlı olandır.\"): tümce, "
    "sondaki boşluklar ve kapanış imleri (`\"` `'` `”` `’` `»` `)` `]`) atıldıktan sonra `?` ile bitiyorsa, ya da "
    "`baglam` içinde bütün gramer adayları soru eki (türün ilk parçası `Q`), emir (`imp`) ya da istek (`opt`) olan "
    "bir söz varsa tümce durum bildirmez; alınmaz, `yonerge: Weisgerber`. (3) Değilse alınır.\n\n"
    "Sonuç: `alir` (doğru / yanlış) ve `yonerge` (almadıysa hangi yönergeyle: `Heidegger` ya da `Weisgerber`; "
    "aldıysa `null`). Adaylar arasında seçim yapılmaz: emir sayılmak için bütün adaylar emir olmalıdır.")
_SK = {"type": "array", "maxItems": 512, "items": {
    "type": "object", "additionalProperties": False, "required": ["sozcuk", "kavram"],
    "properties": {"sozcuk": {"type": "string"}, "kavram": {"type": "string"}}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["tumce", "konu", "nesne", "yalin", "baglam"],
    "description": "Tümce, konu kavramı ve o tümcenin Heidegger ile Weisgerber vektörleri.",
    "properties": {
        "tumce": {"type": "string"}, "konu": {"type": "string", "minLength": 1}, "nesne": _SK, "yalin": _SK,
        "baglam": {"type": "array", "maxItems": 512, "items": {
            "type": "object", "additionalProperties": False, "required": ["sozcuk", "gramer"],
            "properties": {"sozcuk": {"type": "string"},
                           "gramer": {"type": "array", "minItems": 1, "maxItems": 64,
                                      "items": {"type": "string", "minLength": 1}}}}}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["alir", "yonerge"],
    "properties": {"alir": {"type": "boolean"}, "yonerge": {"enum": ["Heidegger", "Weisgerber", None]}},
}
BOLUMLER = ["konu-ozne", "konu-nesne", "konu-baska-halde"]
SINIRLAR = ["vektor-bos"]
UCLAR = ["emir-tumcesi", "emir-adayi-belirsiz", "soru-imi", "soru-eki"]
KAPSAM = {
    "konu-ozne": "Konu yalın ad olarak geçiyor (özne olabilir) ve tümce durum bildiriyor: alınır.",
    "konu-nesne": "Konu belirtme hâlinde (nesne) ve tümce durum bildiriyor: alınır.",
    "konu-baska-halde": "Konu ne nesne ne yalın (`Kant'a göre`): Heidegger yönergesiyle alınmaz.",
    "vektor-bos": "Nesne ve yalın listeleri boş: Heidegger yönergesiyle alınmaz.",
    "emir-tumcesi": "Bütün adayları emir olan bir söz var: Weisgerber yönergesiyle alınmaz.",
    "emir-adayi-belirsiz": "Sözün yalnız bir adayı emir, öteki değil: emir sayılmaz, tümce alınır.",
    "soru-imi": "Tümce `?` ile bitiyor (kapanış iminden önce de olsa): Weisgerber yönergesiyle alınmaz.",
    "soru-eki": "Soru eki (`Q` türü) olan söz var: Weisgerber yönergesiyle alınmaz.",
}
ORNEK_GECERLI = "ornek-ozne"
ORNEK_GECERSIZ = "konu-bos"
OGRETI = ("Bir tümce konuyu anıyor diye konuyu anlatmaz. Konu o tümcede özne ya da nesneyse tümce ona hitap eder; "
          "`Kant'a göre`, `Kant'ın` gibi hâllerde konu başka bir şeyin yanında durur. Soru, emir ve istek bir durum "
          "bildirmez. Seçimi arayüz yapar; vektörler yalnız bildirir.")
KAYNAK = ("Özgün kural (sözleşme). Dayanak ustanın tümceleri: \"Tümcenşn hitap ettigi nesneyi bilirler.\", "
          "\"Özne-nesne ilişkisini belirtir\", \"Nesnel bir durum bildirme en tutarlı olandır.\", \"vektorlerin "
          "yönerge olduguny seçimin eşlestirici arayüze<ulaga> ait oldıgunu unutma.\" Okuma Claude'undur. Beklenen "
          "sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = ("Kapsanmayan: vektörleri hesaplama (`dil-nesne`, `dil-baglam` işidir), yalın adın gerçekten özne olup "
               "olmadığı, tümcenin doğruluğu, başlık ve yarım tümceyi ayırma, tamlayan hâlindeki konu.")

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle izlendi. Konu `kant`.

## konu-ozne
`Kant bir filozoftur.`; yalın: `Kant` (kant); bağlam eylemsiz, soru yok → alınır.

## konu-nesne
`Öğrenciler Kant'ı okur.`; nesne: `Kant'ı` (kant) → alınır.

## konu-baska-halde
`Kant'a göre bilgi deneyden doğar.`; nesne yok; yalın: `bilgi` (bilgi) → `kant` listede yok → alınmaz, Heidegger.

## vektor-bos
Nesne ve yalın boş → alınmaz, Heidegger.

## emir-tumcesi
`Kant'ı anlat.`; nesne `Kant'ı` (kant) → Heidegger geçer; `anlat` grameri yalnız `V imp 2s` → alınmaz, Weisgerber.

## emir-adayi-belirsiz
`Kant'ı oku.`; `oku` grameri `V imp 2s` ve `N acc` (ok + u) → bütün adaylar emir değil → alınır.

## soru-imi
`Kant kimdir?` → `?` ile bitiyor → alınmaz, Weisgerber. `"Kant kimdir?")` → kapanış imleri atılınca `?` → alınmaz.

## soru-eki
`Kant filozof mu` ; `mu` grameri `Q` → alınmaz, Weisgerber.
'''

_KANT_Y = [{"sozcuk": "Kant", "kavram": "kant"}]
_KANT_N = [{"sozcuk": "Kant'ı", "kavram": "kant"}]


def _v(kimlik, case, covers, tumce, nesne, yalin, baglam, alir, yonerge=None):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": covers[0],
            "input": {"tumce": tumce, "konu": "kant", "nesne": nesne, "yalin": yalin, "baglam": baglam},
            "expected": {"alir": alir, "yonerge": yonerge}}


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


def _b(*ciftler):
    return [{"sozcuk": s, "gramer": g} for s, g in ciftler]


VEKTORLER = [
    _v("ornek-ozne", "typical", ["konu-ozne"], "Kant bir filozoftur.", [], _KANT_Y,
       _b(("Kant", ["N:prop"]), ("bir", ["Det:indef"]), ("filozoftur", ["N 0 V cpl:pres 3s dir"])), True),
    _v("nesne", "typical", ["konu-nesne"], "Öğrenciler Kant'ı okur.", _KANT_N, [{"sozcuk": "Öğrenciler", "kavram": "öğrenci"}],
       _b(("Öğrenciler", ["N pl"]), ("Kant'ı", ["N:prop acc", "N:prop p3s"]), ("okur", ["V aor 3s"])), True),
    _v("baska-hal", "typical", ["konu-baska-halde"], "Kant'a göre bilgi deneyden doğar.", [],
       [{"sozcuk": "bilgi", "kavram": "bilgi"}],
       _b(("Kant'a", ["N:prop dat"]), ("göre", ["Postp:datC"]), ("bilgi", ["N"]), ("deneyden", ["N abl"]), ("doğar", ["V aor 3s"])),
       False, "Heidegger"),
    _v("vektor-bos", "boundary", ["vektor-bos"], "Kant'ın görüşü.", [], [], [], False, "Heidegger"),
    _v("emir", "edge", ["emir-tumcesi"], "Kant'ı anlat.", _KANT_N, [],
       _b(("Kant'ı", ["N:prop acc", "N:prop p3s"]), ("anlat", ["V imp 2s"])), False, "Weisgerber"),
    _v("emir-belirsiz", "edge", ["emir-adayi-belirsiz"], "Kant'ı oku.", _KANT_N, [],
       _b(("Kant'ı", ["N:prop acc", "N:prop p3s"]), ("oku", ["V imp 2s", "N acc"])), True),
    _v("soru-imi", "edge", ["soru-imi"], "Kant kimdir?", [], _KANT_Y, _b(("Kant", ["N:prop"]), ("kimdir", ["Prn:qst 0 V cpl:pres 3s dir"])),
       False, "Weisgerber"),
    _v("soru-imi-kapanis", "edge", ["soru-imi"], "\"Kant kimdir?\") ", [], _KANT_Y, _b(("Kant", ["N:prop"])), False, "Weisgerber"),
    _v("soru-eki", "edge", ["soru-eki"], "Kant filozof mu", [], _KANT_Y,
       _b(("Kant", ["N:prop"]), ("filozof", ["N"]), ("mu", ["Q"])), False, "Weisgerber"),
    _g("konu-bos", {"tumce": "a", "konu": "", "nesne": [], "yalin": [], "baglam": []}),
    _g("alan-eksik", {"tumce": "a", "konu": "kant", "nesne": [], "yalin": []}),
    _g("fazla-alan", {"tumce": "a", "konu": "kant", "nesne": [], "yalin": [], "baglam": [], "esik": 1}),
    _g("gramer-bos", {"tumce": "a", "konu": "kant", "nesne": [], "yalin": [], "baglam": [{"sozcuk": "a", "gramer": []}]}),
]
