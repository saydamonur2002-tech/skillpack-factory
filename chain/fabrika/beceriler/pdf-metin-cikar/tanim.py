"""KUDÜS: pdf-metin-cikar 0.1.0 test tanımı.

Girdi PDF'leri PDF kütüphanesi kullanılmadan, ISO 32000-1'deki yapıya göre bayt bayt elle kurulur: `%PDF-1.4`
başlığı, katalog, sayfa ağacı, sayfa nesneleri, standart 14 yazı tipinden Helvetica ya da Courier (Type1,
WinAnsiEncoding) kaynağı, içerik akışları, yazılırken sayılan xref ofsetleri ve trailer (`_pdf`). Şifreli girdi
ISO 32000-1 §7.6.3 algoritma 2, 3 ve 4 ile (RC4 40 bit, R2) ayrı küçük RC4 yazımıyla kurulur. Sıkıştırılmış akışlar
elle yazılmış saklanan (stored) Deflate bloğu ya da sabit onaltılık zlib baytlarıdır. Base64 ayrı küçük
kodlayıcıyla (`_b64`). Beklenen metin içerik akışındaki metin işleçlerinden elle yazılır; beceri kodu ve pypdf
çıktısı kullanılmaz.
"""

import hashlib
import zlib

AD = "pdf-metin-cikar"
SURUM = "0.1.1"
GOMULU = []
EK_BAGIMLILIK = [{"ad": "pypdf", "surum": "6.17.0", "dagitim": "pypdf-6.17.0-py3-none-any.whl",
                  "sha256": "5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5",
                  "spdx": "BSD-3-Clause", "hak_sahibi": "Mathieu Fenniak ve katkıcılar",
                  "lisans_dosyasi": "pypdf-6.17.0-LICENSE"}]
DOGRULUK = "kismi"
ACIKLAMA = ("Extract the text of every page of a Base64-encoded PDF with pypdf 6.17.0 in its default mode and return "
            "it as a shared table of page number and text, rejecting non-PDF, encrypted or page-less documents.")
GOVDE = (
    "Base64 olarak verilen bir PDF belgesinin her sayfasındaki metni pypdf 6.17.0 ile çıkarır; sayfa numarası ve "
    "metni ortak tablo olarak verir. PDF/Markdown ve PDF/Word işlevlerinin ortak parçasıdır. Çalışma zamanı "
    "bağımlılığı pypdf 6.17.0 (`pypdf-6.17.0-py3-none-any.whl`, SHA-256 "
    "`5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5`, BSD-3-Clause); sarmalama kodu özgündür.\n\n"
    "Girdi: `{\"pdf_base64\": Base64}`; tek alan, zorunlu; başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir.\n"
    "- Bayt dizisi `%PDF-` ile başlamalıdır. Belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, "
    "şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da metin çıkarma sırasında "
    "pypdf'in fırlattığı her hata girdiyi geçersiz yapar.\n"
    "- Her sayfa için metin `PageObject.extract_text()` ile, varsayılan kipte (düzen kipi kapalı, bağımsız "
    "değişkensiz) çıkarılır ve hiçbir değişiklik yapılmadan yazılır (boşluklar, satır sonları aynen).\n\n"
    "Çıktı: `{\"table\": {\"columns\": [\"page\", \"text\"], \"rows\": [[\"1\", metin], [\"2\", metin], ...]}}`; "
    "`page` 1'den başlayan ondalık tam sayı metni, sayfa sırası belge sırası. Metni olmayan sayfada `text` boş "
    "metindir.\n\n"
    "Kurala uymayan girdi bütünüyle INVALID_INPUT olur; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde bayt "
    "bayt aynı çıktıyı verir; pypdf sürümü künyede sabittir. Girdi sınırı 65.536 bayt olduğu için PDF en çok "
    "yaklaşık 48 KB olabilir. Taranmış (görüntü) sayfalarda metin yoktur; OCR yapılmaz.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pdf_base64"],
    "description": "Metni çıkarılacak PDF belgesinin Base64 metni (standart alfabe, dolgulu, kanonik).",
    "properties": {"pdf_base64": {"type": "string", "pattern": B64_DESEN}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table"],
    "properties": {"table": {
        "type": "object", "additionalProperties": False, "required": ["columns", "rows"],
        "description": "Ortak tablo: sabit sütunlar page ve text; her sayfa için bir satır, belge sırasıyla.",
        "properties": {
            "columns": {"const": ["page", "text"]},
            "rows": {"type": "array", "minItems": 1, "items": {
                "type": "array", "minItems": 2, "maxItems": 2,
                "prefixItems": [{"type": "string", "pattern": "^[1-9][0-9]*$"}, {"type": "string"}],
                # 0.1.1: öğe türü açıkça bildirilir (iki öğe de metin). Çıktı değişmedi; yalnız bildirim. Plan denetimi
                # tablo tüketen pakete (ör. table-xlsx-write) bağlarken dizi öğesinin türünü arar.
                "items": {"type": "string"}}},
        }}},
}
BOLUMLER = ["multi-page", "single-page"]
SINIRLAR = ["input-size", "page-count", "pdf-header"]
UCLAR = ["contents-array", "courier-font", "empty-page", "encrypted", "escaped-parens", "flate-stream",
         "hex-string", "line-breaks", "page-tree-order", "tj-kerning", "whitespace-verbatim", "winansi-octal"]
