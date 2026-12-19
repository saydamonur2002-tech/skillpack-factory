"""KUDÜS: arsiv-parca-birlestir 0.1.0 test tanımı.

Parça baytları her vektörde elle seçilir; beklenen sonuç bu baytların sırayla birleşiminin, bu dosyadaki ayrı küçük
Base64 kodlayıcısıyla (`_b64`, RFC 4648 §4 tablosu) yazılmış hâlidir. Beceri kodu ve `base64` modülü kullanılmaz
(`base64` yalnız karalamada karşı sınamadır).
"""

AD = "arsiv-parca-birlestir"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Join 1 to 1000 non-empty Base64 parts in the given order into one file and return it as Base64, the "
            "joining half of a multi-part archive.")
GOVDE = (
    "Ardışık parçaları verilen sırayla birleştirip tek dosya verir (çok parçalı arşivin birleştirme yarısı).\n\n"
    "Girdi: `{\"parts\": [Base64, ...]}`; 1–1000 öğe, zorunlu, başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n"
    "- Her parça en az 1 bayt olmalıdır (boş parça geçersizdir). Parçaların boyutları eşit olmak zorunda "
    "değildir.\n\n"
    "Çıktı: `{\"content_base64\": Base64}`: parça baytlarının sırayla birleşimi. Kurala uymayan tek bir alan ya da "
    "parça bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde bayt bayt aynı "
    "çıktıyı verir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["parts"],
    "description": "Sırayla birleştirilecek 1–1000 boş olmayan parçanın Base64 metinleri.",
    "properties": {"parts": {"type": "array", "minItems": 1, "maxItems": 1000,
                             "items": {"type": "string", "pattern": B64_DESEN}}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["content_base64"],
                "properties": {"content_base64": {"type": "string", "minLength": 4, "pattern": B64_DESEN}}}
BOLUMLER = ["multi-part", "single-part"]
SINIRLAR = ["part-count", "part-min-size"]
UCLAR = ["all-byte-values", "base64-regrouping", "order-preserved", "unequal-sizes"]
KAPSAM = {
    "multi-part": "Üç parça (sözleşme örneği `he`, `ll`, `o` → `hello`) ve dörder baytlık eşit parçalar.",
    "single-part": "Tek parça aynen döner.",
    "part-count": "1 ve 1000 parça geçerli; 0 ve 1001 parça INVALID_INPUT.",
    "part-min-size": "1 baytlık parçalar geçerli; boş parça `\"\"` INVALID_INPUT.",
    "order-preserved": "Parçalar verilen sırayla birleşir, sıralanmaz.",
    "base64-regrouping": "1, 2 ve 4 baytlık parçalarda çıktı Base64'ü girdi metinlerinin art arda eklenmesi değil, "
                         "birleşik baytların yeniden kodlanmasıdır.",
    "unequal-sizes": "3000 baytlık ve 1 baytlık parçalar birlikte.",
    "all-byte-values": "0x00–0xFF baytları üç parçaya bölünmüş; birleşim 256 bayt.",
}
ORNEK_GECERLI = "ornek-hello"
ORNEK_GECERSIZ = "empty-part"
OGRETI = ("Her parça ayrı ayrı Base64'ten çözülür, baytlar verilen sırayla uç uca eklenir ve sonuç bir kez Base64'e "
          "yazılır. Parçaların boyutu ve sayısı dışında kural yoktur; boş ya da bozuk tek parça bütün girdiyi "
          "geçersiz kılar.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 41. Base64: RFC 4648 §4.\n\n"
    "Bağımsız kıyas: parça baytları elle seçilir; beklenen sonuç birleşik baytların test tanımındaki ayrı RFC 4648 "
    "kodlayıcısıyla yazılmasıdır. Karşı sınama (pakete girmez): CPython `base64.b64encode` aynı metinleri verdi.")

_ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def _b64(veri):
    """RFC 4648 §4: 3 bayt → 4 karakter, eksik grup `=` ile."""
    parcalar = []
    for i in range(0, len(veri), 3):
        grup = veri[i:i + 3]
        sayi = int.from_bytes(grup + b"\0" * (3 - len(grup)), "big")
        harf = [_ABC[(sayi >> kay) & 63] for kay in (18, 12, 6, 0)]
        if len(grup) < 3:
            harf[len(grup) + 1:] = ["="] * (3 - len(grup))
        parcalar.append("".join(harf))
    return "".join(parcalar)


BIN = [bytes([(i * 7 + 1) % 256]) for i in range(1000)]
BUYUK = (b"parca-birlestir " * 188)[:3000]
TUM = bytes(range(256))
# (parçalar, BEKLENEN_MD açıklaması)
BASARI = {
    "ornek-hello": ([b"he", b"ll", b"o"], "Sözleşme örneği: `aGU=` `bGw=` `bw==` → `he` + `ll` + `o` = `hello` → "
                                          "`aGVsbG8=`."),
    "multi-part-equal": ([b"abcd", b"efgh", b"ijkl"], "Üç × 4 bayt → `abcdefghijkl` (12 bayt) → `YWJjZGVmZ2hpamts`."),
    "single-part": ([b"tek parca\n"], "Tek parça `tek parca\\n` (10 bayt) aynen."),
    "part-count-1000": (BIN, "1000 parça, i. parça tek bayt (7i + 1) mod 256, i = 0…999; birleşim 1000 bayt."),
    "part-min-size": ([b"\x00", b"\xff", b"!"], "Üç adet 1 baytlık parça: 0x00 0xFF 0x21 → `AP8h`."),
    "order-preserved": ([b"b", b"a"], "`Yg==` sonra `YQ==` → `ba` → `YmE=` (sıralanmaz)."),
    "base64-regrouping": ([b"x", b"yz", b"1234"],
                          "`eA==` + `eXo=` + `MTIzNA==` → `xyz1234` (7 bayt) → `eHl6MTIzNA==`; girdi metinlerinin art "
                          "arda eklenmesi değil."),
    "unequal-sizes": ([BUYUK, b"."], "3000 baytlık metin parçası + 1 baytlık `.` → 3001 bayt."),
    "all-byte-values": ([TUM[:100], TUM[100:101], TUM[101:]], "0x00–0x63, 0x64, 0x65–0xFF → 0x00–0xFF (256 bayt)."),
}
COVERS = {
    "ornek-hello": ("typical", ["multi-part"]),
    "multi-part-equal": ("typical", ["multi-part"]),
    "single-part": ("typical", ["part-count", "single-part"]),
    "part-count-1000": ("boundary", ["part-count", "part-min-size"]),
    "part-min-size": ("boundary", ["part-min-size"]),
    "order-preserved": ("edge", ["order-preserved"]),
    "base64-regrouping": ("edge", ["base64-regrouping"]),
    "unequal-sizes": ("edge", ["unequal-sizes"]),
    "all-byte-values": ("edge", ["all-byte-values", "unequal-sizes"]),
}


def _md():
    import hashlib
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Beklenen = parça baytlarının verilen sırayla birleşimi, RFC 4648 §4 Base64 (3 bayt → 4 karakter, son grup "
        "`=` dolgulu). Parçalar test tanımında bayt olarak elle seçildi.", "",
        "Varsayımlar: yok.", "",
    ]
    for kimlik, (parcalar, aciklama) in BASARI.items():
        veri = b"".join(parcalar)
        satirlar += [f"## {kimlik}", "", aciklama, "",
                     f"{len(parcalar)} parça, birleşim {len(veri)} bayt, SHA-256 `{hashlib.sha256(veri).hexdigest()}`.",
                     ""]
    satirlar += ["## Geçersizler", "",
                 "`parts` boş ya da 1001 öğe; boş parça; dolgusuz (`aGU`), kanonik olmayan (`aGV=`), boşluklu, URL "
                 "alfabeli (`-_8=`), yalnız dolgu (`====`) parça; eksik, fazla ya da yanlış tipte alan → "
                 "INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": k, "case": COVERS[k][0], "covers": COVERS[k][1], "oracle": k,
     "input": {"parts": [_b64(p) for p in parcalar]}, "expected": {"content_base64": _b64(b"".join(parcalar))}}
    for k, (parcalar, _a) in BASARI.items()
] + [
    _gec("parts-empty", {"parts": []}, ["part-count"]),
    _gec("parts-1001", {"parts": [_b64(p) for p in BIN] + ["QQ=="]}, ["part-count"]),
    _gec("empty-part", {"parts": ["aGU=", "", "bw=="]}, ["part-min-size"]),
    _gec("base64-unpadded", {"parts": ["aGU", "bGw=", "bw=="]}),
    _gec("base64-non-canonical", {"parts": ["aGV=", "bGw=", "bw=="]}),
    _gec("base64-space", {"parts": ["aG U=", "bGw="]}),
    _gec("base64-newline", {"parts": ["aGU=\n", "bGw="]}),
    _gec("base64-url-alphabet", {"parts": ["-_8=", "bGw="]}),
    _gec("base64-only-padding", {"parts": ["===="]}),
    _gec("base64-extra-padding", {"parts": ["bw===", "bGw="]}),
    _gec("missing-parts", {}),
    _gec("extra-field", {"parts": ["aGU="], "name": "a.zip"}),
    _gec("parts-not-array", {"parts": "aGU="}),
    _gec("part-not-string", {"parts": ["aGU=", 5]}),
    _gec("part-null", {"parts": [None]}),
]
