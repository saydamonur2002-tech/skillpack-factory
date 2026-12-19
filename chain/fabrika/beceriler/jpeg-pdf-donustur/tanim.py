"""KUDÜS: jpeg-pdf-donustur 0.1.0 test tanımı.

Girdi JPEG'leri Pillow olmadan, sözleşmedeki okuma kuralına uyan küçük bayt dizileri olarak elle kurulur (SOI,
uzunluklu segmentler, SOF, SOS, birkaç entropi baytı, EOI); beceri yalnız yapıyı okur. Beklenen PDF baytları bu
dosyadaki ayrı yazıcıyla (`_pdf`) sözleşmedeki satır satır tarife göre kurulur; ofsetler yazıcıda sayılır. Base64
ayrı küçük kodlayıcıyla (`_b64`). Beceri kodu ve PDF kütüphanesi kullanılmaz.
"""

AD = "jpeg-pdf-donustur"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Combine one or more baseline, extended or progressive JPEG images into a single PDF with one page per "
            "image, embedding each JPEG unchanged as a DCTDecode image at one point per pixel.")
GOVDE = (
    "Bir ya da daha çok JPEG görüntüsünü, her biri ayrı sayfada ve yeniden kodlanmadan (DCTDecode olarak gömülü) "
    "duran tek bir PDF belgesine çevirir.\n\n"
    "Girdi: `{\"images\": [Base64, ...]}`; 1–100 öğe, her öğe bir JPEG dosyasının Base64'ü; başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n"
    "- JPEG okuma: ilk iki bayt `FF D8` (SOI), son iki bayt `FF D9` (EOI) olmalıdır. Ofset 2'den başlayarak "
    "işaretçiler sırayla okunur: her işaretçi `FF` ve ardından `00` ya da `FF` olmayan bir bayttır. `01` ve "
    "`D0`–`D7` uzunluksuzdur; öteki her işaretçiden sonra 2 baytlık büyük endian uzunluk (≥ 2, kendisi dahil) "
    "gelir ve o kadar atlanır. İlk SOF işaretçisi `C0`, `C1` ya da `C2` olmalı ve SOS (`DA`) ile EOI'dan önce "
    "gelmelidir; başka SOF (`C3`, `C5`–`C7`, `C9`–`CB`, `CD`–`CF`) ya da SOF'tan önce SOS, EOI veya dosya sonu "
    "geçersizdir.\n"
    "- SOF'tan: hassasiyet (1 bayt) 8 olmalı; yükseklik (2 bayt) ve genişlik (2 bayt) 1–65535; bileşen sayısı 1 "
    "(DeviceGray) ya da 3 (DeviceRGB); başka değer geçersizdir.\n\n"
    "Çıktı: `{\"pdf_base64\": Base64}`. N görüntü için nesne sayısı M = 3 + 3N. PDF baytları tam olarak (`\\n` LF, "
    "sayılar ondalık, boşluklar tekil): `%PDF-1.4\\n%` + `E2 E3 CF D3` + `\\n`; `1 0 obj\\n<< /Type /Catalog /Pages "
    "2 0 R >>\\nendobj\\n`; `2 0 obj\\n<< /Type /Pages /Kids [K1 0 R K2 0 R ...] /Count N >>\\nendobj\\n` (Ki = 3 + "
    "3(i−1)); i. görüntü için k = 3 + 3(i−1): `k 0 obj\\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 W H] "
    "/Resources << /XObject << /Im0 k+1 0 R >> >> /Contents k+2 0 R >>\\nendobj\\n`, `k+1 0 obj\\n<< /Type /XObject "
    "/Subtype /Image /Width W /Height H /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length L "
    ">>\\nstream\\n` + JPEG baytları + `\\nendstream\\nendobj\\n` (tek bileşende `/DeviceGray`; L JPEG bayt sayısı), "
    "`k+2 0 obj\\n<< /Length C >>\\nstream\\n` + `q W 0 0 H 0 0 cm /Im0 Do Q` + `\\nendstream\\nendobj\\n`; "
    "`xref\\n0 M\\n0000000000 65535 f \\n` ve 1..M−1 nesneleri için 10 haneli ofset + ` 00000 n \\n`; "
    "`trailer\\n<< /Size M /Root 1 0 R >>\\nstartxref\\nX\\n%%EOF\\n` (X `xref` ofseti). 1 piksel = 1 pt.\n\n"
    "Kurala uymayan tek bir alan ya da görüntü bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her "
    "işletim sisteminde bayt bayt aynı PDF'i verir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["images"],
    "description": "PDF sayfalarına sırayla yerleşecek 1–100 JPEG dosyasının Base64 metinleri.",
    "properties": {"images": {"type": "array", "minItems": 1, "maxItems": 100,
                              "items": {"type": "string", "pattern": B64_DESEN}}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["pdf_base64"],
                "properties": {"pdf_base64": {"type": "string", "minLength": 1, "pattern": B64_DESEN}}}
BOLUMLER = ["multi-image", "single-image"]
SINIRLAR = ["dimension-range", "image-count", "segment-length-min"]
UCLAR = ["app-and-comment-segments", "bytes-verbatim", "dht-not-sof", "grayscale", "sof1-extended",
         "sof2-progressive", "standalone-markers"]
KAPSAM = {
    "single-image": "Tek RGB görüntü (sözleşme örneği 2×1): M = 6, Kids `[3 0 R]`, içerik akışı 26 bayt.",
    "multi-image": "Üç görüntü (RGB, gri, progressive) üç sayfa: Kids `[3 0 R 6 0 R 9 0 R]`, M = 12.",
    "image-count": "1 ve 100 görüntü geçerli; 0 ve 101 görüntü INVALID_INPUT.",
    "dimension-range": "1×1 ve 65535×65535 geçerli; yükseklik 0 ya da genişlik 0 INVALID_INPUT.",
    "segment-length-min": "Uzunluğu tam 2 olan (yüksüz) segment geçerli; uzunluk 1 ve 0 INVALID_INPUT.",
    "grayscale": "Tek bileşen `/DeviceGray` yazılır.",
    "sof1-extended": "SOF1 (`C1`) geçerli SOF'tur.",
    "sof2-progressive": "SOF2 (`C2`) geçerli SOF'tur.",
    "dht-not-sof": "SOF'tan önceki DHT (`C4`), DAC (`CC`) ve JPG (`C8`) uzunluklu segment olarak atlanır, SOF "
                   "sayılmaz.",
    "standalone-markers": "SOF'tan önceki `FF 01` ve `FF D0`–`FF D7` uzunluksuz atlanır.",
    "app-and-comment-segments": "APP0, APP1, APP15 ve COM (`FE`) segmentleri atlanır.",
    "bytes-verbatim": "JPEG baytları (SOF sonrası `FF 00`, RST işaretçileri, 2000 baytlık entropi verisi) akışa "
                      "aynen girer; /Length JPEG bayt sayısıdır.",
}
ORNEK_GECERLI = "ornek-2x1-rgb"
ORNEK_GECERSIZ = "sof3-lossless"
OGRETI = ("JPEG yeniden kodlanmaz: dosya baytları olduğu gibi DCTDecode akışına konur. Beceri JPEG'den yalnız SOF "
          "segmentini okur (hassasiyet, boyut, bileşen sayısı); her görüntü kendi boyutunda, 1 piksel = 1 pt bir "
          "sayfa olur. PDF metni sabit tarifle yazıldığı için aynı görüntüler her zaman aynı baytları verir.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 10 (iLovePDF \"JPG to PDF\"; özgün kod, img2pdf LGPL olduğu için kullanılmaz). PDF "
    "biçimi ISO 32000-1:2008 (nesne, akış, çapraz başvuru tablosu, DCTDecode süzgeci); JPEG işaretçileri ITU-T "
    "T.81 Ek B.\n\n"
    "Bağımsız kıyas: girdi JPEG'leri test tanımında işaretçi işaretçi elle kurulur; beklenen PDF baytları ayrı "
    "yazıcıyla sözleşmedeki satır tarifine göre birleştirilir, xref ofsetleri yazılırken sayılır.")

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


# --- JPEG parçaları (ITU-T T.81 Ek B işaretçileri) ---
SOI, EOI = b"\xff\xd8", b"\xff\xd9"


def _seg(isaretci, yuk, uzunluk=None):
    """Uzunluklu segment: FF, işaretçi, 2 bayt büyük endian uzunluk (yük + 2), yük."""
    uz = len(yuk) + 2 if uzunluk is None else uzunluk
    return bytes([0xFF, isaretci]) + uz.to_bytes(2, "big") + yuk


APP0 = _seg(0xE0, b"JFIF\0\x01\x01\x00\x00\x01\x00\x01\x00\x00")
DQT = _seg(0xDB, b"\x00" + bytes(range(1, 65)))
DHT = _seg(0xC4, b"\x00" + bytes([0, 1] + [0] * 14) + b"\x00")


def _sof(yukseklik, genislik, bilesen, isaretci=0xC0, hassasiyet=8):
    yuk = bytes([hassasiyet]) + yukseklik.to_bytes(2, "big") + genislik.to_bytes(2, "big") + bytes([bilesen])
    yuk += b"".join(bytes([i + 1, 0x11, 0x00]) for i in range(bilesen))
    return _seg(isaretci, yuk)


def _sos(bilesen):
    return _seg(0xDA, bytes([bilesen]) + b"".join(bytes([i + 1, 0x00]) for i in range(bilesen)) + b"\x00\x3f\x00")


VERI = b"\x12\x34\xff\x00\x56"


def _jpeg(yukseklik, genislik, bilesen=3, isaretci=0xC0, on=(APP0, DQT), hassasiyet=8, veri=VERI, sof=None,
          bilesen_sos=None):
    """SOI + on segmentler + SOF + DHT + SOS + entropi baytları + EOI."""
    sof = sof if sof is not None else _sof(yukseklik, genislik, bilesen, isaretci, hassasiyet)
    return SOI + b"".join(on) + sof + DHT + _sos(bilesen_sos or bilesen) + veri + EOI


# --- Beklenen PDF: sözleşmedeki tarif ---
def _pdf(goruntuler):
    """goruntuler: (jpeg baytları, genişlik, yükseklik, bileşen sayısı)."""
    n = len(goruntuler)
    m = 3 + 3 * n
    veri = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
    ofset = {}

    def nesne(no, govde):
        nonlocal veri
        ofset[no] = len(veri)
        veri += f"{no} 0 obj\n".encode("ascii") + govde + b"\nendobj\n"

    nesne(1, b"<< /Type /Catalog /Pages 2 0 R >>")
    kids = " ".join(f"{3 + 3 * i} 0 R" for i in range(n))
    nesne(2, f"<< /Type /Pages /Kids [{kids}] /Count {n} >>".encode("ascii"))
    for i, (jpeg, w, h, bilesen) in enumerate(goruntuler):
        k = 3 + 3 * i
        nesne(k, (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w} {h}] /Resources << /XObject << /Im0 {k + 1} "
                  f"0 R >> >> /Contents {k + 2} 0 R >>").encode("ascii"))
        renk = "/DeviceGray" if bilesen == 1 else "/DeviceRGB"
        nesne(k + 1, (f"<< /Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace {renk} "
                      f"/BitsPerComponent 8 /Filter /DCTDecode /Length {len(jpeg)} >>\nstream\n").encode("ascii")
              + jpeg + b"\nendstream")
        akis = f"q {w} 0 0 {h} 0 0 cm /Im0 Do Q".encode("ascii")
        nesne(k + 2, f"<< /Length {len(akis)} >>\nstream\n".encode("ascii") + akis + b"\nendstream")
    xref = len(veri)
    veri += f"xref\n0 {m}\n".encode("ascii") + b"0000000000 65535 f \n"
    for no in range(1, m):
        veri += f"{ofset[no]:010d} 00000 n \n".encode("ascii")
    veri += f"trailer\n<< /Size {m} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii")
    return veri