KAPSAM = {
    "single-page": "Tek sayfa, tek `Tj` (sözleşme örneği `Merhaba`) ve iki `Tj` arka arkaya aynı satırda.",
    "multi-page": "Üç sayfa (ortadaki boş); her sayfa kendi satırı, `page` 1, 2, 3.",
    "page-count": "1 ve 12 sayfa geçerli (`page` `10`, `11`, `12` sıfırsız ondalık); 0 sayfa (`/Kids []`) "
                  "INVALID_INPUT.",
    "pdf-header": "İkili açıklama satırı olmayan `%PDF-1.7` başlığı geçerli; başta boşluk, küçük harf `%pdf-`, PDF olmayan ve "
                  "0 baytlık içerik INVALID_INPUT.",
    "input-size": "Girdi sınırına sığan en büyük PDF (49.137 bayt, girdi JSON'u 65.533 bayt), tek sayfada 48.524 "
                  "karakterlik metin.",
    "empty-page": "Boş içerik akışı, yalnız `BT ET` ve yalnız çizim işleçleri olan sayfada `text` boş metin.",
    "encrypted": "RC4 40 bit (R2) `/Encrypt` sözlüklü belge, kullanıcı parolası boş olsa da INVALID_INPUT.",
    "escaped-parens": "Dizgede `\\(`, `\\)` ve `\\\\` kaçışları; `TJ` dizisinde kaçışlı parantez; kaçışsız dengeli "
                      "parantez.",
    "flate-stream": "`/Filter /FlateDecode` içerik akışı: elle saklanan Deflate bloğu ve sıkıştırılmış zlib baytları.",
    "hex-string": "Onaltılık dizge `<4D657268616261>` → `Merhaba`.",
    "line-breaks": "Aşağı `Td`, `T*`, `'` işleci ve ayrı `BT` blokları ile alt alta satırlar `\\n` ile ayrılır.",
    "page-tree-order": "İç içe `/Pages` düğümü ve nesne numarasından farklı `/Kids` sırası: sayfa sırası ağaç "
                       "sırasıdır; `/Resources` üst düğümden devralınır.",
    "tj-kerning": "`TJ` dizisinde küçük aralık (`-20`) boşluk sayılmaz: `[(Mer) -20 (haba)]` → `Merhaba`.",
    "whitespace-verbatim": "Dizgedeki baş, son ve çift boşluklar aynen kalır.",
    "contents-array": "`/Contents` iki akışlık dizi: akışlar sırayla birleşir.",
    "courier-font": "Helvetica yerine Courier (Type1, WinAnsiEncoding).",
    "winansi-octal": "Sekizli kaçışlar WinAnsiEncoding ile: `\\347\\366\\374 \\307\\326\\334` → `çöü ÇÖÜ`.",
}
ORNEK_GECERLI = "ornek-merhaba"
ORNEK_GECERSIZ = "encrypted-empty-user-password"
OGRETI = ("Beceri metni kendisi çıkarmaz: pypdf 6.17.0'ın `extract_text()` çıktısını sayfa sayfa, hiç dokunmadan "
          "tabloya yazar. Kendi kuralları yalnız kapıdadır: kanonik Base64, `%PDF-` ile başlayan bayt dizisi, "
          "şifresiz ve en az bir sayfalı belge; pypdf'in her hatası girdiyi geçersiz kılar. Boşluk ve satır sonu "
          "kararları pypdf'indir; sürüm sabit olduğu için aynı girdi her yerde aynı tabloyu verir.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 34 (\"PDF metni çıkar\", pypdf 6.17.0, BSD-3-Clause; taslak paket adı "
    "pdf-metin-cikar). PDF biçimi ISO 32000-1:2008: §7.3.4 dizgeler (kaçışlar, onaltılık dizge), §7.4.4 "
    "FlateDecode, §7.5 dosya yapısı (başlık, xref, trailer), §7.6.3 standart güvenlik işleyicisi (algoritma 2–4, "
    "RC4), §7.7.3 sayfa ağacı ve devralınan öznitelikler, §9.4 metin nesneleri ve işleçleri (`Tf`, `Td`, `TL`, "
    "`T*`, `Tj`, `TJ`, `'`), Ek D WinAnsiEncoding. Çalışma zamanı: pypdf 6.17.0 (`PdfReader(strict=False)`, "
    "`is_encrypted`, `pages`, `PageObject.extract_text()`).\n\n"
    "Bağımsız kıyas: girdi PDF'leri test tanımında nesne nesne elle kurulur, xref ofsetleri yazılırken sayılır; "
    "beklenen metin içerik akışındaki dizgelerden elle yazılır (alt alta satırlar `\\n`, aynı satırdaki bitişik "
    "dizgeler boşluksuz). Test tasarımı sırasında karalamada pypdf 6.17.0 ile karşı sınama yapıldı; seçilen "
    "vektörlerin hepsinde elle beklenti ile uyuştu. Beklenen değerler pypdf çıktısından kopyalanmadı.")
