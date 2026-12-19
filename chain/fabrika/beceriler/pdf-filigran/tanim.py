"""KUDÜS: pdf-filigran 0.1.0 test tanımı.

Doğrulama yöntemi kaynak kıyasıdır (usta kararı, 2026-12-19). Girdi PDF'leri (belgeler ve damgalar) PDF kütüphanesi
kullanılmadan, ISO 32000-1'deki yapıya göre bayt bayt elle kurulur (`_pdf`, `_belge`, `_damga`; şifreli girdi RC4
40 bit R2, `_sifreli`). Başarı vektörlerinin beklenen PDF'i, sözleşmedeki pypdf 6.17.0 çağrı tarifini doğrudan
uygulayan ayrı oracle betiğinin (`ORACLE_BETIK`, pakette references/upstream-oracle.py) ayrı süreçte (`python -I`)
çalıştırılmasıyla alındı ve aşağıya sabit olarak yazıldı. Bu dosya içe aktarılırken pypdf çağrılmaz; beceri kodu
kullanılmadı. Geçersiz vektörler sözleşmenin yazılı kurallarına dayanır.
"""

import hashlib
import json

AD = "pdf-filigran"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
EK_BAGIMLILIK = [{"ad": "pypdf", "surum": "6.17.0", "dagitim": "pypdf-6.17.0-py3-none-any.whl",
                  "sha256": "5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5",
                  "spdx": "BSD-3-Clause", "hak_sahibi": "Mathieu Fenniak ve katkıcılar",
                  "lisans_dosyasi": "pypdf-6.17.0-LICENSE"}]
UPSTREAM = {
    "repository": "https://github.com/py-pdf/pypdf", "commit": "c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598",
    "entry_path": "pypdf/_writer.py", "symbol": "PdfWriter",
    "yerel_kok": "kaynaklar/pypdf-c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598",
    "esleme": ("perform girdiyi doğrular (iki PDF için kanonik Base64, `%PDF-` başlığı, şifresiz ve en az bir "
               "sayfalı belge; damga tam 1 sayfa; `layer` `over` ya da `under`; `pages` null ya da 1–1000 öğeli, "
               "birbirinden farklı, aralıkta tam sayılar), iki belgeyi `PdfReader(akış, strict=False)` ile okur, "
               "bütün sayfaları kendi sırasıyla yeni bir `PdfWriter()` üzerine `add_page` ile ekler, seçilen her "
               "sayfada eklemeden önce `merge_page(damga.pages[0], expand=False, over=(layer == \"over\"))` çağırır "
               "ve `write` baytlarını Base64 olarak döndürür; pypdf değiştirilmedi."),
    "files": [{"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/pypdf-6.17.0-LICENSE"},
              {"upstream_path": "pypdf/_writer.py", "role": "code"},
              {"upstream_path": "pypdf/_page.py", "role": "code"},
              {"upstream_path": "pypdf/_reader.py", "role": "code"}],
}
ACIKLAMA = ("Stamp a one-page PDF over or under the selected pages, or all pages, of a Base64-encoded PDF with "
            "pypdf 6.17.0 PageObject.merge_page, without scaling or moving the stamp, and return the rewritten PDF.")