def _girdi(*jpegler):
    return {"images": [_b64(j) for j in jpegler]}


def _sonuc(*goruntuler):
    return {"pdf_base64": _b64(_pdf(goruntuler))}


# Başarı görüntüleri (jpeg, W, H, bileşen) — W ve H SOF'a elle yazılan değerlerdir.
J2X1 = _jpeg(1, 2, 3)
J4X3 = _jpeg(3, 4, 3)
JGRI1 = _jpeg(1, 1, 1, on=(DQT,))
JPROG = _jpeg(480, 640, 3, isaretci=0xC2)
JMAX = _jpeg(65535, 65535, 3)
JGRI = _jpeg(5, 7, 1)
JSOF1 = _jpeg(16, 16, 3, isaretci=0xC1)
JSOF2 = _jpeg(9, 11, 1, isaretci=0xC2)
JSEG2 = SOI + _seg(0xE1, b"") + _sof(2, 2, 3) + _sos(3) + VERI + EOI
JDHT = SOI + DHT + _seg(0xCC, b"\x00\x10") + _seg(0xC8, b"\x01") + _sof(3, 5, 3) + DHT + _sos(3) + VERI + EOI
JTEK = SOI + b"\xff\x01" + b"\xff\xd0" + APP0 + b"\xff\xd7" + _sof(4, 6, 3) + _sos(3) + VERI + EOI
JAPP = (SOI + APP0 + _seg(0xE1, b"Exif\0\0" + bytes(10)) + _seg(0xFE, b"yorum: SOF yok \xff\xc0 metin")
        + _seg(0xEF, b"Adobe") + _sof(8, 12, 3) + _sos(3) + VERI + EOI)