KAPSANMAYAN = (
    "Kapsanmayan: pypdf'in boşluk ve satır sonu sezgileri basit durumların ötesinde (büyük `TJ` aralığı, aynı "
    "satırda yatay `Td` boşluğu, döndürülmüş metin, `Tm` ile serbest konumlar, `Tc`/`Tw` aralıkları, dizgede "
    "`\\n` kaçışı); bunların beklenen metni sözleşmeden elle türetilemez, yalnız pypdf'in kendi davranışıdır. "
    "Bozuk xref ya da yanlış `startxref` ile `strict=False` onarımı, gömülü ya da `ToUnicode` eşlemli yazı "
    "tipleri, görüntü sayfaları, metin çıkarma sırasında pypdf hatası ve 65.536 baytı aşan girdi "
    "(`INPUT_TOO_LARGE`, sarmalayıcının işi) vektörle sınanmadı. Bu yüzden doğruluk düzeyi `kismi`.")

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


# --- PDF yapısı (ISO 32000-1 §7.5) ---
BASLIK = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"


def _pdf(nesneler, ek_trailer=b"", baslik=BASLIK):
    """nesneler: {numara: gövde}. Her nesne `N 0 obj\\n` + gövde + `\\nendobj\\n`; xref ofsetleri yazılırken sayılır."""
    veri = baslik
    ofset = {}
    for no in sorted(nesneler):
        ofset[no] = len(veri)
        veri += f"{no} 0 obj\n".encode("ascii") + nesneler[no] + b"\nendobj\n"
    m = max(nesneler) + 1
    xref = len(veri)
    veri += f"xref\n0 {m}\n".encode("ascii") + b"0000000000 65535 f \n"
    for no in range(1, m):
        veri += f"{ofset[no]:010d} 00000 n \n".encode("ascii")
    veri += (f"trailer\n<< /Size {m} /Root 1 0 R".encode("ascii") + ek_trailer
             + f" >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    return veri


def _akis(icerik, ek=b""):
    return f"<< /Length {len(icerik)}".encode("ascii") + ek + b" >>\nstream\n" + icerik + b"\nendstream"


HELV = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
COUR = b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>"
KATALOG = b"<< /Type /Catalog /Pages 2 0 R >>"
SAYFA_KAYNAK = b" /Resources << /Font << /F1 3 0 R >> >>"


def _sayfa(ebeveyn, icerik_eki, kaynak=SAYFA_KAYNAK):
    return (f"<< /Type /Page /Parent {ebeveyn} 0 R /MediaBox [0 0 612 792]".encode("ascii") + kaynak + icerik_eki
            + b" >>")


def _belge(sayfalar, yazi=HELV, baslik=BASLIK, filtre=b""):
    """Düz sayfa ağacı: 1 katalog, 2 sayfalar, 3 yazı tipi, sonra her sayfa ve akışları.

    Sayfa öğesi: bayt (tek içerik akışı), None (`/Contents` yok) ya da bayt listesi (`/Contents` dizisi)."""
    n = {1: KATALOG, 3: yazi}
    kids = []
    sira = 4
    for s in sayfalar:
        p = sira
        sira += 1
        kids.append(p)
        if s is None:
            ek = b""
        elif isinstance(s, list):
            refs = []
            for parca in s:
                n[sira] = _akis(parca, filtre)
                refs.append(f"{sira} 0 R")
                sira += 1
            ek = f" /Contents [{' '.join(refs)}]".encode("ascii")
        else:
            n[sira] = _akis(s, filtre)
            ek = f" /Contents {sira} 0 R".encode("ascii")
            sira += 1
        n[p] = _sayfa(2, ek)
    n[2] = f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>".encode("ascii")
    return _pdf(n, baslik=baslik)


def _metin(dizge, x=72, y=720, boy=12):
    """Tek metin nesnesi: `BT /F1 boy Tf x y Td (dizge) Tj ET`; dizge PDF dizge sözdizimiyle (kaçışlar elle)."""
    return f"BT /F1 {boy} Tf {x} {y} Td (".encode("ascii") + dizge + b") Tj ET"


# --- Şifreleme (ISO 32000-1 §7.6.3, RC4 40 bit, R2) ---
DOLGU = bytes.fromhex("28BF4E5E4E758A4164004E56FFFA01082E2E00B6D0683E802F0CA9FE6453697A")


def _rc4(anahtar, veri):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + anahtar[i % len(anahtar)]) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    cikti = bytearray()
    for b in veri:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        cikti.append(b ^ s[(s[i] + s[j]) % 256])
    return bytes(cikti)