GOVDE = (
    "Tek sayfalık bir damga PDF'ini bir PDF belgesinin seçilen sayfalarının (ya da bütün sayfalarının) üstüne ya da "
    "altına basar (iLovePDF \"Add watermark\"). Çalışma zamanı bağımlılığı pypdf 6.17.0 "
    "(`pypdf-6.17.0-py3-none-any.whl`, SHA-256 `5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5`, "
    "BSD-3-Clause); sarmalama kodu özgündür.\n\n"
    "Girdi: `{\"pdf_base64\": Base64, \"stamp_pdf_base64\": Base64, \"layer\": \"over\"|\"under\", \"pages\": "
    "[n, ...] | null}`; dört alan zorunlu; başka alan yok. `pages` null ise bütün sayfalara basılır.\n\n"
    "- Damga belgesi belgeyle aynı kurallarla okunur ve tam 1 sayfa taşımalıdır.\n"
    "- `pages`: 1'den başlayan sayfa numaraları dizisi, 1–1000 öğe, her biri JSON tam sayısı ve 1 ≤ n ≤ sayfa "
    "sayısı (`true`, `\"1\"` geçersiz). Sayfa numaraları birbirinden farklı olmalıdır.\n"
    "- Belgenin bütün sayfaları kendi sırasıyla eklenir; seçilen her sayfada eklemeden önce "
    "`sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=(layer == \"over\"))` çağrılır. Damga "
    "ölçeklenmez ve kaydırılmaz: iki sayfanın sol alt köşesi çakışır; damga içeriği pypdf'in kuralıyla damganın "
    "CropBox'ına kırpılır ve aynı adlı kaynaklar yeniden adlandırılır.\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.\n"
    "- Bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, "
    "şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf'in "
    "fırlattığı her hata girdiyi geçersiz yapar.\n"
    "- Yeni bir `pypdf.PdfWriter()` kurulur, sayfalar `writer.add_page(sayfa)` ile eklenir; başka hiçbir şey "
    "eklenmez; çıktı `writer.write(akış)` baytlarıdır.\n\n"
    "Çıktı: `{\"pdf_base64\": Base64}`.\n\n"
    "Kurala uymayan girdi bütünüyle INVALID_INPUT olur; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde bayt "
    "bayt aynı çıktıyı verir; pypdf sürümü (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. "
    "Girdi sınırı 65.536 bayttır; iki PDF birlikte en çok yaklaşık 48 KB olabilir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["pdf_base64", "stamp_pdf_base64", "layer", "pages"],
    "description": "PDF belgesinin ve tek sayfalık damga PDF'inin Base64 metni, katman (üst ya da alt) ve damga "
                   "basılacak sayfalar (null: bütün sayfalar).",
    "properties": {
        "pdf_base64": {"type": "string", "pattern": B64_DESEN},
        "stamp_pdf_base64": {"type": "string", "pattern": B64_DESEN},
        "layer": {"type": "string", "enum": ["over", "under"]},
        "pages": {"type": ["array", "null"], "minItems": 1, "maxItems": 1000, "uniqueItems": True,
                  "items": {"type": "integer", "minimum": 1}},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pdf_base64"],
    "properties": {"pdf_base64": {"type": "string", "pattern": B64_DESEN,
                                  "description": "pypdf PdfWriter.write baytlarının Base64 metni."}},
}
BOLUMLER = ["all-pages", "layer-over", "layer-under", "selected-pages"]
SINIRLAR = ["input-size", "page-number", "pages-length", "pdf-header", "stamp-page-count"]
UCLAR = ["empty-page", "encrypted", "page-order-ignored", "resource-name-conflict", "rotated-page",
         "stamp-not-scaled", "stamp-without-contents"]
KAPSAM = {
    "all-pages": "`pages` null: damga bütün sayfalara basılır.",
    "selected-pages": "Damga yalnız seçilen sayfalara basılır; diğerleri dokunulmadan eklenir.",
    "layer-over": "`layer` `over`: damga içeriği sayfa içeriğinden sonra (üstte) çizilir.",
    "layer-under": "`layer` `under`: damga içeriği sayfa içeriğinden önce (altta) çizilir; `middle` INVALID_INPUT.",
    "page-number": "Sayfa numarası 1 ve N (son sayfa) geçerli; 0 ve N+1 INVALID_INPUT.",
    "pages-length": "`pages` tek öğe geçerli; boş dizi INVALID_INPUT.",
    "pdf-header": "İkili açıklama satırı olmayan `%PDF-1.7` başlıklı belge ve damga geçerli; PDF olmayan bayt dizisi "
                  "(belge ya da damga) INVALID_INPUT.",
    "stamp-page-count": "Damga tam 1 sayfa: 1 sayfa geçerli; 2 sayfalı ve 0 sayfalı damga INVALID_INPUT.",
    "input-size": "Girdi sınırına sığan büyük girdi: tek sayfalık büyük belge ve damga, girdi JSON'u 65.531 bayt "
                  "(≤ 65.536).",
    "stamp-not-scaled": "300×300 damga Letter, 300×300, `[-100 -50 500 700]` ve 595.5×842 sayfalara ölçeklenmeden, "
                        "sol alt köşesi sayfanın koordinat başlangıcına (0, 0) çakışarak basılır.",
    "resource-name-conflict": "Damga yazı tipi kaynağını belgedekiyle aynı adla (`/F1`, başka yazı tipi) taşır; "
                              "pypdf damganın adını yeniden adlandırır.",
    "stamp-without-contents": "`/Contents` anahtarı olmayan tek sayfalık damga: içerik eklenmez, kaynaklar "
                              "birleştirilir.",
    "empty-page": "`/Contents` anahtarı olmayan belge sayfasına damga basılır.",
    "rotated-page": "`/Rotate 90` ve `/Rotate 270` olan sayfalara damga döndürülmeden basılır.",
    "page-order-ignored": "`pages` `[3, 1]` ve `[1, 3]` aynı çıktıyı verir.",
    "encrypted": "RC4 40 bit (R2) `/Encrypt` sözlüklü belge ya da damga, kullanıcı parolası boş olsa da "
                 "INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-over-all"
ORNEK_GECERSIZ = "two-page-stamp"
OGRETI = ("Beceri damgalamayı kendisi yapmaz: belgeyi ve damgayı pypdf 6.17.0 `PdfReader(strict=False)` ile okur, "
          "belgenin bütün sayfalarını kendi sırasıyla yeni bir `PdfWriter`'a `add_page` ile ekler ve seçilen "
          "sayfalarda eklemeden önce `PageObject.merge_page(damga, expand=False, over=...)` çağırır; kaynak "
          "birleştirme, yeniden adlandırma ve kırpma pypdf'in kuralıdır. Kendi kuralları kapıdadır: iki kanonik "
          "Base64, `%PDF-`, şifresiz, en az bir sayfa, damga tam 1 sayfa, `layer` `over`/`under`, `pages` null ya da "
          "farklı ve aralıkta tam sayılar; pypdf'in her hatası bütün girdiyi geçersiz kılar.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 22 (iLovePDF \"Add watermark\", pypdf `merge_page` + özgün katman; taslak paket adı "
    "pdf-filigran). PDF biçimi ISO 32000-1:2008: §7.5 dosya yapısı, §7.6.3 standart güvenlik işleyicisi (RC4), "
    "§7.7.3.3 sayfa nesneleri (`/Contents` isteğe bağlı, `/Resources`), §7.8 içerik akışları ve kaynaklar.\n\n"
    "Kaynak kıyası: girdi PDF'leri test tanımında nesne nesne elle kuruldu; başarı vektörlerinin beklenenleri "
    "references/upstream-oracle.py ile (sözleşmedeki `PdfReader(strict=False)`, `is_encrypted`, `pages`, "
    "`merge_page`, `PdfWriter()`, `add_page`, `write` adımları) pypdf 6.17.0 ile ayrı süreçte alındı; üç koşuda "
    "(biri `PYTHONHASHSEED=1`, `TZ=Asia/Tokyo`) bayt bayt aynı. Doğruluk düzeyi `sozlesme`: bağımsız kıyas yok.")
KAPSANMAYAN = (
    "Kapsanmayan: 1000 öğeli `pages` (1000 sayfalık belge), damganın CropBox'ı MediaBox'ından küçük olan damga, "
    "damga kaynağının dolaylı olmayan (doğrudan) sözlük olarak verilmesi, bozuk xref ile `strict=False` onarımı, "
    "65.536 baytı aşan girdi (`INPUT_TOO_LARGE`, sarmalayıcının işi) vektörle sınanmadı.")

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


def _kanonik_degil(metin):
    """Dolgudan önceki son karakterin kullanılmayan en düşük bitini 1 yapar: aynı baytlara çözülür, kanonik değil."""
    i = -3 if metin.endswith("==") else -2
    return metin[:i] + _ABC[_ABC.index(metin[i]) | 1] + metin[i + 1:]


# --- PDF yapısı (ISO 32000-1 §7.5), elle ---
BASLIK = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
KATALOG = b"<< /Type /Catalog /Pages 2 0 R >>"
HELV = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"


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


def _metin(dizge, x=72, y=720, boy=12):
    return f"BT /F1 {boy} Tf {x} {y} Td (".encode("ascii") + dizge + b") Tj ET"


def _belge(sayfalar, baslik=BASLIK, kok_ek=b""):
    """Düz sayfa ağacı: 1 katalog, 2 sayfalar, 3 yazı tipi, sonra her sayfa ve içerik akışı.

    Sayfa öğesi: (MediaBox metni, ek sözlük baytları, içerik baytları ya da None)."""
    n = {1: KATALOG, 3: HELV}
    kids = []
    sira = 4
    for kutu, ek, icerik in sayfalar:
        p = sira
        kids.append(p)
        sira += 1
        govde = f"<< /Type /Page /Parent 2 0 R /MediaBox [{kutu}]".encode("ascii") + ek
        govde += b" /Resources << /Font << /F1 3 0 R >> >>"
        if icerik is not None:
            n[sira] = _akis(icerik)
            govde += f" /Contents {sira} 0 R".encode("ascii")
            sira += 1
        n[p] = govde + b" >>"
    n[2] = (f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)}".encode("ascii")
            + kok_ek + b" >>")
    return _pdf(n, baslik=baslik)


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
         4: b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
            b"/Contents 5 0 R >>",
         5: _akis(_rc4(nesne_anahtari, icerik)),
         6: (f"<< /Filter /Standard /V 1 /R 2 /O <{o.hex().upper()}> /U <{u.hex().upper()}> "
             f"/P {izin} >>").encode("ascii")}
    kid = kimlik.hex().upper()
    return _pdf(n, ek_trailer=f" /Encrypt 6 0 R /ID [<{kid}> <{kid}>]".encode("ascii"))


def _b64_coz(metin):
    """_b64'ün tersi (yalnız sabit fikstür için)."""
    bitler = 0
    sayi = 0
    cikti = bytearray()
    for h in metin.rstrip("="):
        sayi = (sayi << 6) | _ABC.index(h)
        bitler += 6
        if bitler >= 8:
            bitler -= 8
            cikti.append((sayi >> bitler) & 0xFF)
    return bytes(cikti)


# --- Ortak girdi PDF'leri (elle) ---
L = "0 0 612 792"
P_A = _belge([(L, b"", _metin(f"Belge A sayfa {i}".encode("ascii"))) for i in (1, 2, 3)])
P_B = _belge([(L, b"", _metin(b"Belge B tek sayfa"))])
P_DONUK = _belge([(L, b" /Rotate 90", _metin(b"Dondu 90")), (L, b" /Rotate 270", _metin(b"Dondu 270"))])
P_BOS = _belge([(L, b"", None), (L, b"", _metin(b"Ikinci sayfa"))])
P_17 = _belge([(L, b"", _metin(b"Surum 1.7"))], baslik=b"%PDF-1.7\n")
P_SIFIR = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [] /Count 0 >>"})
P_SIFRELI_BOS = _sifreli(b"", b"sahip", _metin(b"Gizli"))
M_B64 = _b64(_belge([(L, b"", _metin(b"Base64"))]))
assert M_B64.endswith("=") and "+" in M_B64
HELV_KALIN = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
COURIER = b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>"