ENTROPI = bytes((i * 37 + 11) % 256 for i in range(2000)).replace(b"\xff", b"\xff\x00")
JHAM = (SOI + APP0 + DQT + _sof(20, 30, 3) + DHT + _sos(3) + ENTROPI + b"\xff\xd0" + b"\x01\x02" + b"\xff\xd1"
        + b"\xff\x00\x03" + EOI)
YUZ = [_jpeg(1 + i % 7, 1 + i, 1 if i % 2 else 3, on=()) for i in range(100)]
YUZ_GORUNTU = [(j, 1 + i, 1 + i % 7, 1 if i % 2 else 3) for i, j in enumerate(YUZ)]

BASARI = {
    "ornek-2x1-rgb": ("typical", ["image-count", "single-image"], [(J2X1, 2, 1, 3)],
                      "Sözleşme örneği: 2×1, 3 bileşen. Kids `[3 0 R]`, Count 1, MediaBox `[0 0 2 1]`, içerik akışı "
                      "`q 2 0 0 1 0 0 cm /Im0 Do Q` (C = 26), M = 6, `/DeviceRGB`."),
    "multi-image": ("typical", ["multi-image", "sof2-progressive"],
                    [(J4X3, 4, 3, 3), (JGRI1, 1, 1, 1), (JPROG, 640, 480, 3)],
                    "Üç görüntü: 4×3 RGB (nesneler 3–5), 1×1 gri (6–8, `/DeviceGray`), 640×480 SOF2 (9–11). Kids "
                    "`[3 0 R 6 0 R 9 0 R]`, Count 3, M = 12; xref 12 satır."),
    "image-count-100": ("boundary", ["image-count", "multi-image"], YUZ_GORUNTU,
                        "100 görüntü: i = 0…99 için genişlik i + 1, yükseklik 1 + (i mod 7), tek i gri, çift i RGB. "
                        "Kids 3, 6, …, 300; Count 100; M = 303."),
    "dimension-min": ("boundary", ["dimension-range"], [(JGRI1, 1, 1, 1)],
                      "1×1 gri: MediaBox `[0 0 1 1]`, akış `q 1 0 0 1 0 0 cm /Im0 Do Q` (C = 26)."),
    "dimension-max": ("boundary", ["dimension-range"], [(JMAX, 65535, 65535, 3)],
                      "65535×65535 (SOF'ta FF FF, FF FF): MediaBox `[0 0 65535 65535]`, akış `q 65535 0 0 65535 0 0 "
                      "cm /Im0 Do Q` (C = 34)."),
    "segment-length-2": ("boundary", ["segment-length-min"], [(JSEG2, 2, 2, 3)],
                         "SOI'dan sonra `FF E1 00 02` (yüksüz APP1, uzunluk 2) atlanır; SOF0 2×2."),
    "grayscale": ("edge", ["grayscale"], [(JGRI, 7, 5, 1)], "7×5, tek bileşen → `/ColorSpace /DeviceGray`."),
    "sof1-extended": ("edge", ["sof1-extended"], [(JSOF1, 16, 16, 3)], "SOF1 (`FF C1`) 16×16 RGB."),
    "sof2-progressive": ("edge", ["grayscale", "sof2-progressive"], [(JSOF2, 11, 9, 1)],
                         "SOF2 (`FF C2`) 11×9 gri."),
    "dht-not-sof": ("edge", ["dht-not-sof"], [(JDHT, 5, 3, 3)],
                    "SOF'tan önce DHT (`C4`), DAC (`CC`), JPG (`C8`) uzunluklu atlanır; ilk SOF `C0` 5×3."),
    "standalone-markers": ("edge", ["standalone-markers"], [(JTEK, 6, 4, 3)],
                           "SOI, `FF 01`, `FF D0`, APP0, `FF D7`, SOF0 6×4: uzunluksuz işaretçiler atlanır."),
    "app-and-comment-segments": ("edge", ["app-and-comment-segments"], [(JAPP, 12, 8, 3)],
                                 "APP0, APP1 (Exif), COM (içinde `FF C0` baytları — segment içi, atlanır), APP15, "
                                 "sonra SOF0 12×8."),
    "bytes-verbatim": ("edge", ["bytes-verbatim"], [(JHAM, 30, 20, 3)],
                       "30×20; SOS'tan sonra 0xFF'leri `FF 00` ile doldurulmuş 2000 baytlık dizi, `FF D0`, `FF D1`, "
                       "`FF 00`; JPEG baytları akışa aynen, /Length JPEG uzunluğu."),
}