def _sifreli(kullanici, sahip, icerik):
    """Algoritma 3 (O), 2 (dosya anahtarı), 4 (U); içerik akışı nesne anahtarıyla RC4 (§7.6.2 algoritma 1)."""
    kimlik = bytes(range(16))
    izin = -44
    o = _rc4(hashlib.md5((sahip + DOLGU)[:32]).digest()[:5], (kullanici + DOLGU)[:32])
    anahtar = hashlib.md5((kullanici + DOLGU)[:32] + o + izin.to_bytes(4, "little", signed=True)
                          + kimlik).digest()[:5]
    u = _rc4(anahtar, DOLGU)
    nesne_anahtari = hashlib.md5(anahtar + (5).to_bytes(3, "little") + b"\0\0").digest()[:10]
    n = {1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
         4: _sayfa(2, b" /Contents 5 0 R"), 5: _akis(_rc4(nesne_anahtari, icerik)),
         6: (f"<< /Filter /Standard /V 1 /R 2 /O <{o.hex().upper()}> /U <{u.hex().upper()}> "
             f"/P {izin} >>").encode("ascii")}
    kid = kimlik.hex().upper()
    return _pdf(n, ek_trailer=f" /Encrypt 6 0 R /ID [<{kid}> <{kid}>]".encode("ascii"))