def _damga(font_adi, font, kutu, icerikler, baslik=BASLIK):
    """1 katalog, 2 sayfalar, 3 yazı tipi (`/<font_adi>`), sonra her sayfa ve (varsa) içerik akışı."""
    n = {1: KATALOG, 3: font}
    kids = []
    sira = 4
    for icerik in icerikler:
        p = sira
        kids.append(p)
        sira += 1
        govde = (f"<< /Type /Page /Parent 2 0 R /MediaBox [{kutu}] /Resources << /Font << /{font_adi} 3 0 R >> >>"
                 .encode("ascii"))
        if icerik is not None:
            n[sira] = _akis(icerik)
            govde += f" /Contents {sira} 0 R".encode("ascii")
            sira += 1
        n[p] = govde + b" >>"
    n[2] = f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>".encode("ascii")
    return _pdf(n, baslik=baslik)


P_KARISIK = _belge([(L, b"", _metin(b"Letter")), ("0 0 300 300", b"", _metin(b"Kare", 20, 150)),
                    ("-100 -50 500 700", b"", _metin(b"Negatif baslangic", 0, 0)),
                    ("0 0 595.5 842", b"", _metin(b"Kesirli"))])
TASLAK = b"0.75 g BT /FS 72 Tf 110 380 Td (TASLAK) Tj ET"
D_TASLAK = _damga("FS", HELV_KALIN, L, [TASLAK])
D_KARE = _damga("FK", HELV, "0 0 300 300", [b"0 0 1 rg 0 0 300 300 re S BT /FK 24 Tf 20 20 Td (Kare damga) Tj ET"])
D_CAKISAN = _damga("F1", COURIER, L, [b"BT /F1 30 Tf 72 72 Td (Ayni ad F1) Tj ET"])
D_ICERIKSIZ = _damga("FS", HELV_KALIN, L, [None])
D_17 = _damga("FS", HELV_KALIN, L, [b"BT /FS 40 Tf 72 400 Td (Damga 1.7) Tj ET"], baslik=b"%PDF-1.7\n")
D_IKI = _damga("FS", HELV_KALIN, L, [TASLAK, b"BT /FS 40 Tf 72 400 Td (Ikinci) Tj ET"])
D_SIFIR = _pdf({1: KATALOG, 2: b"<< /Type /Pages /Kids [] /Count 0 >>"})
D_SIFRELI = _sifreli(b"", b"sahip", TASLAK.replace(b"/FS", b"/F1"))
UZUN = b"abcdefghij " * 4350 + b"abcdefgh"
P_BUYUK = _belge([(L, b"", _metin(UZUN))])
assert len(UZUN) == 47858 and len(P_BUYUK) == 48471


def _g(pdf, damga, layer, pages):
    return {"pdf_base64": _b64(pdf), "stamp_pdf_base64": _b64(damga), "layer": layer, "pages": pages}


BASARI = {
    "ornek-over-all": ("typical", ["all-pages", "layer-over", "stamp-page-count"], _g(P_A, D_TASLAK, "over", None),
                       "A (3 sayfa Letter), damga TASLAK (Letter, Helvetica-Bold `/FS`), `layer` over, `pages` null."),
    "under-all": ("typical", ["all-pages", "layer-under"], _g(P_A, D_TASLAK, "under", None),
                  "A, damga TASLAK, `layer` under, `pages` null."),
    "over-selected": ("typical", ["layer-over", "pages-length", "selected-pages"], _g(P_A, D_TASLAK, "over", [2]),
                      "A, damga TASLAK, `layer` over, `pages` `[2]` (tek öğe); 1. ve 3. sayfa dokunulmaz."),
    "under-selected": ("typical", ["layer-under", "selected-pages"], _g(P_A, D_TASLAK, "under", [1, 3]),
                       "A, damga TASLAK, `layer` under, `pages` `[1, 3]`."),
    "page-number-1": ("boundary", ["page-number", "selected-pages"], _g(P_KARISIK, D_KARE, "over", [1]),
                      "Karışık MediaBox'lı 4 sayfa, damga KARE (300×300), `layer` over, `pages` `[1]`."),
    "page-number-n": ("boundary", ["page-number", "selected-pages"], _g(P_KARISIK, D_KARE, "under", [4]),
                      "Karışık belge, damga KARE, `layer` under, `pages` `[4]` (son sayfa, N = 4)."),
    "pdf-header-1-7": ("boundary", ["pdf-header"], _g(P_17, D_17, "over", None),
                       "Belge ve damga başlığı `%PDF-1.7\\n` (ikili açıklama satırı yok), `layer` over, `pages` null."),
    "input-size-max": ("boundary", ["all-pages", "input-size"], _g(P_BUYUK, D_TASLAK, "over", None),
                       "Tek sayfa, metin `abcdefghij ` × 4350 + `abcdefgh` (47.858 karakter); PDF 48.471 bayt; "
                       "damga TASLAK; `layer` over, `pages` null; girdi JSON'u 65.531 bayt."),
    "stamp-not-scaled": ("edge", ["all-pages", "stamp-not-scaled"], _g(P_KARISIK, D_KARE, "over", None),
                         "Karışık belge (Letter, 300×300, `[-100 -50 500 700]`, 595.5×842), damga KARE, `layer` "
                         "over, `pages` null."),
    "resource-name-conflict": ("edge", ["resource-name-conflict"], _g(P_A, D_CAKISAN, "over", [1]),
                               "A (`/F1` Helvetica), damga `/F1` Courier, `layer` over, `pages` `[1]`."),
    "stamp-without-contents": ("edge", ["stamp-without-contents"], _g(P_A, D_ICERIKSIZ, "over", None),
                               "A, `/Contents` olmayan tek sayfalık damga, `layer` over, `pages` null."),
    "empty-page": ("edge", ["empty-page"], _g(P_BOS, D_TASLAK, "under", None),
                   "1. sayfası `/Contents` olmayan 2 sayfalık belge, damga TASLAK, `layer` under, `pages` null."),
    "rotated-page": ("edge", ["rotated-page"], _g(P_DONUK, D_TASLAK, "over", [1, 2]),
                     "`/Rotate` 90 ve 270 olan 2 sayfa, damga TASLAK, `layer` over, `pages` `[1, 2]`."),
    "page-order-3-1": ("edge", ["page-order-ignored"], _g(P_A, D_TASLAK, "over", [3, 1]),
                       "A, damga TASLAK, `layer` over, `pages` `[3, 1]`."),
    "page-order-1-3": ("edge", ["page-order-ignored"], _g(P_A, D_TASLAK, "over", [1, 3]),
                       "A, damga TASLAK, `layer` over, `pages` `[1, 3]`."),
}
assert len(json.dumps(BASARI["input-size-max"][2], separators=(",", ":"))) == 65531


def _oracle_betik():
    satirlar = []
    for k, (_c, _cov, girdi, _a) in BASARI.items():
        satirlar.append(f"    {json.dumps(k)}: json.loads('{json.dumps(girdi, sort_keys=True, separators=(',', ':'))}'),")
    return _ORACLE_SABLON.replace("@@GIRDILER@@\n", "\n".join(satirlar) + "\n")