def _md():
    import hashlib
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Beklenen PDF = sözleşmedeki satır tarifi: başlık `%PDF-1.4\\n%` E2 E3 CF D3 `\\n`, katalog (1), sayfalar "
        "(2), her görüntü için sayfa (k), görüntü akışı (k+1, JPEG baytları aynen), içerik akışı (k+2); xref "
        "(her satır 20 bayt, ofset nesnenin `k 0 obj` başlangıcı), trailer, startxref = `xref` ofseti, `%%EOF\\n`. "
        "W ve H SOF'a elle yazılan genişlik ve yükseklik; renk uzayı bileşen sayısından.", "",
        "Varsayımlar: yok. Girdi JPEG'leri yalnız yapı kurallarını taşır (görüntü verisi çözülmez).", "",
    ]
    for kimlik, (_c, _k, goruntuler, aciklama) in BASARI.items():
        veri = _pdf(goruntuler)
        satirlar += [f"## {kimlik}", "", aciklama, "",
                     f"JPEG uzunlukları: {', '.join(str(len(g[0])) for g in goruntuler[:5])}"
                     + (" …" if len(goruntuler) > 5 else "") + f". PDF {len(veri)} bayt, SHA-256 "
                     f"`{hashlib.sha256(veri).hexdigest()}`.", ""]
    satirlar += ["## Geçersizler", "",
                 "`images` boş ya da 101 öğe; boş görüntü; SOI yok; EOI yok; SOF3, SOF5, SOF9, SOF13 (`CD`); "
                 "hassasiyet 12; 4 ve 2 bileşen; yükseklik 0; genişlik 0; SOF'tan önce SOS; SOF'tan önce EOI "
                 "(`FF D8 FF D9`); segment uzunluğu 1 ve 0; dosya sonunu aşan segment; işaretçi yerinde `FF` "
                 "olmayan bayt; `FF 00` işaretçisi; kanonik olmayan Base64; eksik, fazla ya da yanlış tipte alan → "
                 "INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    girdi = girdi if isinstance(girdi, dict) else _girdi(girdi)
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


J_B64 = _b64(J2X1)


def _kanonik_degil(metin):
    """Dolgudan önceki son karakterin kullanılmayan en düşük bitini 1 yapar: aynı baytlara çözülür, kanonik değil."""
    i = -3 if metin.endswith("==") else -2
    return metin[:i] + _ABC[_ABC.index(metin[i]) | 1] + metin[i + 1:]


VEKTORLER = [
    {"id": k, "case": c, "covers": cov, "oracle": k, "input": _girdi(*[g[0] for g in gor]),
     "expected": _sonuc(*gor)} for k, (c, cov, gor, _a) in BASARI.items()
] + [
    _gec("images-empty", {"images": []}, ["image-count"]),
    _gec("images-101", _girdi(*(YUZ + [J2X1])), ["image-count"]),
    _gec("height-zero", _jpeg(0, 2, 3), ["dimension-range"]),
    _gec("width-zero", _jpeg(1, 0, 3), ["dimension-range"]),
    _gec("segment-length-1", SOI + b"\xff\xe1\x00\x01" + _sof(2, 2, 3) + _sos(3) + VERI + EOI, ["segment-length-min"]),
    _gec("segment-length-0", SOI + b"\xff\xe1\x00\x00" + _sof(2, 2, 3) + _sos(3) + VERI + EOI, ["segment-length-min"]),
    _gec("sof3-lossless", _jpeg(1, 2, 3, isaretci=0xC3)),
    _gec("sof5-differential", _jpeg(1, 2, 3, isaretci=0xC5)),
    _gec("sof9-arithmetic", _jpeg(1, 2, 3, isaretci=0xC9)),
    _gec("sof13-arithmetic", _jpeg(1, 2, 3, isaretci=0xCD)),
    _gec("precision-12", _jpeg(1, 2, 3, hassasiyet=12)),
    _gec("components-4", _jpeg(1, 2, 4)),
    _gec("components-2", _jpeg(1, 2, 2)),
    _gec("no-soi", J2X1[2:]),
    _gec("no-eoi", J2X1[:-2]),
    _gec("empty-image", {"images": [J_B64, ""]}),
    _gec("sos-before-sof", SOI + APP0 + _sos(3) + _sof(1, 2, 3) + VERI + EOI),
    _gec("eoi-before-sof", SOI + EOI),
    _gec("segment-past-end", SOI + _seg(0xE0, b"JFIF\0", uzunluk=0x0400) + b"\x00" * 20 + EOI),
    _gec("marker-not-ff", SOI + APP0 + b"\x00" + _sof(1, 2, 3) + _sos(3) + VERI + EOI),
    _gec("marker-ff00", SOI + b"\xff\x00" + _sof(1, 2, 3) + _sos(3) + VERI + EOI),
    _gec("base64-non-canonical", {"images": [_kanonik_degil(J_B64)]}),
    _gec("missing-images", {}),
    _gec("extra-field", {"images": [J_B64], "page_size": "A4"}),
    _gec("images-not-array", {"images": J_B64}),
    _gec("image-not-string", {"images": [5]}),
]