# --- Deflate (RFC 1950/1951) ---
def _saklanan(veri):
    """zlib başlığı 78 01, tek son saklanan blok (01, LEN, NLEN küçük endian), Adler-32 büyük endian."""
    return (b"\x78\x01\x01" + len(veri).to_bytes(2, "little") + (len(veri) ^ 0xFFFF).to_bytes(2, "little") + veri
            + zlib.adler32(veri).to_bytes(4, "big"))


ZLIB_ICERIK = b"BT /F1 12 Tf 72 720 Td (Satir bir) Tj 0 -14 Td (Satir bir) Tj 0 -14 Td (Satir bir) Tj ET"
ZLIB_BAYT = bytes.fromhex("78da730a51d07733543034520849533037022203859014058de0c492cc2285a4cc224d85902c0503055d"
                          "431312c45d4300dd91174e")
assert zlib.decompress(ZLIB_BAYT) == ZLIB_ICERIK  # sabit sıkıştırılmış baytlar; yalnız tutarlılık denetimi

# --- Girdi PDF'leri ---
P_MERHABA = _belge([_metin(b"Merhaba")])
P_UC_SAYFA = _belge([_metin(b"Birinci sayfa"), b"", _metin(b"Ucuncu sayfa")])
P_ON_IKI = _belge([_metin(f"Sayfa {i}".encode("ascii")) for i in range(1, 13)])


def _agac():
    """Kök 2: Kids [5 0 R 4 0 R], kaynak kökte; ara düğüm 5: Kids [7 0 R 6 0 R]. Belge sırası 7, 6, 4."""
    n = {1: KATALOG, 2: b"<< /Type /Pages /Kids [5 0 R 4 0 R] /Count 3" + SAYFA_KAYNAK + b" >>", 3: HELV,
         4: _sayfa(2, b" /Contents 8 0 R", b""), 5: b"<< /Type /Pages /Parent 2 0 R /Kids [7 0 R 6 0 R] /Count 2 >>",
         6: _sayfa(5, b" /Contents 9 0 R", b""), 7: _sayfa(5, b" /Contents 10 0 R", b""),
         8: _akis(_metin(b"Ucuncu")), 9: _akis(_metin(b"Ikinci")), 10: _akis(_metin(b"Birinci"))}
    return _pdf(n)


UZUN = b"abcdefghij " * 4411 + b"abc"
P_BUYUK = _belge([_metin(UZUN)])
assert len(UZUN) == 48524 and len(P_BUYUK) == 49137