_ORACLE_SABLON = r'''"""pdf-filigran 0.1.0 kaynak kıyası (upstream oracle).

Sözleşmedeki pypdf çağrı tarifini doğrudan uygular: belge ve damga `pypdf.PdfReader(akış, strict=False)` ile
okunur (`is_encrypted` yanlış, en az bir sayfa; damga tam 1 sayfa), yeni bir `pypdf.PdfWriter()` kurulur,
belgenin bütün sayfaları kendi sırasıyla `writer.add_page(sayfa)` ile eklenir; seçilen her sayfada (`pages` null
ise hepsi) eklemeden önce `sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=(layer == "over"))`
çağrılır; çıktı `writer.write(akış)` baytlarıdır. Beceri kodu kullanılmaz.
Gömülü her başarı vektörünün girdisi için beklenen sonucu JSON olarak stdout'a yazar:
{"<vektör kimliği>": {"pdf_base64": "..."}, ...} (anahtarlar sıralı, boşluksuz, sonda satır sonu).
Çalıştırma: python references/upstream-oracle.py   (pypdf 6.17.0 kurulu ortamda)
"""

import base64
import io
import json
import sys

import pypdf

GIRDILER = {
@@GIRDILER@@
}


def oku(metin):
    assert type(metin) is str
    veri = base64.b64decode(metin, validate=True)
    assert base64.b64encode(veri).decode("ascii") == metin, "kanonik olmayan Base64"
    assert veri.startswith(b"%PDF-"), "PDF başlığı yok"
    okuyucu = pypdf.PdfReader(io.BytesIO(veri), strict=False)
    assert not okuyucu.is_encrypted, "şifreli"
    assert len(okuyucu.pages) > 0, "sayfa yok"
    return okuyucu


def calistir(girdi):
    assert set(girdi) == {"pdf_base64", "stamp_pdf_base64", "layer", "pages"}
    okuyucu = oku(girdi["pdf_base64"])
    damga_okuyucusu = oku(girdi["stamp_pdf_base64"])
    assert len(damga_okuyucusu.pages) == 1, "damga tam 1 sayfa değil"
    layer = girdi["layer"]
    assert layer in ("over", "under")
    sayi = len(okuyucu.pages)
    if girdi["pages"] is None:
        secili = set(range(1, sayi + 1))
    else:
        assert type(girdi["pages"]) is list
        assert 1 <= len(girdi["pages"]) <= 1000 and len(set(girdi["pages"])) == len(girdi["pages"])
        assert all(type(n) is int and 1 <= n <= sayi for n in girdi["pages"])
        secili = set(girdi["pages"])
    yazici = pypdf.PdfWriter()
    for numara, sayfa in enumerate(okuyucu.pages, start=1):
        if numara in secili:
            sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=(layer == "over"))
        yazici.add_page(sayfa)
    akis = io.BytesIO()
    yazici.write(akis)
    return {"pdf_base64": base64.b64encode(akis.getvalue()).decode("ascii")}


def main():
    assert pypdf.__version__ == "6.17.0", pypdf.__version__
    sonuc = {kimlik: calistir(GIRDILER[kimlik]) for kimlik in sorted(GIRDILER)}
    sys.stdout.write(json.dumps(sonuc, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")


if __name__ == "__main__":
    main()
'''
ORACLE_BETIK = _oracle_betik()
ORACLE_ADIMLARI = ("Oracle: iki PDF için `base64.b64decode(validate=True)` ve kanoniklik, `PdfReader(BytesIO, "
                   "strict=False)`, `is_encrypted` yanlış ve `len(pages) > 0` denetimi, damgada `len(pages) == 1`, "
                   "`layer` ve `pages` denetimi; sonra `PdfWriter()`, belge sırasıyla her sayfa için seçiliyse "
                   "`sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=(layer == \"over\"))`, ardından "
                   "`writer.add_page(sayfa)`, `writer.write(BytesIO)`.")

