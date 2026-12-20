import json as _json

AD = "divkit-cevap"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Place an answer and its confidence label (K, Z, B or not counted) into one DivKit template "
            "(chat bubble, card or table) and return a DivKit document the Android app can render.")
GOVDE = (
    "Cevabı ve güven etiketini sunucudaki DivKit şablonlarından birine yerleştirir, DivKit belgesi döndürür: "
    "`{\"templates\": <sablonlar>, \"card\": {\"log_id\": \"cevap\", \"states\": [{\"state_id\": 0, \"div\": ...}]}}`. "
    "Şablonları değiştirmez, cevabı okumaz ya da düzeltmez; yalnız yerleştirir.\n\n"
    "Girdi: `sablonlar` (şablon JSON metni), `sablon` (`sohbet_balonu`, `kart`, `tablo`), `baslik`, `metin`, "
    "`satirlar`, `guven` (`K`, `Z`, `B`, `sayilmaz`). Balon yalnız `metin` ister; kart `baslik` ve `metin`; tablo "
    "`baslik` ve `satirlar`. Şablonun istemediği alan `null` olmalı, istediği alan `null` olamaz.\n\n"
    "Etiketler: K → \"K: kesin (güvenilir kaynak)\", Z → \"Z: zannî\", B → \"B: bilinmiyor\", sayilmaz → "
    "\"Gündelik sohbet, doğruluk sayılmaz\". Seviyeler kullanıcının 20 Aralık 2026 doğruluk hiyerarşisinden.")
_METIN = lambda n: {"type": ["string", "null"], "maxLength": n}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["sablonlar", "sablon", "baslik", "metin", "satirlar", "guven"],
    "description": "Şablonlar, seçilen şablon, cevabın parçaları ve güven etiketi.",
    "properties": {
        "sablonlar": {"type": "string", "minLength": 2, "maxLength": 65536},
        "sablon": {"enum": ["sohbet_balonu", "kart", "tablo"]},
        "baslik": _METIN(200), "metin": _METIN(4000),
        "satirlar": {"type": ["array", "null"], "maxItems": 200, "items": {"type": "string", "maxLength": 500}},
        "guven": {"enum": ["K", "Z", "B", "sayilmaz"]},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["templates", "card"],
    "properties": {
        "templates": {"type": "object"},
        "card": {"type": "object", "additionalProperties": False, "required": ["log_id", "states"],
                 "properties": {"log_id": {"const": "cevap"}, "states": {"type": "array", "minItems": 1, "maxItems": 1}}},
    },
}
BOLUMLER = ["balon", "kart", "tablo"]
SINIRLAR = ["bos-tablo"]
UCLAR = ["b-etiketi"]
KAPSAM = {
    "balon": "Gündelik sohbet cevabı balona yerleşir, etiket `sayilmaz`.",
    "kart": "Başlıklı K cevabı karta yerleşir.",
    "tablo": "Z etiketli iki satır tabloya yerleşir; her satır `tablo_satiri` öğesi olur.",
    "bos-tablo": "Satırsız tablo (`[]`) geçerlidir; `satirlar` boş liste kalır.",
    "b-etiketi": "Bilinmeyen cevap (B) karta \"B: bilinmiyor\" etiketiyle yerleşir.",
}
ORNEK_GECERLI = "kart"
ORNEK_GECERSIZ = "sablon-yok"
OGRETI = "Görünüm sunucudaki şablondadır; paket yalnız cevabı ve etiketini yerleştirir. Etiket cevabın güvenini gizlemez."
KAYNAK = ("Biçim: DivKit (Apache 2.0, Copyright 2022 YANDEX LLC) şablon belgesi `templates` + `card`; alan "
          "bağlama `$alan`. Hesap: CPython standart kütüphanesi `json`.")
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı.

## balon
`sohbet_balonu`, metin "Merhaba, nasılsın?", güven `sayilmaz` → div `{"type":"sohbet_balonu","guven_etiketi":"Gündelik sohbet, doğruluk sayılmaz","metin":"Merhaba, nasılsın?"}`.

## kart
`kart`, başlık "2026-01 toplamı", metin "1200.00", güven `K` → div başlık, metin ve "K: kesin (güvenilir kaynak)" etiketini taşır.

## tablo
`tablo`, başlık "Aylık toplam", satırlar "2026-01: 1200.00" ve "2026-02: 980.50", güven `Z` → div iki `tablo_satiri` öğesi ve "Z: zannî" etiketi taşır.

## bos-tablo
`satirlar` `[]` → div `satirlar` `[]`.