BASARI = {
    "ornek-merhaba": ("typical", ["page-count", "single-page"], P_MERHABA, ["Merhaba"],
                      "Sözleşme örneği: tek sayfa, Helvetica WinAnsiEncoding, `BT /F1 12 Tf 72 720 Td (Merhaba) Tj "
                      "ET` → `Merhaba`."),
    "single-page-two-tj": ("typical", ["single-page"], _belge([b"BT /F1 12 Tf 72 720 Td (Mer) Tj (haba) Tj ET"]),
                           ["Merhaba"],
                           "Aynı satırda arka arkaya iki `Tj`: ikinci dizge birincinin bittiği yerden başlar, "
                           "arada boşluk yok → `Merhaba`."),
    "multi-page": ("typical", ["empty-page", "multi-page"], P_UC_SAYFA, ["Birinci sayfa", "", "Ucuncu sayfa"],
                   "Üç sayfa; ikincinin içerik akışı 0 bayt. Satırlar `1` `Birinci sayfa`, `2` boş, `3` `Ucuncu "
                   "sayfa`."),
    "page-count-12": ("boundary", ["multi-page", "page-count"], P_ON_IKI, [f"Sayfa {i}" for i in range(1, 13)],
                      "12 sayfa, i. sayfada `(Sayfa i)`; `page` `1`…`12` (10, 11, 12 sıfırsız)."),
    "pdf-header-1-7": ("boundary", ["pdf-header"], _belge([_metin(b"Surum 1.7")], baslik=b"%PDF-1.7\n"),
                       ["Surum 1.7"], "Başlık `%PDF-1.7\\n` (ikili açıklama satırı yok)."),
    "input-size-max": ("boundary", ["input-size", "single-page"], P_BUYUK, [UZUN.decode("ascii")],
                       "Tek `Tj`, metin `abcdefghij ` × 4411 + `abc` (48.524 karakter). PDF 49.137 bayt, Base64 "
                       "65.516 karakter, girdi JSON'u 65.533 bayt (≤ 65.536)."),
    "empty-page-variants": ("edge", ["empty-page"],
                            _belge([b"", b"BT ET", b"0 0 m 100 100 l S 10 10 50 50 re f", None]), ["", "", "", ""],
                            "Dört sayfa: 0 baytlık akış, `BT ET`, yalnız çizim (`m`, `l`, `S`, `re`, `f`), "
                            "`/Contents` yok → dördünde de boş metin."),
    "line-breaks-td": ("edge", ["line-breaks"],
                       _belge([b"BT /F1 12 Tf 72 720 Td (Satir bir) Tj 0 -14 Td (Satir iki) Tj ET"]),
                       ["Satir bir\nSatir iki"], "İkinci dizge `0 -14 Td` ile bir satır aşağıda → `\\n` ile ayrılır."),
    "line-breaks-tstar-quote": ("edge", ["line-breaks"],
                                _belge([b"BT /F1 12 Tf 14 TL 72 720 Td (Bir) Tj T* (Iki) Tj (Uc) ' ET"]),
                                ["Bir\nIki\nUc"],
                                "`14 TL` satır aralığı; `T*` ve `'` işleçleri birer satır aşağı iner."),
    "line-breaks-separate-bt": ("edge", ["line-breaks"],
                                _belge([_metin(b"Bir") + b"\n" + _metin(b"Iki", y=700) + b"\n"
                                        + _metin(b"Uc", y=680)]),
                                ["Bir\nIki\nUc"], "Üç ayrı `BT … ET`, y 720, 700, 680."),
    "escaped-parens": ("edge", ["escaped-parens"],
                       _belge([b"BT /F1 12 Tf 72 720 Td (a\\(b\\)c) Tj 0 -14 Td [(d\\(e) (\\)f)] TJ "
                               b"0 -14 Td (g(h)i) Tj 0 -14 Td (ters\\\\bolu) Tj ET"]),
                       ["a(b)c\nd(e)f\ng(h)i\nters\\bolu"],
                       "`(a\\(b\\)c)` → `a(b)c`; `TJ` dizisi `[(d\\(e) (\\)f)]` → `d(e)f`; kaçışsız dengeli "
                       "`(g(h)i)` → `g(h)i`; `(ters\\\\bolu)` → `ters\\bolu`; dört satır."),
    "flate-stored-block": ("edge", ["flate-stream"],
                           _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
                                 4: _sayfa(2, b" /Contents 5 0 R"),
                                 5: _akis(_saklanan(_metin(b"Sikistirilmis")), b" /Filter /FlateDecode")}),
                           ["Sikistirilmis"],
                           "İçerik akışı `/FlateDecode`: zlib başlığı `78 01`, tek saklanan Deflate bloğu, Adler-32."),
    "flate-zlib": ("edge", ["flate-stream", "line-breaks"],
                   _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [4 0 R] /Count 1 >>", 3: HELV,
                         4: _sayfa(2, b" /Contents 5 0 R"), 5: _akis(ZLIB_BAYT, b" /Filter /FlateDecode")}),
                   ["Satir bir\nSatir bir\nSatir bir"],
                   "Huffman kodlu zlib akışı (sabit onaltılık baytlar, `78 DA`); açılmış içerik üç kez `(Satir bir) "
                   "Tj`, aralarda `0 -14 Td`."),
    "contents-array": ("edge", ["contents-array", "line-breaks"],
                       _belge([[_metin(b"Bir"), _metin(b"Iki", y=700)]]), ["Bir\nIki"],
                       "`/Contents [5 0 R 6 0 R]`: iki akış sırayla, y 720 ve 700."),
    "page-tree-order": ("edge", ["multi-page", "page-tree-order"], _agac(), ["Birinci", "Ikinci", "Ucuncu"],
                        "Kök `/Kids [5 0 R 4 0 R]`, ara düğüm 5 `/Kids [7 0 R 6 0 R]`; belge sırası 7, 6, 4 → "
                        "`Birinci`, `Ikinci`, `Ucuncu`. Sayfalarda `/Resources` yok, kökten devralınır."),
    "hex-string": ("edge", ["hex-string"], _belge([b"BT /F1 12 Tf 72 720 Td <4D657268616261> Tj ET"]), ["Merhaba"],
                   "`4D 65 72 68 61 62 61` WinAnsi → `Merhaba`."),
    "winansi-octal": ("edge", ["winansi-octal"], _belge([_metin(b"\\347\\366\\374 \\307\\326\\334")]),
                      ["\u00e7\u00f6\u00fc \u00c7\u00d6\u00dc"],
                      "WinAnsiEncoding (Ek D): 347₈ = E7 ç, 366₈ = F6 ö, 374₈ = FC ü, 307₈ = C7 Ç, 326₈ = D6 Ö, "
                      "334₈ = DC Ü → `çöü ÇÖÜ`."),
    "courier-font": ("edge", ["courier-font"], _belge([_metin(b"Courier yazi", boy=10)], yazi=COUR),
                     ["Courier yazi"], "Yazı tipi `/BaseFont /Courier`, 10 punto."),
    "whitespace-verbatim": ("edge", ["whitespace-verbatim"], _belge([_metin(b"  iki  bosluk  ")]),
                            ["  iki  bosluk  "], "Baştaki iki, ortadaki çift ve sondaki iki boşluk aynen kalır."),
    "tj-kerning": ("edge", ["tj-kerning"], _belge([b"BT /F1 12 Tf 72 720 Td [(Mer) -20 (haba)] TJ ET"]),
                   ["Merhaba"], "`TJ` aralığı -20 (binde 20 em, 0,24 pt) sözcük boşluğu değil → `Merhaba`."),
}


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Girdi PDF'leri nesne nesne elle kuruldu: başlık `%PDF-1.4\\n%` E2 E3 CF D3 `\\n`, 1 katalog, 2 sayfalar, "
        "3 yazı tipi (Helvetica ya da Courier, Type1, WinAnsiEncoding), sonra sayfalar ve içerik akışları; xref "
        "ofsetleri yazılırken sayıldı, trailer `/Size`, `/Root 1 0 R`. Beklenen metin içerik akışındaki "
        "dizgelerden elle yazıldı: dizge kaçışları ISO 32000-1 §7.3.4.2, kodlar WinAnsiEncoding (Ek D); alt alta "
        "satırlar `\\n` ile ayrılır, aynı satırda bitişik dizgeler boşluksuz birleşir; sayfa sırası sayfa ağacı "
        "sırası; metni olmayan sayfada boş metin.", "",
        "Varsayımlar: satır sonu ve boşluk kararlarını sözleşme pypdf 6.17.0'a bırakır. Vektörler yalnız bu "
        "kararın elle tartışmasız olduğu durumlardan seçildi (bir satır aşağı inen metin, arasız bitişik dizge, "
        "çok küçük `TJ` aralığı). Test tasarımında pypdf 6.17.0 ile karşı sınamada hepsi elle beklentiyle "
        "uyuştu; değerler pypdf çıktısından kopyalanmadı.", "",
    ]
    for kimlik, (_c, _k, pdf, metinler, aciklama) in BASARI.items():
        satirlar += [f"## {kimlik}", "", aciklama, "",
                     f"Satırlar: {len(metinler)}. PDF {len(pdf)} bayt, SHA-256 "
                     f"`{hashlib.sha256(pdf).hexdigest()}`.", ""]
    satirlar += [
        "## Geçersizler", "",
        "0 sayfalı belge (`/Kids [] /Count 0`); RC4 40 bit `/Encrypt` (kullanıcı parolası boş: pypdf açabilse de "
        "`is_encrypted` doğru; ya da kullanıcı parolası `kullanici`); başta boşluk; küçük harf `%pdf-`; PDF "
        "olmayan metin; 0 bayt (`\"\"`); katalogdan sonra kesilmiş belge (sayfalar "
        "nesnesi yok); dolgusuz, satır sonlu, kanonik olmayan, URL alfabeli Base64; eksik, fazla ya da yanlış "
        "tipte alan → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _sonuc(metinler):
    return {"table": {"columns": ["page", "text"], "rows": [[str(i), m] for i, m in enumerate(metinler, 1)]}}


def _gec(kimlik, girdi, covers=None):
    girdi = girdi if isinstance(girdi, dict) else {"pdf_base64": _b64(girdi)}
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


def _kanonik_degil(metin):
    """Dolgudan önceki son karakterin kullanılmayan en düşük bitini 1 yapar: aynı baytlara çözülür, kanonik değil."""
    i = -3 if metin.endswith("==") else -2
    return metin[:i] + _ABC[_ABC.index(metin[i]) | 1] + metin[i + 1:]


# Base64 vektörleri için dolgulu (`=`) ve `+` içeren kodlama veren PDF: 2 artık bayt, son grup `go=`.
M_B64 = _b64(_belge([_metin(b"Base64")]))
assert M_B64.endswith("o=") and "+" in M_B64
SIFIR_SAYFA = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [] /Count 0 >>"})
GIZLI = _metin(b"Gizli")
KESIK = P_MERHABA[:P_MERHABA.index(b"2 0 obj")]

VEKTORLER = [
    {"id": k, "case": c, "covers": cov, "oracle": k, "input": {"pdf_base64": _b64(pdf)}, "expected": _sonuc(m)}
    for k, (c, cov, pdf, m, _a) in BASARI.items()
] + [
    _gec("zero-pages", SIFIR_SAYFA, ["page-count"]),
    _gec("encrypted-empty-user-password", _sifreli(b"", b"sahip", GIZLI), ["encrypted"]),
    _gec("encrypted-user-password", _sifreli(b"kullanici", b"sahip", GIZLI), ["encrypted"]),
    _gec("header-leading-space", b" " + P_MERHABA, ["pdf-header"]),
    _gec("header-lowercase", P_MERHABA.replace(b"%PDF-", b"%pdf-", 1), ["pdf-header"]),
    _gec("not-pdf", b"Merhaba\n", ["pdf-header"]),
    _gec("empty-bytes", b"", ["pdf-header"]),
    _gec("truncated-after-catalog", KESIK),
    _gec("base64-unpadded", {"pdf_base64": M_B64.rstrip("=")}),
    _gec("base64-newline", {"pdf_base64": M_B64[:76] + "\n" + M_B64[76:]}),
    _gec("base64-non-canonical", {"pdf_base64": _kanonik_degil(M_B64)}),
    _gec("base64-url-alphabet", {"pdf_base64": M_B64.replace("+", "-").replace("/", "_")}),
    _gec("missing-field", {}),
    _gec("extra-field", {"pdf_base64": M_B64, "layout": True}),
    _gec("field-not-string", {"pdf_base64": 5}),
]