# Beklenen PDF'ler (Base64): references/upstream-oracle.py'nin ayrı süreçteki (`/home/py312/bin/python -I`)
# çıktısından, beceri koşusundan önce kopyalandı. İçe aktarmada pypdf çağrılmaz.
BEKLENEN_PDF = {
    "ornek-over-all": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJl"
        "YW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAu"
        "NzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1By"
        "b2NTZXQgWyBdCj4+Ci9Db250ZW50cyA5IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago5IDAgb2JqCjw8Ci9MZW5n"
        "dGggMTI0Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKUQpxCjAuMCAwLjAgNjEy"
        "IDc5MiByZQpXCm4KMC43NSBnCkJUCi9GUyA3MiBUZgoxMTAgMzgwIFRkCihUQVNMQUspIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoKMTAg"
        "MCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgov"
        "RlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyAxMSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoK"
        "MTEgMCBvYmoKPDwKL0xlbmd0aCAxMjQKPj4Kc3RyZWFtCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAzKSBUaiBF"
        "VApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgowLjc1IGcKQlQKL0ZTIDcyIFRmCjExMCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQoKZW5k"
        "c3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAg"
        "biAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAgbiAKMDAwMDAwMDQzNSAwMDAwMCBu"
        "IAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA3MTIgMDAwMDAgbiAKMDAwMDAwMDg3NSAwMDAwMCBuIAowMDAwMDAxMDUwIDAwMDAwIG4g"
        "CjAwMDAwMDEyMTUgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTM5"
        "MQolJUVPRgo="
    ),
    "under-all": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJl"
        "YW0KcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAuNzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCnEKQlQg"
        "L0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAxKSBUaiBFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1By"
        "b2NTZXQgWyBdCj4+Ci9Db250ZW50cyA5IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago5IDAgb2JqCjw8Ci9MZW5n"
        "dGggMTI0Cj4+CnN0cmVhbQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KMC43NSBnCkJUCi9GUyA3MiBUZgoxMTAgMzgwIFRkCihUQVNMQUsp"
        "IFRqCkVUClEKcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUClEKCmVuZHN0cmVhbQplbmRvYmoKMTAg"
        "MCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgov"
        "RlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyAxMSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoK"
        "MTEgMCBvYmoKPDwKL0xlbmd0aCAxMjQKPj4Kc3RyZWFtCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgowLjc1IGcKQlQKL0ZTIDcyIFRmCjEx"
        "MCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMykgVGogRVQKUQoKZW5k"
        "c3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAg"
        "biAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAgbiAKMDAwMDAwMDQzNSAwMDAwMCBu"
        "IAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA3MTIgMDAwMDAgbiAKMDAwMDAwMDg3NSAwMDAwMCBuIAowMDAwMDAxMDUwIDAwMDAwIG4g"
        "CjAwMDAwMDEyMTUgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTM5"
        "MQolJUVPRgo="
    ),
    "over-selected": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA3IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgNiAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKNSAwIG9iago8PAovVHlwZSAvRm9u"
        "dAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjYgMCBv"
        "YmoKPDwKL0xlbmd0aCA0Ngo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAxKSBUaiBFVAplbmRzdHJl"
        "YW0KZW5kb2JqCjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8"
        "Ci9GMSA1IDAgUgovRlMgOCAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA5IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBS"
        "Cj4+CmVuZG9iago4IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYS1Cb2xkCi9FbmNv"
        "ZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago5IDAgb2JqCjw8Ci9MZW5ndGggMTI0Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3"
        "MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KMC43NSBnCkJUCi9GUyA3MiBUZgox"
        "MTAgMzgwIFRkCihUQVNMQUspIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgMTEgMCBSCi9QYXJlbnQgMiAw"
        "IFIKPj4KZW5kb2JqCjExIDAgb2JqCjw8Ci9MZW5ndGggNDYKPj4Kc3RyZWFtCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5"
        "ZmEgMykgVGogRVQKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAw"
        "MDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1IDAwMDAwIG4gCjAwMDAwMDAzMDMgMDAwMDAgbiAKMDAw"
        "MDAwMDQwMCAwMDAwMCBuIAowMDAwMDAwNDk2IDAwMDAwIG4gCjAwMDAwMDA2NTkgMDAwMDAgbiAKMDAwMDAwMDc2MSAwMDAwMCBuIAowMDAw"
        "MDAwOTM2IDAwMDAwIG4gCjAwMDAwMDEwNjYgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+"
        "PgpzdGFydHhyZWYKMTE2MwolJUVPRgo="
    ),
    "under-selected": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJl"
        "YW0KcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAuNzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCnEKQlQg"
        "L0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAxKSBUaiBFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMg"
        "OSAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOSAwIG9iago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250"
        "ZW50cyAxMSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTEgMCBvYmoKPDwKL0xlbmd0aCAxMjQKPj4Kc3RyZWFt"
        "CnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgowLjc1IGcKQlQKL0ZTIDcyIFRmCjExMCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQpxCkJUIC9G"
        "MSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMykgVGogRVQKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAw"
        "MCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1"
        "IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAgbiAKMDAwMDAwMDQzNSAwMDAwMCBuIAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA3MTIg"
        "MDAwMDAgbiAKMDAwMDAwMDg0MCAwMDAwMCBuIAowMDAwMDAwOTM2IDAwMDAwIG4gCjAwMDAwMDExMDEgMDAwMDAgbiAKdHJhaWxlcgo8PAov"
        "U2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTI3NwolJUVPRgo="
    ),
    "page-number-1": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDQKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgMTIgMCBSIF0KPj4KZW5kb2JqCjMgMCBvYmoKPDwKL1R5cGUgL0NhdGFsb2cKL1Bh"
        "Z2VzIDIgMCBSCj4+CmVuZG9iago0IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8"
        "PAovRm9udCA8PAovRjEgNSAwIFIKL0ZLIDYgMCBSCj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgNyAwIFIKL0Fubm90cyBbIF0KL1Bh"
        "cmVudCAyIDAgUgo+PgplbmRvYmoKNSAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EK"
        "L0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjYgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
        "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggMTM2Cj4+CnN0"
        "cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKExldHRlcikgVGogRVQKUQpxCjAuMCAwLjAgMzAwIDMwMCByZQpXCm4KMCAwIDEgcmcK"
        "MCAwIDMwMCAzMDAgcmUKUwpCVAovRksgMjQgVGYKMjAgMjAgVGQKKEthcmUgZGFtZ2EpIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoKOCAw"
        "IG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgMzAwIDMwMCBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+"
        "Cj4+Ci9Db250ZW50cyA5IDAgUgovUGFyZW50IDIgMCBSCj4+CmVuZG9iago5IDAgb2JqCjw8Ci9MZW5ndGggMzUKPj4Kc3RyZWFtCkJUIC9G"
        "MSAxMiBUZiAyMCAxNTAgVGQgKEthcmUpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94"
        "IFsgLTEwMCAtNTAgNTAwIDcwMCBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyAxMSAwIFIKL1Bh"
        "cmVudCAyIDAgUgo+PgplbmRvYmoKMTEgMCBvYmoKPDwKL0xlbmd0aCA0NQo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDAgMCBUZCAoTmVnYXRp"
        "ZiBiYXNsYW5naWMpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTIgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDU5NS41"
        "IDg0MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyAxMyAwIFIKL1BhcmVudCAyIDAgUgo+Pgpl"
        "bmRvYmoKMTMgMCBvYmoKPDwKL0xlbmd0aCAzOAo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoS2VzaXJsaSkgVGogRVQKZW5k"
        "c3RyZWFtCmVuZG9iagp4cmVmCjAgMTQKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAg"
        "biAKMDAwMDAwMDEzMyAwMDAwMCBuIAowMDAwMDAwMTgyIDAwMDAwIG4gCjAwMDAwMDAzNDUgMDAwMDAgbiAKMDAwMDAwMDQ0MiAwMDAwMCBu"
        "IAowMDAwMDAwNTM5IDAwMDAwIG4gCjAwMDAwMDA3MjYgMDAwMDAgbiAKMDAwMDAwMDg1NCAwMDAwMCBuIAowMDAwMDAwOTM5IDAwMDAwIG4g"
        "CjAwMDAwMDEwNzQgMDAwMDAgbiAKMDAwMDAwMTE3MCAwMDAwMCBuIAowMDAwMDAxMzAyIDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgMTQK"
        "L1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjEzOTEKJSVFT0YK"
    ),
    "page-number-n": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDQKL0tpZHMgWyA0IDAgUiA3IDAgUiA5IDAgUiAxMSAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFn"
        "ZXMgMiAwIFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8"
        "Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMgNiAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKNSAwIG9iago8PAovVHlw"
        "ZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2Jq"
        "CjYgMCBvYmoKPDwKL0xlbmd0aCAzNwo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoTGV0dGVyKSBUaiBFVAplbmRzdHJlYW0K"
        "ZW5kb2JqCjcgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDMwMCAzMDAgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9G"
        "MSA1IDAgUgo+Pgo+PgovQ29udGVudHMgOCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOCAwIG9iago8PAovTGVuZ3RoIDM1Cj4+CnN0"
        "cmVhbQpCVCAvRjEgMTIgVGYgMjAgMTUwIFRkIChLYXJlKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCjkgMCBvYmoKPDwKL1R5cGUgL1BhZ2UK"
        "L01lZGlhQm94IFsgLTEwMCAtNTAgNTAwIDcwMCBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCj4+Cj4+Ci9Db250ZW50cyAx"
        "MCAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTAgMCBvYmoKPDwKL0xlbmd0aCA0NQo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDAgMCBU"
        "ZCAoTmVnYXRpZiBiYXNsYW5naWMpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTEgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDU5NS41IDg0MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9GSyAxMiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9D"
        "b250ZW50cyAxMyAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTIgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5"
        "cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iagoxMyAwIG9iago8PAov"
        "TGVuZ3RoIDEzNwo+PgpzdHJlYW0KcQowLjAgMC4wIDMwMCAzMDAgcmUKVwpuCjAgMCAxIHJnCjAgMCAzMDAgMzAwIHJlClMKQlQKL0ZLIDI0"
        "IFRmCjIwIDIwIFRkCihLYXJlIGRhbWdhKSBUagpFVApRCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoS2VzaXJsaSkgVGogRVQKUQoKZW5k"
        "c3RyZWFtCmVuZG9iagp4cmVmCjAgMTQKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAg"
        "biAKMDAwMDAwMDEzMiAwMDAwMCBuIAowMDAwMDAwMTgxIDAwMDAwIG4gCjAwMDAwMDAzMDkgMDAwMDAgbiAKMDAwMDAwMDQwNiAwMDAwMCBu"
        "IAowMDAwMDAwNDkzIDAwMDAwIG4gCjAwMDAwMDA2MjEgMDAwMDAgbiAKMDAwMDAwMDcwNiAwMDAwMCBuIAowMDAwMDAwODQwIDAwMDAwIG4g"
        "CjAwMDAwMDA5MzYgMDAwMDAgbiAKMDAwMDAwMTEwNCAwMDAwMCBuIAowMDAwMDAxMjAyIDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgMTQK"
        "L1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjEzOTEKJSVFT0YK"
    ),
    "pdf-header-1-7": (
        "JVBERi0xLjcKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9GUyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDcgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2Jq"
        "CjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVu"
        "Y29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYS1Cb2xk"
        "Ci9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggMTE2Cj4+CnN0cmVhbQpxCkJUIC9GMSAx"
        "MiBUZiA3MiA3MjAgVGQgKFN1cnVtIDEuNykgVGogRVQKUQpxCjAuMCAwLjAgNjEyIDc5MiByZQpXCm4KQlQKL0ZTIDQwIFRmCjcyIDQwMCBU"
        "ZAooRGFtZ2EgMVwwNTY3KSBUagpFVApRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA4CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAx"
        "NSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAwMDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMzI1"
        "IDAwMDAwIG4gCjAwMDAwMDA0MjIgMDAwMDAgbiAKMDAwMDAwMDUyNCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDgKL1Jvb3QgMyAwIFIK"
        "L0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjY5MQolJUVPRgo="
    ),
    "input-size-max": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDEKL0tpZHMgWyA0IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+PgplbmRvYmoK"
        "NCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBS"
        "Ci9GUyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDcgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2Jq"
        "CjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVu"
        "Y29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYS1Cb2xk"
        "Ci9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggNDc5NjcKPj4Kc3RyZWFtCnEKQlQgL0Yx"
        "IDEyIFRmIDcyIDcyMCBUZCAoYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZn"
        "aGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWog"
        "YWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNk"
        "ZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdo"
        "aWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBh"
        "YmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2Rl"
        "ZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hp"
        "aiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFi"
        "Y2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVm"
        "Z2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlq"
        "IGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJjZGVmZ2hpaiBhYmNkZWZnaGlqIGFiY2RlZmdoaWogYWJj"
        "ZGVmZ2gpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAuNzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBU"
        "agpFVApRCgplbmRzdHJlYW0KZW5kb2JqCnhyZWYKMCA4CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAw"
        "MDU0IDAwMDAwIG4gCjAwMDAwMDAxMTMgMDAwMDAgbiAKMDAwMDAwMDE2MiAwMDAwMCBuIAowMDAwMDAwMzI1IDAwMDAwIG4gCjAwMDAwMDA0"
        "MjIgMDAwMDAgbiAKMDAwMDAwMDUyNCAwMDAwMCBuIAp0cmFpbGVyCjw8Ci9TaXplIDgKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3Rh"
        "cnR4cmVmCjQ4NTQ0CiUlRU9GCg=="
    ),
    "stamp-not-scaled": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDQKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgMTIgMCBSIF0KPj4KZW5kb2JqCjMgMCBvYmoKPDwKL1R5cGUgL0NhdGFsb2cKL1Bh"
        "Z2VzIDIgMCBSCj4+CmVuZG9iago0IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8"
        "PAovRm9udCA8PAovRjEgNSAwIFIKL0ZLIDYgMCBSCj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgNyAwIFIKL0Fubm90cyBbIF0KL1Bh"
        "cmVudCAyIDAgUgo+PgplbmRvYmoKNSAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EK"
        "L0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjYgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNl"
        "Rm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggMTM2Cj4+CnN0"
        "cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKExldHRlcikgVGogRVQKUQpxCjAuMCAwLjAgMzAwIDMwMCByZQpXCm4KMCAwIDEgcmcK"
        "MCAwIDMwMCAzMDAgcmUKUwpCVAovRksgMjQgVGYKMjAgMjAgVGQKKEthcmUgZGFtZ2EpIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoKOCAw"
        "IG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgMzAwIDMwMCBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9G"
        "SyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDkgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQgMiAwIFIKPj4KZW5kb2JqCjkg"
        "MCBvYmoKPDwKL0xlbmd0aCAxMzQKPj4Kc3RyZWFtCnEKQlQgL0YxIDEyIFRmIDIwIDE1MCBUZCAoS2FyZSkgVGogRVQKUQpxCjAuMCAwLjAg"
        "MzAwIDMwMCByZQpXCm4KMCAwIDEgcmcKMCAwIDMwMCAzMDAgcmUKUwpCVAovRksgMjQgVGYKMjAgMjAgVGQKKEthcmUgZGFtZ2EpIFRqCkVU"
        "ClEKCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgLTEwMCAtNTAgNTAwIDcwMCBdCi9SZXNv"
        "dXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9GSyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDExIDAgUgovQW5ub3Rz"
        "IFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iagoxMSAwIG9iago8PAovTGVuZ3RoIDE0NAo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgMCAw"
        "IFRkIChOZWdhdGlmIGJhc2xhbmdpYykgVGogRVQKUQpxCjAuMCAwLjAgMzAwIDMwMCByZQpXCm4KMCAwIDEgcmcKMCAwIDMwMCAzMDAgcmUK"
        "UwpCVAovRksgMjQgVGYKMjAgMjAgVGQKKEthcmUgZGFtZ2EpIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoKMTIgMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDU5NS41IDg0MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDUgMCBSCi9GSyA2IDAgUgo+Pgov"
        "UHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDEzIDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iagoxMyAwIG9iago8PAov"
        "TGVuZ3RoIDEzNwo+PgpzdHJlYW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChLZXNpcmxpKSBUaiBFVApRCnEKMC4wIDAuMCAzMDAgMzAw"
        "IHJlClcKbgowIDAgMSByZwowIDAgMzAwIDMwMCByZQpTCkJUCi9GSyAyNCBUZgoyMCAyMCBUZAooS2FyZSBkYW1nYSkgVGoKRVQKUQoKZW5k"
        "c3RyZWFtCmVuZG9iagp4cmVmCjAgMTQKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAg"
        "biAKMDAwMDAwMDEzMyAwMDAwMCBuIAowMDAwMDAwMTgyIDAwMDAwIG4gCjAwMDAwMDAzNDUgMDAwMDAgbiAKMDAwMDAwMDQ0MiAwMDAwMCBu"
        "IAowMDAwMDAwNTM5IDAwMDAwIG4gCjAwMDAwMDA3MjYgMDAwMDAgbiAKMDAwMDAwMDg4OSAwMDAwMCBuIAowMDAwMDAxMDc0IDAwMDAwIG4g"
        "CjAwMDAwMDEyNDQgMDAwMDAgbiAKMDAwMDAwMTQ0MCAwMDAwMCBuIAowMDAwMDAxNjA3IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgMTQK"
        "L1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjE3OTYKJSVFT0YK"
    ),
    "resource-name-conflict": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRjEtMCA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDcgMCBSCi9Bbm5vdHMgWyBdCi9QYXJlbnQg"
        "MiAwIFIKPj4KZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNv"
        "ZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQg"
        "L0NvdXJpZXIKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0xlbmd0aCAxMjEKPj4Kc3RyZWFtCnEK"
        "QlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAxKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgpCVAovRjEt"
        "MCAzMCBUZgo3MiA3MiBUZAooQXluaSBhZCBGMSkgVGoKRVQKUQoKZW5kc3RyZWFtCmVuZG9iago4IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9N"
        "ZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0NvbnRlbnRzIDkgMCBSCi9Q"
        "YXJlbnQgMiAwIFIKPj4KZW5kb2JqCjkgMCBvYmoKPDwKL0xlbmd0aCA0Ngo+PgpzdHJlYW0KQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVs"
        "Z2UgQSBzYXlmYSAyKSBUaiBFVAplbmRzdHJlYW0KZW5kb2JqCjEwIDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIg"
        "NzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKPj4KPj4KL0NvbnRlbnRzIDExIDAgUgovUGFyZW50IDIgMCBSCj4+CmVu"
        "ZG9iagoxMSAwIG9iago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDMpIFRq"
        "IEVUCmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDEyCjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0"
        "IDAwMDAwIG4gCjAwMDAwMDAxMjYgMDAwMDAgbiAKMDAwMDAwMDE3NSAwMDAwMCBuIAowMDAwMDAwMzQwIDAwMDAwIG4gCjAwMDAwMDA0Mzcg"
        "MDAwMDAgbiAKMDAwMDAwMDUzMiAwMDAwMCBuIAowMDAwMDAwNzA0IDAwMDAwIG4gCjAwMDAwMDA4MzIgMDAwMDAgbiAKMDAwMDAwMDkyOCAw"
        "MDAwMCBuIAowMDAwMDAxMDU4IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUgMTIKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4"
        "cmVmCjExNTUKJSVFT0YK"
    ),
    "stamp-without-contents": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDUxCj4+CnN0cmVh"
        "bQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMSkgVGogRVQKUQoKZW5kc3RyZWFtCmVuZG9iago4IDAgb2JqCjw8"
        "Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNSAwIFIKL0ZTIDYgMCBS"
        "Cj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgOSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOSAwIG9iago8"
        "PAovTGVuZ3RoIDUxCj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEgc2F5ZmEgMikgVGogRVQKUQoKZW5kc3Ry"
        "ZWFtCmVuZG9iagoxMCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQg"
        "PDwKL0YxIDUgMCBSCi9GUyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0NvbnRlbnRzIDExIDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iagoxMSAwIG9iago8PAovTGVuZ3RoIDUxCj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKEJlbGdlIEEg"
        "c2F5ZmEgMykgVGogRVQKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAw"
        "IG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAg"
        "biAKMDAwMDAwMDQzNSAwMDAwMCBuIAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA2MzggMDAwMDAgbiAKMDAwMDAwMDgwMSAwMDAwMCBu"
        "IAowMDAwMDAwOTAyIDAwMDAwIG4gCjAwMDAwMDEwNjcgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAx"
        "IDAgUgo+PgpzdGFydHhyZWYKMTE2OQolJUVPRgo="
    ),
    "empty-page": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA4IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0Yx"
        "IDUgMCBSCi9GUyA2IDAgUgo+PgovUHJvY1NldCBbIF0KPj4KL0Fubm90cyBbIF0KL0NvbnRlbnRzIDcgMCBSCi9QYXJlbnQgMiAwIFIKPj4K"
        "ZW5kb2JqCjUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCi9FbmNvZGluZyAvV2lu"
        "QW5zaUVuY29kaW5nCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGlj"
        "YS1Cb2xkCi9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nCj4+CmVuZG9iago3IDAgb2JqCjw8Ci9MZW5ndGggNzMKPj4Kc3RyZWFtCnEKMC4w"
        "IDAuMCA2MTIgNzkyIHJlClcKbgowLjc1IGcKQlQKL0ZTIDcyIFRmCjExMCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQoKZW5kc3RyZWFtCmVu"
        "ZG9iago4IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9NZWRpYUJveCBbIDAgMCA2MTIgNzkyIF0KL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEg"
        "NSAwIFIKL0ZTIDYgMCBSCj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgOSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+Pgpl"
        "bmRvYmoKOSAwIG9iago8PAovTGVuZ3RoIDEyMQo+PgpzdHJlYW0KcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAuNzUgZwpCVAovRlMgNzIg"
        "VGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoSWtpbmNpIHNheWZhKSBUaiBFVApRCgpl"
        "bmRzdHJlYW0KZW5kb2JqCnhyZWYKMCAxMAowMDAwMDAwMDAwIDY1NTM1IGYgCjAwMDAwMDAwMTUgMDAwMDAgbiAKMDAwMDAwMDA1NCAwMDAw"
        "MCBuIAowMDAwMDAwMTE5IDAwMDAwIG4gCjAwMDAwMDAxNjggMDAwMDAgbiAKMDAwMDAwMDMzMSAwMDAwMCBuIAowMDAwMDAwNDI4IDAwMDAw"
        "IG4gCjAwMDAwMDA1MzAgMDAwMDAgbiAKMDAwMDAwMDY1MyAwMDAwMCBuIAowMDAwMDAwODE2IDAwMDAwIG4gCnRyYWlsZXIKPDwKL1NpemUg"
        "MTAKL1Jvb3QgMyAwIFIKL0luZm8gMSAwIFIKPj4Kc3RhcnR4cmVmCjk4OAolJUVPRgo="
    ),
    "rotated-page": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDIKL0tpZHMgWyA0IDAgUiA4IDAgUiBdCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9DYXRhbG9nCi9QYWdlcyAyIDAgUgo+Pgpl"
        "bmRvYmoKNCAwIG9iago8PAovVHlwZSAvUGFnZQovTWVkaWFCb3ggWyAwIDAgNjEyIDc5MiBdCi9Sb3RhdGUgOTAKL1Jlc291cmNlcyA8PAov"
        "Rm9udCA8PAovRjEgNSAwIFIKL0ZTIDYgMCBSCj4+Ci9Qcm9jU2V0IFsgXQo+PgovQ29udGVudHMgNyAwIFIKL0Fubm90cyBbIF0KL1BhcmVu"
        "dCAyIDAgUgo+PgplbmRvYmoKNSAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKL0Vu"
        "Y29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjYgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9u"
        "dCAvSGVsdmV0aWNhLUJvbGQKL0VuY29kaW5nIC9XaW5BbnNpRW5jb2RpbmcKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0xlbmd0aCAxMTcKPj4K"
        "c3RyZWFtCnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoRG9uZHUgOTApIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAuNzUg"
        "ZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUgL1Bh"
        "Z2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUm90YXRlIDI3MAovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAw"
        "IFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA5IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIgMCBSCj4+CmVuZG9iago5IDAgb2Jq"
        "Cjw8Ci9MZW5ndGggMTE4Cj4+CnN0cmVhbQpxCkJUIC9GMSAxMiBUZiA3MiA3MjAgVGQgKERvbmR1IDI3MCkgVGogRVQKUQpxCjAuMCAwLjAg"
        "NjEyIDc5MiByZQpXCm4KMC43NSBnCkJUCi9GUyA3MiBUZgoxMTAgMzgwIFRkCihUQVNMQUspIFRqCkVUClEKCmVuZHN0cmVhbQplbmRvYmoK"
        "eHJlZgowIDEwCjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAxNSAwMDAwMCBuIAowMDAwMDAwMDU0IDAwMDAwIG4gCjAwMDAwMDAxMTkg"
        "MDAwMDAgbiAKMDAwMDAwMDE2OCAwMDAwMCBuIAowMDAwMDAwMzQyIDAwMDAwIG4gCjAwMDAwMDA0MzkgMDAwMDAgbiAKMDAwMDAwMDU0MSAw"
        "MDAwMCBuIAowMDAwMDAwNzA5IDAwMDAwIG4gCjAwMDAwMDA4ODQgMDAwMDAgbiAKdHJhaWxlcgo8PAovU2l6ZSAxMAovUm9vdCAzIDAgUgov"
        "SW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTA1MwolJUVPRgo="
    ),
    "page-order-3-1": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJl"
        "YW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAu"
        "NzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMg"
        "OSAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOSAwIG9iago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250"
        "ZW50cyAxMSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTEgMCBvYmoKPDwKL0xlbmd0aCAxMjQKPj4Kc3RyZWFt"
        "CnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAzKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgowLjc1"
        "IGcKQlQKL0ZTIDcyIFRmCjExMCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAw"
        "MCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1"
        "IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAgbiAKMDAwMDAwMDQzNSAwMDAwMCBuIAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA3MTIg"
        "MDAwMDAgbiAKMDAwMDAwMDg0MCAwMDAwMCBuIAowMDAwMDAwOTM2IDAwMDAwIG4gCjAwMDAwMDExMDEgMDAwMDAgbiAKdHJhaWxlcgo8PAov"
        "U2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTI3NwolJUVPRgo="
    ),
    "page-order-1-3": (
        "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PAovUHJvZHVjZXIgKHB5cGRmKQo+PgplbmRvYmoKMiAwIG9iago8PAovVHlwZSAvUGFnZXMKL0Nv"
        "dW50IDMKL0tpZHMgWyA0IDAgUiA4IDAgUiAxMCAwIFIgXQo+PgplbmRvYmoKMyAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMiAw"
        "IFIKPj4KZW5kb2JqCjQgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250"
        "IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250ZW50cyA3IDAgUgovQW5ub3RzIFsgXQovUGFyZW50IDIg"
        "MCBSCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQovRW5jb2Rp"
        "bmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9I"
        "ZWx2ZXRpY2EtQm9sZAovRW5jb2RpbmcgL1dpbkFuc2lFbmNvZGluZwo+PgplbmRvYmoKNyAwIG9iago8PAovTGVuZ3RoIDEyNAo+PgpzdHJl"
        "YW0KcQpCVCAvRjEgMTIgVGYgNzIgNzIwIFRkIChCZWxnZSBBIHNheWZhIDEpIFRqIEVUClEKcQowLjAgMC4wIDYxMiA3OTIgcmUKVwpuCjAu"
        "NzUgZwpCVAovRlMgNzIgVGYKMTEwIDM4MCBUZAooVEFTTEFLKSBUagpFVApRCgplbmRzdHJlYW0KZW5kb2JqCjggMCBvYmoKPDwKL1R5cGUg"
        "L1BhZ2UKL01lZGlhQm94IFsgMCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgo+Pgo+PgovQ29udGVudHMg"
        "OSAwIFIKL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKOSAwIG9iago8PAovTGVuZ3RoIDQ2Cj4+CnN0cmVhbQpCVCAvRjEgMTIgVGYgNzIgNzIw"
        "IFRkIChCZWxnZSBBIHNheWZhIDIpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKMTAgMCBvYmoKPDwKL1R5cGUgL1BhZ2UKL01lZGlhQm94IFsg"
        "MCAwIDYxMiA3OTIgXQovUmVzb3VyY2VzIDw8Ci9Gb250IDw8Ci9GMSA1IDAgUgovRlMgNiAwIFIKPj4KL1Byb2NTZXQgWyBdCj4+Ci9Db250"
        "ZW50cyAxMSAwIFIKL0Fubm90cyBbIF0KL1BhcmVudCAyIDAgUgo+PgplbmRvYmoKMTEgMCBvYmoKPDwKL0xlbmd0aCAxMjQKPj4Kc3RyZWFt"
        "CnEKQlQgL0YxIDEyIFRmIDcyIDcyMCBUZCAoQmVsZ2UgQSBzYXlmYSAzKSBUaiBFVApRCnEKMC4wIDAuMCA2MTIgNzkyIHJlClcKbgowLjc1"
        "IGcKQlQKL0ZTIDcyIFRmCjExMCAzODAgVGQKKFRBU0xBSykgVGoKRVQKUQoKZW5kc3RyZWFtCmVuZG9iagp4cmVmCjAgMTIKMDAwMDAwMDAw"
        "MCA2NTUzNSBmIAowMDAwMDAwMDE1IDAwMDAwIG4gCjAwMDAwMDAwNTQgMDAwMDAgbiAKMDAwMDAwMDEyNiAwMDAwMCBuIAowMDAwMDAwMTc1"
        "IDAwMDAwIG4gCjAwMDAwMDAzMzggMDAwMDAgbiAKMDAwMDAwMDQzNSAwMDAwMCBuIAowMDAwMDAwNTM3IDAwMDAwIG4gCjAwMDAwMDA3MTIg"
        "MDAwMDAgbiAKMDAwMDAwMDg0MCAwMDAwMCBuIAowMDAwMDAwOTM2IDAwMDAwIG4gCjAwMDAwMDExMDEgMDAwMDAgbiAKdHJhaWxlcgo8PAov"
        "U2l6ZSAxMgovUm9vdCAzIDAgUgovSW5mbyAxIDAgUgo+PgpzdGFydHhyZWYKMTI3NwolJUVPRgo="
    ),
}
# Sözleşmede sayfa sırası seçimi etkilemez; oracle çıktısında da aynı (yalnız tutarlılık denetimi).
assert BEKLENEN_PDF["page-order-3-1"] == BEKLENEN_PDF["page-order-1-3"]


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Doğrulama yöntemi: kaynak kıyası (usta kararı, 2026-12-19). Girdi PDF'leri test tanımında elle kuruldu "
        "(başlık `%PDF-1.4\\n%` E2 E3 CF D3 `\\n`, 1 katalog, 2 sayfalar, 3 yazı tipi, sonra sayfalar ve içerik "
        "akışları; xref ofsetleri yazılırken sayıldı). Damgalar aynı yapıda: TASLAK (Letter, `/FS` Helvetica-Bold, "
        "`0.75 g` gri `TASLAK` 72 punto), KARE (300×300, `/FK` Helvetica, mavi çerçeve ve `Kare damga`), ÇAKIŞAN "
        "(Letter, `/F1` Courier), İÇERİKSİZ (`/Contents` yok). Her başarı vektörünün beklenen PDF'i "
        "[references/upstream-oracle.py](upstream-oracle.py) betiğinin pypdf 6.17.0 (commit "
        "c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) ile ayrı süreçte (`python -I`) çalıştırılmasıyla, beceri "
        "koşusundan önce alındı. Betik sözleşmedeki adımları birebir izler; beceri koduna bakmaz.", "",
        ORACLE_ADIMLARI, "",
        "Varsayımlar: kaynak birleştirme, aynı adlı kaynağın yeniden adlandırılması, damga içeriğinin damga "
        "CropBox'ına kırpılması (`re W n`), `q`/`Q` ile yalıtım ve `/ProcSet` sıralaması pypdf `merge_page` "
        "kuralıdır; çıktı baytlarının ayrıntısı (nesne numaraları, `/Producer (pypdf)`) pypdf `PdfWriter` "
        "kuralıdır. `page-order-3-1` ile `page-order-1-3` beklenenleri bayt bayt aynıdır.", ""]
    for kimlik, (_c, _k, girdi, aciklama) in BASARI.items():
        pdf = _b64_coz(girdi["pdf_base64"])
        damga = _b64_coz(girdi["stamp_pdf_base64"])
        cikti = _b64_coz(BEKLENEN_PDF[kimlik])
        secim = "bütün sayfalar" if girdi["pages"] is None else f"{len(girdi['pages'])} seçili sayfa"
        satirlar += [f"## {kimlik}", "", f"Girdi: {aciklama}", "",
                     f"Belge {len(pdf)} bayt, SHA-256 `{hashlib.sha256(pdf).hexdigest()}`; damga {len(damga)} "
                     f"bayt, SHA-256 `{hashlib.sha256(damga).hexdigest()}`; girdi JSON'u "
                     f"{len(json.dumps(girdi, separators=(',', ':')))} bayt.", "",
                     f"Oracle çağrısı: `PdfReader(strict=False)` (iki belge), {secim} için `merge_page(damga, "
                     f"expand=False, over={girdi['layer'] == 'over'})`, bütün sayfalar `add_page`, `write`. "
                     f"Beklenen PDF {len(cikti)} bayt, SHA-256 `{hashlib.sha256(cikti).hexdigest()}`.", ""]
    satirlar += [
        "## Geçersizler", "",
        "2 sayfalı ya da 0 sayfalı damga; `layer` `middle` ya da eksik; `pages` yinelenen numaralı ya da boş; sayfa "
        "numarası 0 ya da N+1; şifreli belge ya da şifreli damga (RC4 40 bit, kullanıcı parolası boş); PDF olmayan "
        "belge ya da damga; kanonik olmayan Base64; fazla alan → INVALID_INPUT, çıkış 2.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


B_A = _b64(P_A)
B_D = _b64(D_TASLAK)

VEKTORLER = [
    {"id": k, "case": c, "covers": cov, "oracle": f"upstream:{k}", "input": girdi,
     "expected": {"pdf_base64": BEKLENEN_PDF[k]}}
    for k, (c, cov, girdi, _a) in BASARI.items()
] + [
    _gec("two-page-stamp", _g(P_A, D_IKI, "over", None), ["stamp-page-count"]),
    _gec("zero-page-stamp", _g(P_A, D_SIFIR, "over", None), ["stamp-page-count"]),
    _gec("layer-middle", _g(P_A, D_TASLAK, "middle", None), ["layer-over", "layer-under"]),
    _gec("missing-layer", {"pdf_base64": B_A, "stamp_pdf_base64": B_D, "pages": None}),
    _gec("pages-duplicate", _g(P_A, D_TASLAK, "over", [2, 2])),
    _gec("pages-empty", _g(P_A, D_TASLAK, "over", []), ["pages-length"]),
    _gec("page-zero", _g(P_A, D_TASLAK, "over", [0]), ["page-number"]),
    _gec("page-n-plus-1", _g(P_A, D_TASLAK, "over", [1, 4]), ["page-number"]),
    _gec("encrypted-stamp", _g(P_A, D_SIFRELI, "over", None), ["encrypted"]),
    _gec("encrypted-document", _g(P_SIFRELI_BOS, D_TASLAK, "under", None), ["encrypted"]),
    _gec("not-pdf", _g(b"Merhaba\n", D_TASLAK, "over", None), ["pdf-header"]),
    _gec("stamp-not-pdf", _g(P_A, b"Damga degil\n", "over", None), ["pdf-header"]),
    _gec("base64-non-canonical", {"pdf_base64": B_A, "stamp_pdf_base64": _kanonik_degil(M_B64), "layer": "over",
                                  "pages": None}),
    _gec("extra-field", {"pdf_base64": B_A, "stamp_pdf_base64": B_D, "layer": "over", "pages": None,
                         "opacity": "0.5"}),
]