## b-etiketi
`kart`, başlık "Ankara nüfusu", metin "Bulunamadı", güven `B` → etiket "B: bilinmiyor".
"""
SABLON = '{"guven_satiri":{"$text":"guven_etiketi","font_size":12,"margins":{"top":4},"text_color":"#5F6368","type":"text"},"kart":{"background":[{"color":"#FFFFFF","type":"solid"}],"border":{"corner_radius":12,"stroke":{"color":"#DADCE0","width":1}},"items":[{"$text":"baslik","font_size":17,"font_weight":"bold","type":"text"},{"$text":"metin","font_size":15,"margins":{"top":6},"type":"text"},{"$guven_etiketi":"guven_etiketi","type":"guven_satiri"}],"orientation":"vertical","paddings":{"bottom":12,"left":14,"right":14,"top":12},"type":"container"},"sohbet_balonu":{"background":[{"color":"#EEF1F4","type":"solid"}],"border":{"corner_radius":14},"items":[{"$text":"metin","font_size":16,"type":"text"},{"$guven_etiketi":"guven_etiketi","type":"guven_satiri"}],"orientation":"vertical","paddings":{"bottom":10,"left":12,"right":12,"top":10},"type":"container"},"tablo":{"background":[{"color":"#FFFFFF","type":"solid"}],"border":{"corner_radius":12,"stroke":{"color":"#DADCE0","width":1}},"items":[{"$text":"baslik","font_size":17,"font_weight":"bold","type":"text"},{"$items":"satirlar","margins":{"top":6},"orientation":"vertical","type":"container"},{"$guven_etiketi":"guven_etiketi","type":"guven_satiri"}],"orientation":"vertical","paddings":{"bottom":12,"left":14,"right":14,"top":12},"type":"container"},"tablo_satiri":{"$text":"satir","font_size":14,"paddings":{"bottom":4,"top":4},"type":"text"}}'
_S = _json.loads(SABLON)


def _belge(div):
    return {"templates": _S, "card": {"log_id": "cevap", "states": [{"state_id": 0, "div": div}]}}


def _g(sablon, guven, baslik=None, metin=None, satirlar=None, sablonlar=SABLON):
    return {"sablonlar": sablonlar, "sablon": sablon, "baslik": baslik, "metin": metin, "satirlar": satirlar,
            "guven": guven}


VEKTORLER = [
    {"id": "balon", "case": "typical", "covers": ["balon"], "oracle": "balon",
     "input": _g("sohbet_balonu", "sayilmaz", metin="Merhaba, nasılsın?"),
     "expected": _belge({"type": "sohbet_balonu", "guven_etiketi": "Gündelik sohbet, doğruluk sayılmaz",
                         "metin": "Merhaba, nasılsın?"})},
    {"id": "kart", "case": "typical", "covers": ["kart"], "oracle": "kart",
     "input": _g("kart", "K", baslik="2026-01 toplamı", metin="1200.00"),
     "expected": _belge({"type": "kart", "guven_etiketi": "K: kesin (güvenilir kaynak)",
                         "baslik": "2026-01 toplamı", "metin": "1200.00"})},
    {"id": "tablo", "case": "typical", "covers": ["tablo"], "oracle": "tablo",
     "input": _g("tablo", "Z", baslik="Aylık toplam", satirlar=["2026-01: 1200.00", "2026-02: 980.50"]),
     "expected": _belge({"type": "tablo", "guven_etiketi": "Z: zannî", "baslik": "Aylık toplam",
                         "satirlar": [{"type": "tablo_satiri", "satir": "2026-01: 1200.00"},
                                      {"type": "tablo_satiri", "satir": "2026-02: 980.50"}]})},
    {"id": "bos-tablo", "case": "boundary", "covers": ["bos-tablo"], "oracle": "bos-tablo",
     "input": _g("tablo", "Z", baslik="Aylık toplam", satirlar=[]),
     "expected": _belge({"type": "tablo", "guven_etiketi": "Z: zannî", "baslik": "Aylık toplam", "satirlar": []})},
    {"id": "b-etiketi", "case": "edge", "covers": ["b-etiketi"], "oracle": "b-etiketi",
     "input": _g("kart", "B", baslik="Ankara nüfusu", metin="Bulunamadı"),
     "expected": _belge({"type": "kart", "guven_etiketi": "B: bilinmiyor", "baslik": "Ankara nüfusu",
                         "metin": "Bulunamadı"})},
    {"id": "sablon-yok", "case": "invalid", "covers": ["kart"], "oracle": "sozlesme",
     "input": _g("kart", "K", baslik="a", metin="b", sablonlar="{}")},
    {"id": "json-degil", "case": "invalid", "oracle": "sozlesme",
     "input": _g("kart", "K", baslik="a", metin="b", sablonlar="{a")},
    {"id": "balon-metinsiz", "case": "invalid", "covers": ["balon"], "oracle": "sozlesme",
     "input": _g("sohbet_balonu", "sayilmaz")},
    {"id": "balon-baslikli", "case": "invalid", "covers": ["balon"], "oracle": "sozlesme",
     "input": _g("sohbet_balonu", "sayilmaz", baslik="a", metin="b")},
    {"id": "tablo-satirsiz", "case": "invalid", "covers": ["tablo"], "oracle": "sozlesme",
     "input": _g("tablo", "Z", baslik="a")},
    {"id": "guven-yanlis", "case": "invalid", "oracle": "sozlesme", "input": _g("kart", "X", baslik="a", metin="b")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {"sablon": "kart"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": dict(_g("kart", "K", baslik="a", metin="b"), renk="mavi")},
]
