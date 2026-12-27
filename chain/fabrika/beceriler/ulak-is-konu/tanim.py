"""ulak-is-konu tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "ulak-is-konu"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Choose the task and the topic of a Turkish command from its analysed words: the verb the subject marker "
            "sits on is the task and the other words are the topic; a question with no verb gets the task 'anlat' and "
            "its question word is left out. Use as the matcher's first decision before searching memory.")
GOVDE = (
    "Komutun işini ve konusunu seçer. Bu, eşleştirici arayüzün (Ulak) seçimidir; vektörler yönerge verir, seçmez.\n\n"
    "Girdi: `sozler` (sırasıyla; her sözün `soz` yazılışı ve `adaylar`: `kok`, `tur`, `ekler`) ve `ozne` (Heidegger "
    "vektörünün özne, yani kişi eki verdiği sözlerin yazılışları; boş olabilir). İkisi de zorunlu, başka alan yok.\n\n"
    "Kural, sırasıyla: (1) söz yoksa `bilmiyorum` (`soz-yok`); adayı olmayan söz varsa `bilmiyorum` "
    "(`taninmayan-soz`): neyin istendiği belli değildir. (2) `ozne` içindeki sözler iştir, öteki sözler konudur "
    "(\"Soru ⇒ Gramer\"; \"Kavram sadece istenen seyi yansıtır\"). Konu yoksa `bilmiyorum` (`konu-yok`). İş sözünün "
    "adayları farklı kök veriyorsa `bilmiyorum` (`is-koku-belirsiz`); değilse iş o köktür. (3) İş sözü yoksa soru "
    "aranır: soru sözü, bütün adaylarının türünde `qst` parçası bulunan söz ya da adaylarından biri `qst` taşıyan son "
    "sözdür. Soru sözü varsa iş `anlat` olur, soru sözleri konuya girmez, `soru` doğrudur; konu kalmazsa `konu-yok`. "
    "Soru sözü de yoksa `bilmiyorum` (`is-yok`).\n\n"
    "Sonuç: `durum: tamam`, `is` (kökler, sırasıyla), `konu` (sözlerin yazılışı, sırasıyla), `soru`; ya da "
    "`durum: bilmiyorum`, `neden`.")
_ADAY = {"type": "object", "additionalProperties": False, "required": ["kok", "tur", "ekler"],
         "properties": {"kok": {"type": "string", "minLength": 1}, "tur": {"type": "string", "minLength": 1},
                        "ekler": {"type": "array", "maxItems": 32, "items": {"type": "string", "minLength": 1}}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["sozler", "ozne"],
    "description": "Komutun sözleri (aday ayrışımlarıyla) ve özne (kişi eki) veren sözler.",
    "properties": {
        "sozler": {"type": "array", "maxItems": 256, "items": {
            "type": "object", "additionalProperties": False, "required": ["soz", "adaylar"],
            "properties": {"soz": {"type": "string", "minLength": 1},
                           "adaylar": {"type": "array", "maxItems": 64, "items": _ADAY}}}},
        "ozne": {"type": "array", "maxItems": 256, "items": {"type": "string", "minLength": 1}}},
}
SONUC_SEMASI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["durum", "is", "konu", "soru"],
     "properties": {"durum": {"const": "tamam"}, "soru": {"type": "boolean"},
                    "is": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                    "konu": {"type": "array", "minItems": 1, "items": {"type": "string"}}}},
    {"type": "object", "additionalProperties": False, "required": ["durum", "neden"],
     "properties": {"durum": {"const": "bilmiyorum"},
                    "neden": {"enum": ["soz-yok", "taninmayan-soz", "konu-yok", "is-koku-belirsiz", "is-yok"]}}},
]}
BOLUMLER = ["emir", "soru"]
SINIRLAR = ["soz-yok"]
UCLAR = ["is-koku-belirsiz", "is-yok", "konu-yok", "son-soz-soru", "taninmayan-soz"]
KAPSAM = {
    "emir": "Özne veren eylem iştir, öteki sözler konudur.",
    "soru": "Eylem yok, soru sözü var: iş `anlat`, soru sözü konuya girmez.",
    "soz-yok": "Söz listesi boş: `bilmiyorum`.",
    "is-koku-belirsiz": "İş sözünün adayları farklı kök veriyor: seçilmez, `bilmiyorum`.",
    "is-yok": "Ne özne veren eylem ne soru sözü var: `bilmiyorum`.",
    "konu-yok": "Yalnız iş ya da yalnız soru sözü var: `bilmiyorum`.",
    "son-soz-soru": "Son sözün adaylarından biri soru türündeyse soru sözüdür (`ne`).",
    "taninmayan-soz": "Adayı olmayan söz varsa neyin istendiği belli değildir: `bilmiyorum`.",
}
ORNEK_GECERLI = "ornek-kant-anlat"
ORNEK_GECERSIZ = "ozne-yok"
OGRETI = ("Komut iki parçadır: ne yapılacak (iş) ve ne hakkında (konu). İşi dilbilgisi gösterir: kişi eki taşıyan "
          "eylem. Soru tümcesinde eylem yoktur; soru sözü cevabın istendiğini gösterir ve iş anlatmaktır. Bilinmeyen "
          "söz varken seçim yapılmaz.")
KAYNAK = ("Özgün kural (sözleşme). Dayanak ustanın tümceleri: \"Soru ⇒ Gramer. Cevap şekli ⇒ Data aktarılır.\", "
          "\"Kavram sadece istenen seyi yansıtır\", \"vektorlerin yönerge olduguny seçimin eşlestirici arayüze<ulaga> "
          "ait oldıgunu unutma.\", \"Sor=>ulak cevaplayacak\". Okuma Claude'undur. Tür etiketleri girdiyle gelir "
          "(bu depoda TRmorph; soru türü `qst`). Beklenen sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = "Kapsanmayan: özne veren sözleri bulma (`dil-nesne` işidir), kök bulma, soruya özgü ayrı bir iş (her soru `anlat` alır)."

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle izlendi.

## emir
`Kant'ı` (Kant), `anlat` (anlat; V imp 2s); özne `anlat` → iş `anlat`, konu `Kant'ı`, soru değil.

## soru
`Kant` (Kant; N:prop), `nedir` (ne; Adj:qst … | Prn:qst …); özne yok → `nedir` bütün adayları `qst` → soru sözü → iş `anlat`, konu `Kant`, soru.

## soz-yok
Boş liste → `bilmiyorum`, `soz-yok`.

## is-koku-belirsiz
`Kant'ı`, `açıklar` (açık | açıkla); özne `açıklar` → iş kökü iki aday → `is-koku-belirsiz`.

## is-yok
`Kant`, `filozof` (ikisi de ad); özne yok, soru sözü yok → `is-yok`.

## konu-yok
`anlat`; özne `anlat` → konu yok → `konu-yok`. Yalnız `nedir` → soru sözü var, konu yok → `konu-yok`.

## son-soz-soru
`bağı` (bağ; N), `ne` (Adj:qst | Cnj:coo): `ne` son söz ve bir adayı `qst` → soru sözü → iş `anlat`, konu `bağı`.
`ne` başta ise (`ne`, `bağı`): bütün adayları `qst` değil ve son söz değil → soru sözü değil → `is-yok`.

## taninmayan-soz
`Zzqxw` (aday yok), `anlat` → `taninmayan-soz`.
'''

_K = {"soz": "Kant'ı", "adaylar": [{"kok": "Kant", "tur": "N:prop", "ekler": ["acc"]}, {"kok": "Kant", "tur": "N:prop", "ekler": ["p3s"]}]}
_KY = {"soz": "Kant", "adaylar": [{"kok": "Kant", "tur": "N:prop", "ekler": []}]}
_A = {"soz": "anlat", "adaylar": [{"kok": "anlat", "tur": "V", "ekler": ["imp", "2s"]}]}
_N = {"soz": "nedir", "adaylar": [{"kok": "ne", "tur": "Adj:qst", "ekler": ["0", "V", "cpl:pres", "3s", "dir"]},
                                  {"kok": "ne", "tur": "Prn:qst", "ekler": ["0", "V", "cpl:pres", "3s", "dir"]}]}
_NE = {"soz": "ne", "adaylar": [{"kok": "ne", "tur": "Adj:qst", "ekler": []}, {"kok": "ne", "tur": "Cnj:coo", "ekler": []}]}
_B = {"soz": "bağı", "adaylar": [{"kok": "bağ", "tur": "N", "ekler": ["acc"]}]}
_AC = {"soz": "açıklar", "adaylar": [{"kok": "açık", "tur": "Adj", "ekler": ["pl"]}, {"kok": "açıkla", "tur": "V", "ekler": ["aor"]}]}
_F = {"soz": "filozof", "adaylar": [{"kok": "filozof", "tur": "N", "ekler": []}]}
_Z = {"soz": "Zzqxw", "adaylar": []}


def _v(kimlik, case, covers, sozler, ozne, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": covers[0], "input": {"sozler": sozler, "ozne": ozne},
            "expected": beklenen}


def _t(isler, konu, soru=False):
    return {"durum": "tamam", "is": isler, "konu": konu, "soru": soru}


def _b(neden):
    return {"durum": "bilmiyorum", "neden": neden}


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    _v("ornek-kant-anlat", "typical", ["emir"], [_K, _A], ["anlat"], _t(["anlat"], ["Kant'ı"])),
    _v("kant-nedir", "typical", ["soru"], [_KY, _N], [], _t(["anlat"], ["Kant"], True)),
    _v("bos", "boundary", ["soz-yok"], [], [], _b("soz-yok")),
    _v("is-koku-belirsiz", "edge", ["is-koku-belirsiz"], [_K, _AC], ["açıklar"], _b("is-koku-belirsiz")),
    _v("is-yok", "edge", ["is-yok"], [_KY, _F], [], _b("is-yok")),
    _v("yalniz-is", "edge", ["konu-yok"], [_A], ["anlat"], _b("konu-yok")),
    _v("yalniz-soru", "edge", ["konu-yok"], [_N], [], _b("konu-yok")),
    _v("son-soz-ne", "edge", ["son-soz-soru"], [_B, _NE], [], _t(["anlat"], ["bağı"], True)),
    _v("basta-ne", "edge", ["son-soz-soru"], [_NE, _B], [], _b("is-yok")),
    _v("taninmayan", "edge", ["taninmayan-soz"], [_Z, _A], ["anlat"], _b("taninmayan-soz")),
    _g("ozne-yok", {"sozler": [_A]}),
    _g("fazla-alan", {"sozler": [_A], "ozne": [], "dil": "tr"}),
    _g("ozne-bos-soz", {"sozler": [_A], "ozne": [""]}),
    _g("aday-eksik", {"sozler": [{"soz": "ev", "adaylar": [{"kok": "ev"}]}], "ozne": []}),
]
